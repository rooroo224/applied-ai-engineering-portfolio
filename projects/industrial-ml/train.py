"""Synthetic equipment-risk training. No real equipment or field measurements."""
import argparse
import json
from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, brier_score_loss,
                             confusion_matrix, roc_auc_score)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["temperature_c", "vibration_mm_s", "current_a", "load_pct"]
MODEL_VERSION = "synthetic-equipment-v1"
SEED = 42


def generate(n=6000, seed=SEED):
    """Independent synthetic snapshots in time order; later regime shifts."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / n
    load = rng.uniform(20, 95, n)
    wear = rng.beta(2, 5, n) + 0.18 * (t > .8)
    temp = 35 + .38 * load + 16 * wear + rng.normal(0, 4, n)
    vibration = .6 + .022 * load + 3.2 * wear + rng.normal(0, .35, n)
    current = 3 + .095 * load + 3 * wear + rng.normal(0, .7, n)
    x = np.column_stack((temp, vibration, current, load))
    # Labels sampled probabilistically, not copied from features or a fixed cutoff.
    logit = (-3.7 + .075 * (temp - 60) + 1.15 * (vibration - 2)
             + .24 * (current - 10) + 1.4 * (wear > .55)
             + .7 * (temp > 82) * (vibration > 3.4))
    p = 1 / (1 + np.exp(-logit))
    return x, rng.binomial(1, p)


def choose_threshold(y, p, miss_cost=5, false_alarm_cost=1):
    """Choose exclusively on validation predictions; tie goes to lower cutoff."""
    thresholds = np.linspace(.05, .95, 91)
    costs = [miss_cost * np.sum((y == 1) & (p < c))
             + false_alarm_cost * np.sum((y == 0) & (p >= c))
             for c in thresholds]
    return float(thresholds[np.argmin(costs)])


def metrics(y, p, cutoff):
    tn, fp, fn, tp = confusion_matrix(y, p >= cutoff, labels=[0, 1]).ravel()
    return dict(n=int(len(y)), prevalence=float(y.mean()),
                roc_auc=float(roc_auc_score(y, p)),
                average_precision=float(average_precision_score(y, p)),
                brier=float(brier_score_loss(y, p)),
                threshold=float(cutoff),
                confusion=dict(tn=int(tn), fp=int(fp), fn=int(fn), tp=int(tp)),
                cost_per_sample=float((5 * fn + fp) / len(y)))


def train(out):
    x, y = generate()
    a, b = 3600, 4800
    candidates = {
        "logistic": make_pipeline(StandardScaler(), LogisticRegression(random_state=SEED)),
        "gradient_boosting": HistGradientBoostingClassifier(max_iter=100, max_leaf_nodes=15,
                                                           l2_regularization=2, random_state=SEED),
    }
    validation = {}
    for name, model in candidates.items():
        model.fit(x[:a], y[:a])
        p = model.predict_proba(x[a:b])[:, 1]
        cutoff = choose_threshold(y[a:b], p)
        validation[name] = metrics(y[a:b], p, cutoff)
    selected = min(validation, key=lambda n: validation[n]["cost_per_sample"])
    model = candidates[selected]
    cutoff = validation[selected]["threshold"]
    p = model.predict_proba(x[b:])[:, 1]
    ref = x[:a]
    report = dict(version=MODEL_VERSION, seed=SEED, features=FEATURES,
                  split=dict(train=a, validation=b-a, test=len(y)-b),
                  cost=dict(false_negative=5, false_positive=1),
                  selected=selected, validation=validation,
                  test=metrics(y[b:], p, cutoff),
                  always_normal=metrics(y[b:], np.zeros(len(y)-b), .5),
                  drift_reference=dict(mean=ref.mean(axis=0).tolist(),
                                       std=ref.std(axis=0).tolist()),
                  test_mean_shift_z=((x[b:].mean(axis=0)-ref.mean(axis=0))
                                     / ref.std(axis=0)).tolist())
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, out / "model.joblib")
    (out / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts")
    args = parser.parse_args()
    print(json.dumps(train(args.out), indent=2))
