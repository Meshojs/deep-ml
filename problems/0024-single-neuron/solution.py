import numpy as np
def single_neuron_model(features: list[list[float]],
                        labels: list[int],
                        weights: list[float], 
                        bias: float):
    x = np.dot(features , weights) + bias
    y = 1 / (1+np.exp(-x))
    z = np.array( [ round(i,4) for i in y]).tolist()
    MSE = np.mean((labels - y)**2).item()
    tuple_of_data = (
        z , round(MSE , 4)
    )
    return tuple_of_data
    