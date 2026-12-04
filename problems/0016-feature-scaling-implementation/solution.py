import numpy as np


def std(x):
    mu = np.mean(x, axis=0)
    std_dev = np.std(x , ddof=0 , axis=0)
    return (x - mu) / std_dev

def minmax(x):
    mn = np.min(x , axis=0)
    mx = np.max(x ,  axis=0)
    return (x - mn) / (mx - mn)


def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    standardized_data = std(data)
    normalized_data = minmax(data)

    return standardized_data, normalized_data
