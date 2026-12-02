"""Illustrative planar vehicle footprints and distance calculations.

New, independent geometry example. It does not contain AutoDetect's trained
models, camera parameters, inference logic, or research datasets.
"""
import numpy as np


def rectangle(center_xy, length_m, width_m, yaw_rad):
    """Return four counter-clockwise footprint corners on a metric plane."""
    center = np.asarray(center_xy, float)
    if center.shape != (2,) or not np.all(np.isfinite(center)):
        raise ValueError("A finite planar centre is required")
    if not np.all(np.isfinite([length_m, width_m, yaw_rad])) or min(length_m, width_m) <= 0:
        raise ValueError("Invalid rectangle dimensions or angle")
    local = np.array([[-1,-1], [1,-1], [1,1], [-1,1]], float)
    local *= np.array([length_m, width_m]) / 2
    c, s = np.cos(yaw_rad), np.sin(yaw_rad)
    rot = np.array([[c,-s], [s,c]])
    return local @ rot.T + center


def _edges(poly):
    return zip(poly, np.roll(poly, -1, axis=0))


def _overlaps(a, b):
    # Separating-axis theorem for convex rectangles.
    for p in (a, b):
        for start, end in _edges(p):
            v = end - start
            normal = np.array([-v[1], v[0]])
            pa, pb = a @ normal, b @ normal
            if pa.max() < pb.min() - 1e-10 or pb.max() < pa.min() - 1e-10:
                return False
    return True


def _point_segment_distance(p, a, b):
    ab = b - a
    u = np.clip(np.dot(p - a, ab) / np.dot(ab, ab), 0., 1.)
    return float(np.linalg.norm(p - (a + u * ab)))


def footprint_gap(a, b):
    """Nonnegative gap between closed rectangular footprints (zero on contact)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.shape != (4,2) or b.shape != (4,2) or not np.all(np.isfinite([a,b])):
        raise ValueError("Expected two finite 4x2 rectangles")
    for p in (a,b):
        if any(np.linalg.norm(e - s) < 1e-12 for s,e in _edges(p)):
            raise ValueError("Degenerate rectangle")
    if _overlaps(a, b):
        return 0.0
    return min(_point_segment_distance(p, s, e)
               for points, polygon in ((a,b), (b,a))
               for p in points for s,e in _edges(polygon))
