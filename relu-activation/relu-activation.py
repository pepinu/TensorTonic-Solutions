import numpy as np

def relu(x):
    """
    Implement ReLU activation function.
    """
    # Write code here
    out = np.maximum(0, x)
    return out