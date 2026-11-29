from math import factorial

for n in range(1, 101):
    # Operators on Q[t]/(t²). Pair represents a + bt.
    a, b = 1, 0
    for j in range(1, n + 1):
        c = j - n
        a, b = a * c, a + b * c
    assert a == 0 and b == (-1)**(n - 1) * factorial(n - 1)
    assert b
print("5,050 factor multiplications; 100 exact reductions modulo t²")
