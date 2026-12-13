import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.

    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')

    Returns:
        Optimized weights
    """
    # Your code here

    methods = ['batch', 'stochastic', 'mini_batch']
    assert method in methods

    def mse_grad(y_pred, y):
        return 2 * (y_pred - y) / len(y)

    def mse_grad_sgd(y_pred, y):
        return 2 * (y_pred- y) / 1


    if method == "batch":
        for i in range(n_epochs):
            y_pred = X@weights
            out_grad = X.T @ mse_grad(y_pred,y)
            weights = weights - learning_rate * out_grad
        return weights

    elif method == "stochastic":
        for i in range(n_epochs):
            for j in range(0 , X.shape[0] , 1):
                y_pred = X[j:j + 1]@weights
                out_grad = X[j:j + 1].T @ mse_grad(y_pred,y[j:j + 1])
                weights = weights - learning_rate * out_grad
        return weights

    elif method == "mini_batch":
        for i in range(n_epochs):
            for j in range(0 , X.shape[0] , batch_size):
                y_pred = X[j:batch_size + j]@weights
                out_grad = X[j:batch_size + j].T @ mse_grad(y_pred,y[j:batch_size + j])
                weights = weights - learning_rate * out_grad
        return weights
