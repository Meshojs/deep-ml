import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    out = []
    for i in range(len(a)):
        out.append( a[i] - a[i-1])
    out[0] = a[0]
    return np.array(out)
