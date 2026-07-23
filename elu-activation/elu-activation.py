import numpy as np

def elu(x, alpha):
    """
    Apply ELU activation to each element.
    """
    out = np.asarray(x, dtype=float)
    neg_indices = np.where(out <= 0)
    out[neg_indices] = alpha * (np.exp(out[neg_indices]) - 1) 
    out = out.tolist()
    return out