import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    false = len(v[~g])
    z = np.arange(false) * 0
    res = np.append(v[g] , z)
    return res
