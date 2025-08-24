import torch as t 
from typing import List

def log_softmax(scores: List[float]) -> t.Tensor:
    scores = t.FloatTensor(scores)
    res = t.nn.functional.log_softmax(scores , dim=0)
    return res

