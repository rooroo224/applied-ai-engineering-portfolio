"""Run three reproducible synthetic demonstrations and create PNG figures."""
import argparse
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .sensor_quality import align_nearest, report_profile, fuse_scalar
from .vehicle_geometry import rectangle, footprint_gap
from .metric_alignment import fit_similarity, rmse_m


def save(fig, out, name):
    fig.tight_layout()
    fig.savefig(out / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    # 1. Time alignment with a deliberately missing block; generic profile gate.
    ref = np.arange(0., 4.01, .1)
    samples = np.arange(0.02, 4.04, .1)
    samples = samples[(samples < 1.4) | (samples > 2.0)]
    result = align_nearest(ref, samples, .045)
    x = np.linspace(-1, 1, 101)
    depth = np.maximum(0, .6 * (1 - np.abs(x)))
    full = report_profile(x, depth, required_span_m=2.)
    partial_mask = x >= -.35
    partial = report_profile(x[partial_mask], depth[partial_mask], required_span_m=2.)
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.scatter(ref[result.accepted], result.offset_s[result.accepted]*1000, s=22, label="Accepted matches")
    ax.scatter(ref[~result.accepted], result.offset_s[~result.accepted]*1000, s=24, marker="x", label="Rejected matches")
    ax.axhspan(-45, 45, alpha=.12, label="±45 ms tolerance")
    ax.set(xlabel="Reference timestamp (s)", ylabel="Nearest sample offset (ms)", title="Synthetic example: detecting a missing sensor interval")
    ax.legend(loc="best", fontsize=8); ax.grid(alpha=.2)
    save(fig,out,"sensor_alignment.png")
    # Independent Gaussian observations of a generic scalar signal. These are
    # invented sensors, not measurements from a research platform.
    rng_fusion = np.random.default_rng(7)
    true_signal = np.sin(ref) + 0.1 * ref
    a_obs = true_signal + rng_fusion.normal(0., .20, len(ref))
    b_obs = true_signal + rng_fusion.normal(0., .10, len(ref))
    fused = np.array([fuse_scalar([a,b],[.20**2,.10**2], accepted=[True,ok])[0]
                      for a,b,ok in zip(a_obs,b_obs,result.accepted)])
    signal_rmse = lambda v: float(np.sqrt(np.mean((v-true_signal)**2)))
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.plot(ref,true_signal,linewidth=2,label="Synthetic reference")
    ax.scatter(ref,a_obs,s=14,alpha=.6,label="Sensor A")
    ax.scatter(ref[result.accepted],b_obs[result.accepted],s=14,alpha=.6,label="Sensor B (available)")
    ax.plot(ref,fused,marker=".",linewidth=1.3,label="Variance-weighted estimate")
    ax.set(xlabel="Time (s)",ylabel="Synthetic scalar quantity",title="Illustrative sensor fusion with missing observations")
    ax.legend(fontsize=8,loc="best"); ax.grid(alpha=.2)
    save(fig,out,"sensor_fusion.png")

    # 2. Identical centres, changing orientation; dimensions are invented.
    a = rectangle([0,0],4.,2.,0.)
    centre_b = np.array([4.5, 1.6])
    b0 = rectangle(centre_b,4.,2.,0.)
    b1 = rectangle(centre_b,4.,2.,np.pi/2)
    gaps = [footprint_gap(a,b) for b in (b0,b1)]
    fig, ax = plt.subplots(figsize=(7.8, 3.8))
    for p, label, style in [(a,"Object A","-"),(b0,f"B at 0°: gap {gaps[0]:.2f} m","-"),(b1,f"B at 90°: gap {gaps[1]:.2f} m","--")]:
        closed = np.vstack([p,p[0]])
        ax.plot(closed[:,0],closed[:,1],style,linewidth=2,label=label)
    ax.plot([0,centre_b[0]],[0,centre_b[1]],":",label="Unchanged centre distance")
    ax.scatter([0,centre_b[0]],[0,centre_b[1]],s=15)
    ax.set(xlabel="x (m)",ylabel="y (m)",title="Synthetic example: orientation changes physical clearance",aspect="equal")
    ax.legend(fontsize=8, loc="upper left"); ax.grid(alpha=.2)
    save(fig,out,"vehicle_footprints.png")

    # 3. Metric alignment from synthetic control points; test on held-out points.
    rng = np.random.default_rng(42)
    x = rng.uniform(-3,3,(80,3))
    theta = .43
    r = np.array([[np.cos(theta),-np.sin(theta),0],[np.sin(theta),np.cos(theta),0],[0,0,1]])
    y = 1.75 * (x @ r.T) + [2.,-3.,.8]
    noisy = y[:24] + rng.normal(0,.015,(24,3))
    model = fit_similarity(x[:24], noisy)
    pred = model.apply(x[24:])
    before, after = rmse_m(x[24:],y[24:]), rmse_m(pred,y[24:])
    fig, ax = plt.subplots(figsize=(7.8,3.8))
    ax.scatter(x[24:,0], x[24:,1],s=13,alpha=.55,label="Input (identity assumption)")
    ax.scatter(y[24:,0], y[24:,1],s=30,facecolors="none",edgecolors="C1",label="Metric reference")
    ax.scatter(pred[:,0],pred[:,1],s=9,marker="x",label="Aligned prediction")
    ax.set(xlabel="x (m after placement; identity assumption for input)",ylabel="y coordinate",title="Synthetic example: held-out metric alignment",aspect="equal")
    ax.legend(fontsize=8,loc="best"); ax.grid(alpha=.2)
    save(fig,out,"metric_alignment.png")
    summary = {
        "note": "Synthetic demonstration results only; not research or field performance.",
        "sensor_alignment": {"reference_count": int(len(ref)), "accepted": int(result.accepted.sum()), "rejected": int((~result.accepted).sum()), "full_profile": full, "incomplete_profile": partial, "scalar_fusion": {"sensor_a_rmse": signal_rmse(a_obs), "sensor_b_rmse_when_available": float(np.sqrt(np.mean((b_obs[result.accepted]-true_signal[result.accepted])**2))), "fused_rmse": signal_rmse(fused), "units": "arbitrary synthetic units"}},
        "vehicle_footprints": {"centre_distance_m": float(np.linalg.norm(centre_b)), "gap_at_0_degrees_m": gaps[0], "gap_at_90_degrees_m": gaps[1]},
        "metric_alignment": {"true_scale": 1.75, "estimated_scale": model.scale, "control_count": 24, "held_out_count": 56, "identity_assumption_rmse_m": before, "after_rmse_m": after},
    }
    (out/"demo_results.json").write_text(json.dumps(summary,indent=2)+"\n")
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("demo_outputs"))
    args = parser.parse_args()
    print(json.dumps(run(args.out), indent=2))
