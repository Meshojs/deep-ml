import torch

def sigmoid(z: float) -> float:
    z = torch.tensor(z)
    result = torch.sigmoid(z)
    x = round(float(result) , 4)

    return x
