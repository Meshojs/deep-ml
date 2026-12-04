import numpy as np

def scatter_add(values, indices, n_bins):
    onehot = (indices[:, None] == np.arange(n_bins)).astype(values.dtype)
    return values @ onehot