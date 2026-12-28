import numpy as np
import itertools

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() 
    try:
        reshaped_matrix = np.array(a).reshape(new_shape)
    except Exception as e:
        return []
    return reshaped_matrix.tolist()