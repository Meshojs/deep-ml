
from math import ceil
import numpy as np

def batch_iterator(X, y=None, batch_size=64):

    step = ceil(len(X)/ batch_size)


    if y is not None:
        f = []
        for i in range(0, len(X), batch_size):
                f.append([X[i:batch_size + i], y[i: batch_size + i]])

        return f

    if y is None:
        f = []
        for i in range(0, len(X), batch_size):
                f.append([X[i:batch_size + i]])
        return f

