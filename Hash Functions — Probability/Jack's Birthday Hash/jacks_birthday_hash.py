import math


def calculate_unique_secrets(n, p):
    return math.ceil(math.log(1 - p, 1 - 2 ** -n))


print('Here is the flag:', calculate_unique_secrets(11, 0.5))
