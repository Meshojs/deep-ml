import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    ashape= a.shape[0]
    lowert = np.tril(np.ones((ashape , ashape)))

    return lowert @ a
