import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    a_mat = np.asarray(A, dtype=np.float64)
    b_mat = np.asarray(B, dtype=np.float64)
    return np.matmul(a_mat, b_mat)
