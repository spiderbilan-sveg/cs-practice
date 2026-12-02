import numpy as np

def make_table(rows, columns):
    return np.arange(rows*columns).reshape(rows,columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return matrix[row_start:row_stop+1, column_start:column_stop+1].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    motrix = matrix.copy
    motrix[row_start:row_stop + 1, column_start:column_stop + 1] = value
    return motrix.tolist()

def matrix_vector_product(matrix, vector):
    return matrix @ vector.tolist()

def matrix_multiply(left, right):
    return left @ right.tolist()

def transpose_matrix(matrix):
    return matrix.T.tolist()

def solve_system(matrix, vector):
    x = np.linalg.solve(matrix, vector)
    return round(x, 6).tolist()

def tensor_channel_mean(tensor):
    return tensor.mean(axis=-1).tolist()

def point_distance(first, second):
    return round(np.linalg.norm(first - second), 6).tolist()

