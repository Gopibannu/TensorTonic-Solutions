import numpy as np

def sample_var_std(x):
    n = len(x)
    total = 0
    for i in x:
        total += i
    mean = total / n
    result  = 0
    for i in x:
        result = result + (i - mean) ** 2
    varience = result / (n - 1)
    sd = varience ** 0.5
    return {"variance" : float(varience), "standard_deviation": float(sd)}