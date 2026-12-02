"""Illustrative similarity alignment of two sets of corresponding 3D points.

Independent standard least-squares example (SVD); no private refinement model,
training pipeline, calibration data or original research implementation.
"""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Similarity:
    scale: float
    rotation: np.ndarray
    translation: np.ndarray

    def apply(self, points):
        return self.scale * (np.asarray(points, float) @ self.rotation.T) + self.translation


def fit_similarity(source, target):
    """Estimate proper rotation, positive scale and translation from pairs."""
    x, y = np.asarray(source, float), np.asarray(target, float)
    if x.ndim != 2 or x.shape != y.shape or x.shape[1] != 3 or len(x) < 4:
        raise ValueError("At least four corresponding 3D points are required")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        raise ValueError("Correspondences must be finite")
    xc, yc = x - x.mean(0), y - y.mean(0)
    if np.linalg.matrix_rank(xc) < 3 or np.linalg.matrix_rank(yc) < 3:
        raise ValueError("A nondegenerate 3D calibration configuration is required")
    u, singular, vt = np.linalg.svd(yc.T @ xc / len(x))
    sign = np.ones(3)
    if np.linalg.det(u @ vt) < 0:
        sign[-1] = -1
    rotation = u @ np.diag(sign) @ vt
    variance = np.sum(xc**2) / len(x)
    scale = float(np.dot(singular, sign) / variance)
    if scale <= 0:
        raise ValueError("Positive scale is required")
    translation = y.mean(0) - scale * (rotation @ x.mean(0))
    return Similarity(scale, rotation, translation)


def rmse_m(predicted, reference):
    """Root mean square Euclidean distance between paired points in metres."""
    p, q = np.asarray(predicted, float), np.asarray(reference, float)
    if p.ndim != 2 or p.shape != q.shape or p.shape[1] != 3 or len(p) == 0:
        raise ValueError("Nonempty paired 3D points required")
    if not np.all(np.isfinite(p)) or not np.all(np.isfinite(q)):
        raise ValueError("Points must be finite")
    return float(np.sqrt(np.mean(np.sum((p-q)**2, axis=1))))
