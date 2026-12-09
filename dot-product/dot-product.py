import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    prod  = 0
    for i in range(len(x)):
        prod = prod + x[i] * y[i]
    return prod