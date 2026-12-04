import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:

    matrix = np.array(a)
    size = matrix.size
    size_new_shape = new_shape[0] * new_shape[1]

    if size == size_new_shape :
        reshaped_matrix = matrix.reshape(new_shape)
        return reshaped_matrix
    else :
        return []
