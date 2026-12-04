import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    f = []
    for idx , i in enumerate(lengths):
        to_app = values.shape[1] - i
        to_app = np.arange(to_app) * 0
        s = np.append(values[idx][:i], to_app)
        f.append(s)

    return np.array(f)
