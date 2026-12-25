import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    # Write code here
    indices = np.arange(N)
    if shuffle:
        rng = np.random.default_rng(seed)
        rng.shuffle(indices)
    folds = np.array_split(indices,k)   
    result = []
    for val_idx in folds:
        train_idx = indices[~np.isin(indices,val_idx)]
        result.append({
            "train_idx" :train_idx.tolist(),
            "val_idx" : val_idx.tolist()
        })
    return result
    pass