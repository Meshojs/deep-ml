
import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    v = np.arange(n_bins)
    a = a.tolist()
    f = []
    for idx, element in enumerate(v) :
        c = a.count(element)
        f.append(c)

    return np.array(f)
