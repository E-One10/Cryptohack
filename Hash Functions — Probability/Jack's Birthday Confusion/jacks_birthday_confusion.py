import math


def calculate_unique_secrets(n, p):
    return math.ceil(math.sqrt(-2 ** (n + 1) * math.log1p(-p)))


print('Here is the flag:', calculate_unique_secrets(11, 0.75))
