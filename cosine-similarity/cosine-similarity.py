import numpy as np

def cosine_similarity(a, b):
    """
    Compute cosine similarity between two 1D NumPy arrays.
    Returns: float in [-1, 1]
    """
    # Write code here
    x = np.dot(a,b)
    y1 = np.linalg.norm(a)
    y2 = np.linalg.norm(b)
    
    if y1 == 0 or y2 == 0:
        n = 0.0
    else:
        n = x/(y1 * y2)
        
    return n
    pass