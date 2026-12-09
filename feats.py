"""Time-domain features per channel: MAV, RMS, WL, ZC, SSC (40 dims for 8 channels)."""
import numpy as np


def features(X, thr=0.0):
    """X: (N, 8, 80). thr = 0 gives the threshold-free ZC/SSC used in the paper."""
    d = np.diff(X, axis=-1)
    mav = np.abs(X).mean(-1)
    rms = np.sqrt((X ** 2).mean(-1))
    wl = np.abs(d).sum(-1)
    a, b = X[..., :-1], X[..., 1:]
    zc = ((a * b < 0) & (np.abs(a - b) >= thr)).sum(-1)
    d1, d2 = X[..., 1:-1] - X[..., :-2], X[..., 1:-1] - X[..., 2:]
    ssc = ((d1 * d2 > 0) & ((np.abs(d1) >= thr) | (np.abs(d2) >= thr))).sum(-1)
    return np.concatenate([mav, rms, wl, zc, ssc], axis=1).astype(np.float64)
