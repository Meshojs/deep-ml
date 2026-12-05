import numpy as np

def sigmoid(x):
    return 1 / ( 1 + np.exp(-x))

def relu_dash(x):
    res = 1 if x > 0 else 0
    return res

def activation_derivatives(x: float) -> dict[str, float]:
    """
    Compute the derivatives of Sigmoid, Tanh, and ReLU at a given point x.

    Args:
        x: Input value

    Returns:
        Dictionary with keys 'sigmoid', 'tanh', 'relu' and their derivative values
    """

    tanh_d = ( 1 - np.tanh(x) ** 2)
    sigmoid_d = sigmoid(x)* (1 - sigmoid(x))
    relu_d = relu_dash(x)

    return {'sigmoid': sigmoid_d, 'tanh': tanh_d, 'relu': relu_d}
