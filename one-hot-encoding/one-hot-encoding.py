import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    arr= np.array(y,dtype=int)
    n=arr.shape[0]
    k = num_classes if num_classes is not None else int(arr.max()) + 1
    print((n,k))
    zeros=np.zeros((n,k))
    for row, index in zip(zeros, arr):
        # Set the position corresponding to the class label to 1
        row[index] = 1
    return zeros