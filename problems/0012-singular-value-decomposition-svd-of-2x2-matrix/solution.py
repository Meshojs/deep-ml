
import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix using one Jacobi rotation.

    Args:
        A: A 2x2 numpy array

    Returns:
        Tuple (U, S, Vt) where A ≈ U @ diag(S) @ Vt
        - U: 2x2 orthogonal matrix
        - S: length-2 array of singular values
        - Vt: 2x2 orthogonal matrix (transpose of V)
    """
    # Your code here

    # getting V -> ATA

    getting_v = A.T @ A
    eigenvalues, eigenvectors = np.linalg.eig(getting_v)
    S = sorted([float(np.sqrt(e)) for e in eigenvalues if e != 0 ], reverse=True)
    U = eigenvectors
    Vt = eigenvectors.T

    return U , S , Vt
