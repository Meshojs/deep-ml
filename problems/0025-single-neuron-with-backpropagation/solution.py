import numpy as np

def train_neuron(
    features: np.ndarray,
    labels: np.ndarray,
    initial_weights: np.ndarray,
    initial_bias: float,
    learning_rate: float,
    epochs: int,
) -> (np.ndarray, float, list[float]):



    initial_weights = np.array(initial_weights)
    initial_bias = np.array(initial_bias)
    x = np.array(features)
    labels = np.array(labels)
    mse_values = []

    for i in range(epochs):
        z = np.dot(initial_weights,x.T) + initial_bias
        a = 1 / (1 + np.exp(-z))
        m = x.shape[0]
        loss =  np.mean((a - labels) ** 2)
        delta = (a - labels) * (1 * (1 + np.exp(-z)) ** -2) * (np.exp(-z)) 

        gradientW = (2/m) * np.dot(delta,x) 
        gradientB = (2/m) * np.sum(delta)


        mse_values.append(loss)
        initial_weights = initial_weights - learning_rate * gradientW
        initial_bias = initial_bias - learning_rate * gradientB


    updated_weights = [round(i,4) for i in list(initial_weights)]
    updated_bias =  np.round(initial_bias,4)
    mse_values = [round(num, 4) for num in mse_values]


    return updated_weights, updated_bias, mse_values


