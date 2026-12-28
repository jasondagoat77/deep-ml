import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    if mode == 'row':
        means = (np.sum(np.array(matrix), axis = 1) / len(matrix[0]))
    if mode == 'column':
        means = (np.sum(np.array(matrix), axis = 0) / len(matrix))
    return means