import numpy as np


def gram_schmidt(v):
    u = v
    for i in range(1, len(v)):
        for j in range(i):
            mu = v[i].dot(u[j]) / u[j].dot(u[j])
            u[i] = u[i] - mu * u[j]
    return u


v1, v2, v3, v4 = np.array([4, 1, 3, -1]), np.array([2, 1, -3, 4]), np.array([1, 0, -2, 7]), np.array([6, 2, 9, -5])
print('Here is the flag:', '{:.5f}'.format(gram_schmidt([v1, v2, v3, v4])[3][1]))
