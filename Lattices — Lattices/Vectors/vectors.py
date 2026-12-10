import numpy as np

v, w, u = np.array([2, 6, 3]), np.array([1, 0, 0]), np.array([7, 7, 2])
print('Here is the flag:', 6 * u.dot(2 * v - w))
