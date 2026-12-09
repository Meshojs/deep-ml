import numpy as np

def compressed_row_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix to its Compressed Row Sparse (CSR) representation.

    :param dense_matrix: 2D list representing a dense matrix
    :return: A tuple containing (values array, column indices array, row pointer array)
    """
    values = []
    col_indices = []
    row_pointer = [0]
    dense_matrix = np.array(dense_matrix)

    for i in range(dense_matrix.shape[0]):
        for j in range(dense_matrix.shape[1]):
            if dense_matrix[i][j] != 0:
                values.append(dense_matrix[i][j])
                col_indices.append(j)
        row_pointer.append(len(values))


    return values, col_indices , row_pointer
