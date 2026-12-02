"""Illustrative multisensor time alignment and measurement quality checks.

This is a new, independent teaching example, not RUDI research source code.
All demonstration observations are synthetic.
"""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Alignment:
    index: np.ndarray
    offset_s: np.ndarray
    accepted: np.ndarray


def align_nearest(reference_s, sample_s, max_offset_s):
    """Find the nearest time in a sorted stream; reject excessive offsets."""
    ref = np.asarray(reference_s, dtype=float)
    t = np.asarray(sample_s, dtype=float)
    if ref.ndim != 1 or t.ndim != 1 or t.size == 0:
        raise ValueError("Time streams must be 1D and sample stream nonempty")
    if not np.all(np.isfinite(ref)) or not np.all(np.isfinite(t)):
        raise ValueError("Timestamps must be finite")
    if np.any(np.diff(t) <= 0) or not np.isfinite(max_offset_s) or max_offset_s < 0:
        raise ValueError("Sample times must increase; tolerance must be nonnegative")
    right = np.clip(np.searchsorted(t, ref), 0, t.size - 1)
    left = np.maximum(right - 1, 0)
    idx = np.where(np.abs(t[left] - ref) <= np.abs(t[right] - ref), left, right)
    offset = t[idx] - ref
    return Alignment(idx, offset, np.abs(offset) <= max_offset_s + 1e-12)


def cross_section_area(x_m, depth_m):
    """Integrate a fully observed nonnegative depth profile, in square metres."""
    x, d = np.asarray(x_m, float), np.asarray(depth_m, float)
    if x.ndim != 1 or d.shape != x.shape or x.size < 2:
        raise ValueError("Supply at least two paired profile samples")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(d)):
        raise ValueError("Profile must be finite")
    if np.any(np.diff(x) <= 0) or np.any(d < 0):
        raise ValueError("x must increase and depths must be nonnegative")
    return float(np.sum(np.diff(x) * (d[:-1] + d[1:]) / 2))


def report_profile(x_m, depth_m, *, required_span_m, minimum_fraction=0.90):
    """Simple illustrative span gate; not a calibrated reliability probability."""
    area = cross_section_area(x_m, depth_m)
    if not np.isfinite(required_span_m) or required_span_m <= 0 or not 0 < minimum_fraction <= 1:
        raise ValueError("Invalid span or coverage requirement")
    x = np.asarray(x_m, float)
    coverage = min(1.0, float((x[-1] - x[0]) / required_span_m))
    return {"span_fraction": coverage,
            "area_m2": area if coverage >= minimum_fraction else None,
            "accepted": coverage >= minimum_fraction}


def fuse_scalar(values, variances, *, accepted=None):
    """Fuse independent, unbiased scalar observations of the same quantity.

    Inverse-variance weighting assumes known positive variances and independent
    errors. Rejected observations are ignored. Return mean and variance, or
    (None, None) when no observation is available. This is a textbook example,
    not a calibrated uncertainty model for the private research system.
    """
    v = np.asarray(values, dtype=float)
    var = np.asarray(variances, dtype=float)
    if v.ndim != 1 or var.shape != v.shape:
        raise ValueError("Values and variances must be paired 1D arrays")
    mask = np.ones(v.shape, dtype=bool) if accepted is None else np.asarray(accepted, bool)
    if mask.shape != v.shape:
        raise ValueError("Acceptance mask must match observations")
    if not np.any(mask):
        return None, None
    if not np.all(np.isfinite(v[mask])) or not np.all(np.isfinite(var[mask])) or np.any(var[mask] <= 0):
        raise ValueError("Accepted observations require finite values and positive variances")
    weights = 1.0 / var[mask]
    return float(np.sum(weights * v[mask]) / weights.sum()), float(1.0 / weights.sum())
