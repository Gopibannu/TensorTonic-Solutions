import numpy as np

def covariance_matrix(X):
    X = np.asarray(X, dtype=float)

    return (X - np.mean(X, axis=0)).T @ (X - np.mean(X, axis=0)) / (X.shape[0] - 1)