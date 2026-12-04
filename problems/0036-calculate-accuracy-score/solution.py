import numpy as np

def accuracy_score(y_true, y_pred):
    result = (y_true == y_pred).mean()
    return result
