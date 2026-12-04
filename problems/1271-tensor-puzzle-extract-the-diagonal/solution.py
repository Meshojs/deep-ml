import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    diag_ele = []
    for i in range(len(A)):
        diag_ele.append(A[i][i])

    return np.array(diag_ele)