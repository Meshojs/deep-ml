import numpy as np

def rnn_forward(
    input_sequence: list[list[float]],
    initial_hidden_state: list[float],
    Wx: list[list[float]],
    Wh: list[list[float]],
    b: list[float]) -> list[float]:
    # Your code here

    X = np.array(input_sequence)
    h0 = np.array(initial_hidden_state)
    Wx = np.array(Wx)
    Wh = np.array(Wh)
    b = np.array(b)

    for x in X :
        h0 = np.tanh(Wx@x.T + Wh@h0.T + b)

    return h0
