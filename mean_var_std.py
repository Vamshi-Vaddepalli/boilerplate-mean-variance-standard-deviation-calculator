import numpy as np

def calculate(arr):
    if type(arr) != list:
        raise TypeError("Input must be list")
    if len(arr) < 9 or len(arr) > 9:
        raise ValueError("List must contain nine numbers.")
    
    np3x3 = np.array(arr).reshape(3,3)
    calculations = {
              'mean': [np3x3.mean(axis=0).tolist(), np3x3.mean(axis=1).tolist(), np3x3.mean().tolist()],
              'variance': [np3x3.var(axis=0).tolist(), np3x3.var(axis=1).tolist(), np3x3.var().tolist()],
              'standard deviation': [np3x3.std(axis=0).tolist(), np3x3.std(axis=1).tolist(), np3x3.std().tolist()],
              'max': [np3x3.max(axis=0).tolist(), np3x3.max(axis=1).tolist(), np3x3.max().tolist()],
              'min': [np3x3.min(axis=0).tolist(), np3x3.min(axis=1).tolist(), np3x3.min().tolist()],
              'sum': [np3x3.sum(axis=0).tolist(), np3x3.sum(axis=1).tolist(), np3x3.sum().tolist()]
            }
  
    return calculations