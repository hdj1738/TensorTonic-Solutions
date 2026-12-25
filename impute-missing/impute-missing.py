import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    arr=np.asarray(X,dtype=float)
    if strategy=="mean":
        col=np.nanmean(arr,axis=0)
    else:
        col=np.nanmedian(arr,axis=0)
    clean_arr=np.where(np.isnan(arr),col,arr)
    clean_arr=np.where(np.isnan(clean_arr),0,clean_arr)
    return clean_arr
    # Write code here
