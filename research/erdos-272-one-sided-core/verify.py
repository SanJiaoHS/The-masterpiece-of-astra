#!/usr/bin/env python3
"""Integer verification and independent finite sanity checks for the interval-core note.

No external packages or network access are needed. Run: python3 verify.py
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd


def require(condition, context):
    if not condition:
        raise ArithmeticError(context)


@lru_cache(None)
def M(v, w):
    return sum(gcd(i, j) == 1 for i in range(1, v + 1) for j in range(1, w + 1))


@lru_cache(None)
def F(v):
    return sum(gcd(i, j) == 1 for j in range(3, v + 1) for i in range(1, j))


def D(p, r):
    return sum(i + j >= 3 for i in range(p + 1) for j in range(r + 1))


def ordinary(p, r):
    return F(p) + F(r) + M(p, r) - int(p * r > 0)


def reserved(p, h, t, r):
    return F(p) + F(r) + M(p, t) - int(p > 0) - M(h, r) + M(h, t)


def finite_proof():
    reciprocal_bound = sum(Fraction(1, q*q) for q in (2, 3, 5, 7, 11, 13)) + Fraction(1, 26)
    require(reciprocal_bound < Fraction(12, 25), reciprocal_bound)
    require(4*23*127 > 106*106, "quadratic form must be positive definite")
    n0, n1 = 0, 0
    w0, w1 = [], []
    for p in range(2, 100):
        for r in range(2, 100 - p):
            excess = D(p, r) - ordinary(p, r)
            require(excess <= 1, ("ordinary", p, r, excess))
            if excess == 1:
                w0.append((p, r))
            n0 += 1
    # For k>=13, r>=2k+1 gives r+k>=40.
    for k in range(1, 13):
        for p in range(k + 1):
            h = k - p
            t = 2*p + 3*h
            for r in range(t+1, 40-k):
                excess = D(p, r) - reserved(p, h, t, r)
                require(excess <= 0, ("reserved", p, h, t, r, excess))
                if excess == 0:
                    w1.append((p, h, t, r))
                n1 += 1
    print(f"Finite proof: ordinary={n0}, reserved={n1}; upper limits 1 and 0 verified.")
    print("Ordinary excess 1 (P,R):", w0)
    print("Reserved excess 0 (P,H,T,R) at minimum T:", w1)


def is_ap(s):
    t = sorted(s)
    return bool(t) and len({v-u for u, v in zip(t, t[1:])}) <= 1


def hull(x, y):
    d = gcd(x, y)
    return set(range(min(0, x, y), max(0, x, y) + 1, d))


def direct_supply(p, r, h=None, t=None):
    xs = [x for x in range(-p, r+1) if x]
    return sum(
        gcd(x, y) == 1 and not is_ap({0, x, y})
        and (h is None or not (x <= h and y > t))
        for x, y in combinations(xs, 2)
    )


def extra_checks():
    # A direct slot count, independent of the totient decomposition.
    n2 = 0
    for p in range(10):
        for r in range(17):
            require(direct_supply(p, r) == ordinary(p, r), ("ordinary slots", p, r))
            for h in range(0, r):
                for t in range(max(2, h), r):
                    require(direct_supply(p, r, h, t) == reserved(p, h, t, r),
                            ("reserved slots", p, h, t, r))
                    n2 += 1
    print(f"Auxiliary: direct reserved-pair counts agree on {n2} rectangles.")

    # The first-gap reduction, including both possible exceptional types.
    gap_cases = set()
    for h in range(2, 65):
        # k>=H, so y>=3H+1 is necessary.
        for y in range(max(3*(h-1)+1, h+2), 360):
            for gap in range(2, min(h, y-h)+1):
                e = y - gap
                if all(gcd(y, z) >= gap for z in range(h, e+1)):
                    gap_cases.add((h, y, e))
    require(gap_cases == {(2, 4, 2), (2, 6, 4)}, gap_cases)
    print("Auxiliary: arithmetic gap cases:", sorted(gap_cases))

    # All translated ground intervals of order <=13 meeting the theorem's
    # length hypothesis; check potential exceptional members by the actual
    # private-hull definition without presupposing their prefix structure.
    checked, exceptional = 0, set()
    for n in range(3, 14):
        for a in range(1, n):
            length = max(2, 2*a)
            if n < a + length + 2:
                continue
            for p in range(a+1):
                u = a - p
                # The shortest I is the most permissive mixed-pair test.
                t = u + length
                xs = [x for x in range(-p, n-p) if x]
                for mask in range(1 << len(xs)):
                    s = {0} | {x for i, x in enumerate(xs) if mask >> i & 1}
                    if len(s) < 4 or is_ap(s) or not any(u < x <= t for x in s):
                        continue
                    checked += 1
                    pr = [(x, y) for x, y in combinations(sorted(s - {0}), 2)
                          if not hull(x, y) <= s]
                    require(pr, ("missing private pair", s))
                    if any(x > u or y <= t for x, y in pr):
                        continue
                    d = min(abs(x) for x in s - {0})
                    require(u // 2 < d <= u and all(x % d == 0 for x in s), ("grid", s))
                    e = 0
                    while (e+1)*d in s:
                        e += 1
                    y = min(x//d for x in s if x > e*d)
                    require((y, e) in ((4, 2), (6, 4)), ("gap", s))
                    exceptional.add((y, e))
    print(f"Auxiliary: {checked} candidate non-AP members checked, gap types {sorted(exceptional)}.")

    # A sharp obstruction to simply extending row independence to length 6.
    p = frozenset(range(1, 8))
    q = frozenset({1, 3, 5, 7})
    signed = {}
    for s, sign in ((p, 1), (q, -1)):
        for deleted in ((), (1,), (7,), (1, 7)):
            signed[s.difference(deleted)] = sign * (-1)**len(deleted)
    fam = list(signed) + [frozenset(range(1, 5)), frozenset(range(4, 8))]
    require(len(set(fam)) == 10 and not frozenset.intersection(*fam), "obstruction nonstar")
    require(all(is_ap(a & b) for a, b in combinations(fam, 2)), "obstruction legality")
    require(max(len(a & b) for a, b in combinations(fam, 2)) == 6, "obstruction length")
    for col in [()] + list(combinations(range(1, 8), 2)):
        require(sum(v for s, v in signed.items() if set(col) <= s) == 0, col)
    print("Auxiliary: the 10-member, 7-point obstruction passes all 22 columns.")


if __name__ == "__main__":
    finite_proof()
    extra_checks()
    print("PASS")
