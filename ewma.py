import numpy as np
import pandas as pd
from config import LAMBDA as L, RHO, WARMUP_WEEKS, MONITORING_START_WEEK, MIN_POINTS, D2

def mcewma(values):
    v = np.asarray(values, dtype=float)
    out = pd.DataFrame({"value": v, "forecast": np.nan, "lcl": np.nan, "ucl": np.nan, "signal": False})
    idx = np.flatnonzero(~np.isnan(v))
    x, k = v[idx], len(idx)
    if k < MIN_POINTS:
        return out
    w0 = max(1, min(WARMUP_WEEKS, k - 1))
    fc, z = np.full(k, np.nan), np.mean(x[:w0])
    for i in range(1, k):
        fc[i], z = z, L * x[i] + (1 - L) * z
    e = x - fc
    sigma = np.mean(np.abs(np.diff(e[1:]))) / D2
    if not sigma > 0:
        return out
    lim = RHO * sigma * np.sqrt(L / (2 - L))
    lo, hi, sig, w = np.full(k, np.nan), np.full(k, np.nan), np.zeros(k, bool), 0.0
    for i in range(1, k):
        lo[i], hi[i] = fc[i] + (-lim - (1 - L) * w) / L, fc[i] + (lim - (1 - L) * w) / L
        w = L * e[i] + (1 - L) * w
        sig[i] = i >= MONITORING_START_WEEK - 1 and abs(w) > lim
    out.loc[idx, ["forecast", "lcl", "ucl"]] = np.column_stack([fc, lo, hi])
    out.loc[idx, "signal"] = sig
    return out
