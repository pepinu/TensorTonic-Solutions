import numpy as np

def leaky_relu(x, alpha=0.01):
    """
    Vectorized Leaky ReLU implementation.
    """
    out = np.asarray(x, dtype=float)
    leak_indices = np.where(out < 0)
    out[leak_indices] *= alpha
    return out
