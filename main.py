import math

try:
    x, y = map(int, input().split())
    d = y - x

    if d == 0:
        print(0)
    else:
        k = math.isqrt(d)
        if d == k * k:
            print(2 * k - 1)
        elif d <= k * k + k:
            print(2 * k)
        else:
            print(2 * k + 1)
except EOFError:
    pass
