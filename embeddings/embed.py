import numpy as np

def embed_text(text: str):
    np.random.seed(len(text))
    return np.random.rand(128)
