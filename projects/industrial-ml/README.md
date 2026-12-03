# 04 · Industrial ML — equipment risk monitoring

**AI-assisted standalone demonstration · Synthetic data only.** Not an RWTH research implementation or a claim of prior industrial deployment.

Train and deploy a risk classifier for simulated equipment telemetry. The objective is to demonstrate the full lifecycle, from data generation to a versioned prediction API and a browser dashboard.

## Architecture

```mermaid
flowchart LR
  A[Synthetic telemetry] --> B[Chronological split]
  B --> C[Train two candidates]
  C --> D[Validation cost threshold]
  D --> E[Held-out evaluation]
  D --> F[Local model artifact]
  F --> G[FastAPI]
  G --> H[Browser dashboard]
  E --> H
```

Inputs: temperature (°C), vibration (mm/s), current (A), load (%). The simulated target is a binary inspection-risk event, sampled from a nonlinear probability model with latent wear. It is not a forecast of real equipment failure.

- Compare standardized logistic regression and histogram gradient boosting on the first 3,600 snapshots.
- Select candidate and cutoff on the next 1,200 snapshots with false-negative cost 5 and false-positive cost 1.
- Evaluate once on the final 1,200 snapshots with a simulated wear shift. Report ROC AUC, average precision, Brier score, confusion matrix, cost and an always-normal baseline.
- Screen individual inputs against training mean ± 3 standard deviations. Out-of-reference samples require review; this is a simple heuristic, not validated OOD detection.

## Run locally

From this directory, Python 3.10–3.12:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python train.py --out artifacts
python -m unittest discover -s tests -v
uvicorn app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 for the dashboard or /docs for interactive API documentation.

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H 'Content-Type: application/json' \
  -d '{"temperature_c":65,"vibration_mm_s":2.4,"current_a":10,"load_pct":60}'
```

Docker alternative (training happens at image build time):

```bash
docker build -t industrial-risk-demo .
docker run --rm -p 127.0.0.1:8000:8000 industrial-risk-demo
```

## Reproducible results

The seeded training command writes artifacts/metrics.json with all candidate validation scores, selected threshold, held-out scores, baseline and shift statistics. GET /metrics exposes the same report. GitHub Actions runs training, tests and a Docker HTTP smoke test. See the workflow run for actual execution status; no real-world accuracy is claimed.

### Reference execution (seed 42)

[GitHub Actions training log, 3 December 2026](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/runs/47085140427/job/144179059360) recorded these synthetic results for the selected logistic model:

| Held-out metric | Result |
|---|---:|
| Test snapshots | 1,200 |
| Positive prevalence | 29.75% |
| ROC AUC | 0.876 |
| Average precision | 0.768 |
| Brier score | 0.127 |
| Validation-selected threshold | 0.20 |
| Cost per sample | 0.396 |
| Always-normal baseline cost | 1.488 |
| True positives / false negatives | 312 / 45 |
| True negatives / false positives | 593 / 250 |

The cost comparison uses the illustrative 5:1 miss-to-false-alarm ratio, before the inference-time review override. This is a reproducibility reference, not field performance.

## Boundaries

Synthetic snapshots are independent, not realistic time-series or maintenance histories. The chronological split simulates a regime change, not machine-level generalization. The costs are illustrative; probability calibration and drift thresholds need validation on real data. The local service has no authentication, rate limiting, database or production monitoring and must not control equipment. Only load joblib artifacts generated locally by trusted code (pickle deserialization is unsafe for untrusted files).
