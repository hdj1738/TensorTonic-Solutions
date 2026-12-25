import numpy as np

def batch_generator(X, y, batch_size, seed=42, drop_last=False):
    order = np.arange(len(X))
    np.random.default_rng(seed).shuffle(order)
    X_batch = []
    y_batch = []
    for index in order.tolist():
        X_batch.append(X[index])
        y_batch.append(y[index])
        if len(X_batch) == batch_size:
            yield np.array(X_batch), np.array(y_batch)
            X_batch = []
            y_batch = []
    if len(X_batch) > 0 and not drop_last:
        yield np.array(X_batch), np.array(y_batch)