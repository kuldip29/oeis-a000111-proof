"""Exact check of the OEIS A000111 g.f. continued fraction (formerly labeled conjecture).

Evaluates 1 + T(0)*x/(1-x), truncated with T(D) = 1, as a power series over Q,
and compares with A000111. Also checks the tail identity T(k) = (1-(k+1)x)/J(k)
against Hanna's J-fraction truncated with J(D) = 1-(D+1)x.
Pure Python, no dependencies.
"""
from fractions import Fraction as F

N = 16   # number of coefficients
D = 14   # truncation depth

A000111 = [1, 1, 1, 2, 5, 16, 61, 272, 1385, 7936, 50521, 353792,
           2702765, 22368256, 199360981, 1903757312]

def poly(*c):
    p = [F(0)] * N
    for i, v in enumerate(c):
        p[i] = F(v)
    return p

def add(a, b): return [a[i] + b[i] for i in range(N)]
def scale(a, s): return [s * v for v in a]

def mul(a, b):
    c = [F(0)] * N
    for i in range(N):
        if a[i]:
            for j in range(N - i):
                c[i + j] += a[i] * b[j]
    return c

def inv(a):
    assert a[0] != 0, "denominator not invertible"
    b = [F(0)] * N
    b[0] = 1 / a[0]
    for n in range(1, N):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0]
    return b

# Conjectured continued fraction: T(k) = 1 - c/(c - 2(1-(k+1)x)(1-(k+2)x)/T(k+1))
T = {D: poly(1)}
for k in range(D - 1, -1, -1):
    c = poly(0, 0, (k + 1) * (k + 2))
    q = mul(poly(1, -(k + 1)), poly(1, -(k + 2)))
    den = add(c, scale(mul(q, inv(T[k + 1])), -2))
    T[k] = add(poly(1), scale(mul(c, inv(den)), -1))
f = add(poly(1), mul(mul(T[0], poly(0, 1)), inv(poly(1, -1))))

# Hanna's J-fraction: J(k) = 1-(k+1)x - ((k+1)(k+2)/2) x^2 / J(k+1)
J = {D: poly(1, -(D + 1))}
for k in range(D - 1, -1, -1):
    J[k] = add(poly(1, -(k + 1)),
               scale(mul(poly(0, 0, F((k + 1) * (k + 2), 2)), inv(J[k + 1])), -1))

series = [int(v) for v in f]
print("formula :", series)
print("A000111 :", A000111)
assert series == A000111, "MISMATCH"
for k in range(D + 1):
    assert T[k] == mul(poly(1, -(k + 1)), inv(J[k])), f"tail identity fails at k={k}"
print(f"OK: series matches A000111 for n < {N}; T(k) = (1-(k+1)x)/J(k) for all k <= {D}.")
