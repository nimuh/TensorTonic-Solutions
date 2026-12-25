import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    mat_arr = np.asarray(matrix, dtype=np.float64)
    e = np.linalg.eigvals(mat_arr)
    return np.sort(e)