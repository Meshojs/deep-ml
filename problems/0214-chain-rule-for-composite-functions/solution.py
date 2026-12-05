import numpy as np

FUNCS = {
    'square': (lambda u: u**2,   lambda u: 2*u),
    'sin':    (np.sin,           np.cos),
    'exp':    (np.exp,           np.exp),
    'log':    (np.log,           lambda u: 1/u),
}

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    val, grad = x, 1.0
    for name in reversed(functions):   # right to left
        f, df = FUNCS[name]
        grad *= df(val)                # local derivative at current input
        val = f(val)                   # forward pass
    return grad