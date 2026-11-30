import numpy as np

def sample_var_std(x):
    mean = sum(x) / len(x)
    result  = 0
    for i in x:
        result = result + (i - mean) ** 2
    varience = result / (len(x) - 1)
    sd = varience ** 0.5
    return {"variance" : float(varience), "standard_deviation": float(sd)}