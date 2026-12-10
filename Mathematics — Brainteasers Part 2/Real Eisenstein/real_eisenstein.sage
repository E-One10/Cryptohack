PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103]
ct = 1350995397927355657956786955603012410260017344805998076702828160316695004588429433
m = matrix(len(PRIMES) + 1)
for i in range(m.nrows() - 1):
    m[i, i] = 1
    m[i, -1] = round(2 ** 256 * sqrt(PRIMES[i]))
m[-1, -1] = ct
print('Here is the flag:', ''.join(chr(-i) for i in m.LLL()[0] if i < 0))
