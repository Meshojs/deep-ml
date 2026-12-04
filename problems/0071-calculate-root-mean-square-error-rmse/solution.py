import numpy as np

def rmse(y_true, y_pred):
    if len(y_true) == 0 or len(y_pred) == 0:
        raise ValueError
    elif y_true.size != y_pred.size:
        raise ValueError
    else :
        rmse_res = np.sqrt(np.mean((y_true - y_pred)  ** 2))
        return round(rmse_res, 3)