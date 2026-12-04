import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    matrix = np.zeros(shape=(n , n ))
    for i in range(n):
        for j in range(n):
            if i <= j :
                matrix[i][j] = 1


    return matrix