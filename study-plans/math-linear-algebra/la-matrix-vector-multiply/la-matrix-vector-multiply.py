import numpy as np

def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
    """
    Returns the matrix-vector product as a float64 array.
    """
    A_arr = np.asarray(A, dtype=np.float64)
    x_arr = np.asarray(x, dtype=np.float64)

    return A_arr @ x_arr