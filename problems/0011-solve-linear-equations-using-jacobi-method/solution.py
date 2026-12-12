import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    # ax + by + cz = m
    #
    # x = (m - cz - by) // a
    # y = (m - cz - ax) // b
    # z = (m - by - ax) // c

    x, y, z = 0, 0, 0

    for i in range(n):
        x , y , z = (
            (b[0] - z * A[0][2] - y * A[0][1]) / A[0][0],
            (b[1] - z * A[1][2] - x * A[1][0]) / A[1][1],
            (b[2] - y * A[2][1] - x * A[2][0]) / A[2][2]
        )

    return [ x, y , z]
