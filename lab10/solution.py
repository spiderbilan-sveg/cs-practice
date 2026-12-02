import numpy as np

def make_table(rows, columns):
    return np.arange(rows*columns).reshape(rows,columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    motrix = np.array(matrix).copy
    motrix[row_start:row_stop + 1, column_start:column_stop + 1] = [value]
    return motrix.tolist()

def matrix_vector_product(matrix, vector):
    return (np.array(matrix) @ np.array(vector)).tolist()

def matrix_multiply(left, right):
    return (np.array(left) @ np.array(right)).tolist()

def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()

def solve_system(matrix, vector):
    x = np.linalg.solve(np.array(matrix), np.array(vector))
    return np.round(x, 6).tolist()

def tensor_channel_mean(tensor):
    return np.array(tensor).mean(axis=-1).tolist()

def point_distance(first, second):
    res = np.linalg.norm(np.array(first) - np.array(second))
    return np.round(res, 6).tolist()

