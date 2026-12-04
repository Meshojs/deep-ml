import numpy as np

def to_categorical(x, n_col=None):
    n_ele = len(set(x))
    len_x = len(x)
    if n_col is None :
        n_col = n_ele

    one_hot_encoding = np.zeros(shape=(len_x , n_col))
    one_hot_encoding[np.arange(len_x), x] = 1
    return one_hot_encoding