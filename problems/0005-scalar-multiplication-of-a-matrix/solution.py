import numpy as np
def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    result = []
    for row in matrix:
        for column in row:
            result.append(column * scalar)
    return np.array(result).reshape(len(matrix[0]), len(matrix))