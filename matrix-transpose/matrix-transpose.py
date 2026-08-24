import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
    #A = np.array(A)
    m = len(A)
    n = len(A[0])
    result = np.zeros((n, m))

    for i in range(m):
        for j in range(n):
            result[j][i] = A[i][j]

    return result
    pass
