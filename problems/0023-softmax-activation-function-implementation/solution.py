import torch as t 
import torch.nn.functional as F

def softmax(scores: list[float]) -> list[float]:
    scores = t.FloatTensor(scores)
    result = F.softmax(scores, dim=0)
    return result

softmax(scores = [1, 2, 3])