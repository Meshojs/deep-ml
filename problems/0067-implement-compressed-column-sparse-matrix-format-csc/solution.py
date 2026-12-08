import numpy as np
def compressed_col_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix into its Compressed Column Sparse (CSC) representation.

    :param dense_matrix: List of lists representing the dense matrix
    :return: Tuple of (values, row indices, column pointer)
    """
    dense_matrix = np.array(dense_matrix)

    values = []
    row_indices = []
    col_pointer = [0]

    for j in range(dense_matrix.shape[1]):
        for i in range(dense_matrix.shape[0]):
            if dense_matrix[i][j] != 0:
                values.append(dense_matrix[i][j])
                row_indices.append(i)
        col_pointer.append(len(values))


    return values, row_indices , col_pointer
