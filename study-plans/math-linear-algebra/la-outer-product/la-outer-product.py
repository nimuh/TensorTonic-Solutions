import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """

    out = np.zeros((len(u), len(v)))
    
    for i in range(len(u)):
        for j in range(len(v)):
            out[i][j] = u[i] * v[j]

    return out
            