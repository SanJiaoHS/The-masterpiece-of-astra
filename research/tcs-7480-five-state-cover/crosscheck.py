#!/usr/bin/env python3
"""Independent small-case checks, not a replacement for verify.cpp.

Exact rational arithmetic on all 728 connected labeled simple graphs on five
vertices, then 32 weighted examples with some missing edges. The augmented
visited-set recurrence does not use inclusion-exclusion or forest enumeration.
"""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

V = tuple(range(5))
E = tuple(combinations(V, 2))
B = Q(25, 3)


def require(cond):
    if not cond:
        raise ArithmeticError("cross-check failed")


def solve(M, b):
    """Gaussian elimination on a positive-definite principal minor."""
    n = len(b)
    a = [[Q(x) for x in row] + [Q(r)] for row, r in zip(M, b)]
    for i in range(n):
        require(a[i][i] > 0)
        for j in range(i+1, n):
            if a[j][i]:
                q = a[j][i] / a[i][i]
                for k in range(i+1, n+1):
                    a[j][k] -= q * a[i][k]
    x = [Q(0)] * n
    for i in reversed(range(n)):
        x[i] = (a[i][n] - sum(a[i][j] * x[j] for j in range(i+1, n))) / a[i][i]
    return x


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def principal(L, S):
    return [[L[i][j] for j in S] for i in S]


def cover(L, mass):
    """Expected time with vertex masses 'mass', from every singleton start."""
    t = {(31, i): Q(0) for i in V}
    for mask in range(30, 0, -1):
        S = [i for i in V if mask & (1 << i)]
        rest = [j for j in V if j not in S]
        rhs = [mass[i] - sum(L[i][j]*t[mask | (1 << j), j] for j in rest)
               for i in S]
        t.update({(mask, i): u for i, u in zip(S, solve(principal(L, S), rhs))})
    return [t[1 << i, i] for i in V]


def laplacian(w):
    L = [[0]*5 for i in V]
    for (i, j), x in zip(E, w):
        L[i][i] += x
        L[j][j] += x
        L[i][j] = L[j][i] = -x
    return L


def connected(w):
    S = {0}
    for _ in range(4):
        for (i, j), x in zip(E, w):
            if x and (i in S or j in S):
                S.update((i, j))
    return len(S) == 5


def check(w, idx):
    L = laplacian(w)
    d = [L[i][i] for i in V]
    T = sum(d)
    p = [Q(v, T) for v in d]
    c = cover(L, d)
    A = dot(p, c)
    var = sum(p[i] * (Q(-L[i][j], d[i]) - Q(1, 4))**2
              for i in V for j in V if i != j)
    h = {}
    for k in range(1, 5):
        for U in combinations(V, k):
            S = [i for i in V if i not in U]
            z = [d[i] for i in S]
            h[U] = dot(z, solve(principal(L, S), z)) / T
    require(A == sum((-1)**(len(U)+1)*z for U, z in h.items()))
    single_pair = sum(h[i,] for i in V) - sum(h[e] for e in E)
    D3 = A - single_pair - 2
    require(D3 >= Q(7, 3) + var)
    # Here resistances come from a grounded solve, not the C++ forest sum.
    lower = Q(0)
    for i, j in E:
        S = [k for k in V if k != j]
        b = [int(k==i) for k in S]
        R = dot(b, solve(principal(L, S), b))
        a = Q(1, 2) + p[i] - p[j]
        require(h[i,j] <= a*h[i,] + (1-a)*h[j,] - T*a*(1-a)*R)
        lower += T*(Q(1, 4) - p[i]**2 - p[j]**2 - 3*p[i]*p[j])*R
    require(single_pair >= lower >= 4)
    require(A >= B + var)
    require((A == B) == (len(set(w)) == 1))
    if A <= B + Q(1, 36):
        require(min(c) >= B/2)
    # Inhomogeneous holding, nonzero for every tested graph.
    s = [(idx*(i+2)+i*i+1) % 9 for i in V]
    m = [x+y for x,y in zip(d,s)]
    u = cover(L, m)
    require(dot(m,u) > B*sum(m))
    # Reversal: d^T K s = s^T K d, with Kd=c and Ks=u-c.
    require(dot(d,u)-dot(d,c) == dot(s,c))
    require(dot(s,u)-dot(s,c) >= sum(Q(y*y,x) for x,y in zip(d,s)))
    return A


def main():
    count = eq = 0
    for mask in range(1024):
        w = [(mask >> i) & 1 for i in range(10)]
        if connected(w):
            count += 1
            eq += int(check(w, mask) == B)
    require((count,eq)==(728,1))
    print(f"simple_connected={count} equality_cases={eq}")
    rng = Random(7480)
    weights = [[1]*9+[2], [1, 1, 1, 1, 1, 1, 1, 1, 1, 10**6],
               [1, 0, 0, 0, 10, 0, 0, 100, 0, 10**5],
               [1, 1, 1, 1, 10**4, 0, 0, 0, 0, 10**4]]
    while len(weights) < 32:
        w = [rng.choice((0,0,1,2,3,7,19,110,900)) for _ in E]
        if connected(w):
            weights.append(w)
    for j, w in enumerate(weights):
        check(w,j)
    print(f"weighted_connected={len(weights)} with_holding={count+len(weights)}")
    print("PASS: rational finite examples only; run verify.cpp for the sign proof.")


if __name__ == "__main__":
    main()

