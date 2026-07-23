import numpy as np

def pad_sequences(seqs, pad_value=0, max_len=None):
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here
    N = len(seqs)
    L = max_len if max_len is not None else max(len(seq) for seq in seqs)
    out = np.full([N, L], fill_value=pad_value)
    
    lengths = [len(x) for x in seqs]

    for i, l in enumerate(lengths):
        if l < L:
            missing_count = L - l
            out[i] = np.append(np.asarray(seqs[i]), np.full(missing_count, pad_value))
            print(out[i])
        else:
            out[i] = seqs[i][:max_len]
    
    return out
    