import sympy

v1, v2, v3 = [6, 2, -3], [5, 1, 4], [2, 7, 1]
print('Here is the flag:', abs(sympy.Matrix([v1, v2, v3]).det()))
