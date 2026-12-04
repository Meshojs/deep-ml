import torch

def ones(n: int) -> torch.Tensor:
    """Return a length-n float vector of ones without calling torch.ones."""
    if n == 0 :
        return torch.tensor([])
    else :
        vector = (torch.arange(n) * 0) + 1
        return vector
