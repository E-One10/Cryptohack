import numpy as np


def gaussian_reduction(v1, v2):
    while True:
        if v2.dot(v2) < v1.dot(v1):
            v1, v2 = v2, v1
        m = round(v1.dot(v2) / v1.dot(v1))
        if not m:
            return v1, v2
        v2 = v2 - m * v1


v, u = np.array([846835985, 9834798552]), np.array([87502093, 123094980])
w, z = gaussian_reduction(v, u)
print('Here is the flag:', w.dot(z))
