import numpy as np


def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def predict_logistic(X: np.ndarray, weights: np.ndarray, bias: float) -> np.ndarray:
    """
    Implements binary classification prediction using Logistic Regression.

    Args:
        X: Input feature matrix (shape: N x D)
        weights: Model weights (shape: D)
        bias: Model bias

    Returns:
        Binary predictions (0 or 1)
    """
    # Your code here
    y_pred = [ 1 if y_pred >= 0.5 else 0 for y_pred in sigmoid(X@weights + bias) ]
    return np.array(y_pred)
