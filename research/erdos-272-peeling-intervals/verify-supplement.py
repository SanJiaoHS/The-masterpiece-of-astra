#!/usr/bin/env python3
"""Proof checks and auxiliary tests for the peeling supplement, Python 3.8+."""
from fractions import Fraction
from itertools import combinations
from math import comb, gcd


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def ordinary_cells(p, r):
    # This is exactly the count of integer pairs 0<=l<=p,0<=j<=r,l+j>=3.
    return sum(max(0, r - max(0, 3-l) + 1) for l in range(p+1))


def proof_loops():
    require(sum(Fraction(1, q*q) for q in (2, 3, 5, 7, 11, 13))
            + Fraction(1, 26) < Fraction(12, 25), "prime tail")
    require(105**2 - 100*105 - 500 >= 0 and 104**2 - 100*104 - 400 >= 0,
            "quadratic cutoffs")
    m = [[0]*105 for _ in range(105)]
    f = [0]*105
    for i in range(1, 105):
        for j in range(1, 105):
            m[i][j] = (m[i-1][j]+m[i][j-1]-m[i-1][j-1]+int(gcd(i,j)==1))
        f[i] = sum(gcd(a,b)==1 for b in range(3, i+1) for a in range(1,b))
    n0, n1 = 0, 0
    ex0, ex1 = [], []
    for s in range(3, 105):
        for p in range(s+1):
            r = s-p
            d0 = ordinary_cells(p, r)
            u0 = f[p]+f[r]+m[p][r]-int(p*r>0)
            limit = int(min(p,r)>=2)
            n0 += 1
            require(d0-u0 <= limit, ("ordinary",p,r,d0,u0))
            if d0>u0:
                ex0.append((p,r,d0-u0))
            if s>=104:
                continue
            d = d0
            for h in range(r):
                # Remove the row with right reach h; those with r>=h+1 survive.
                d -= max(0, p-max(0,3-h)+1)
                u = u0-m[h][r]+m[h][h]+int(h>0)
                require(d-u <= limit, ("interval",p,r,h,d,u))
                n1 += 1
                if d>u:
                    ex1.append((p,r,h,d-u))
    require(ex0 == [(2,2,1),(4,4,1),(6,6,1)], ex0)
    require(ex1 == [(2,2,0,1),(2,4,1,1)], ex1)
    print("Ordinary rectangles:", n0, "positive (P,R,excess):", ex0)
    print("Interval rectangles:", n1, "positive (P,R,H,excess):", ex1)


def is_ap(s):
    v = sorted(s)
    return bool(v) and len({b-a for a,b in zip(v,v[1:])}) <= 1


def hull(a,b):
    return set(range(min(a,b,0),max(a,b,0)+1,gcd(a,b)))


def test_grid():
    # Independent stress test of the structural private-pair lemma:
    # a non-AP centered set all of whose failed pair tests straddle a
    # positive cut has a private pair with a non-AP trace.
    cases = 0
    traces = 0
    for p in range(13):
        n = 12-p
        v = list(range(-p,0))+list(range(1,n+1))
        for mask in range(1<<len(v)):
            x = {0} | {a for i,a in enumerate(v) if mask >> i & 1}
            if len(x)<4 or is_ap(x):
                continue
            priv = [(a,b) for a,b in combinations(sorted(x-{0}),2) if not hull(a,b)<=x]
            require(priv, ("private pair missing",x))
            cases += 1
            for h in range(1,n):
                if all(1<=a<=h<b for a,b in priv):
                    require(any(not is_ap(x.intersection(range(a,b+1))) for a,b in priv),
                            ("trace lemma",x,h,priv))
                    traces += 1
    print("Auxiliary non-AP sets:", cases, "mixed-only cut cases:", traces)


def test_direct_rectangles():
    # Count directly from the pairs, excluding only bad pairs straddling H
    # except (H,H+1). Compare with the line bound on small full rectangles.
    checked = 0
    for p in range(13):
        for r in range(1,14):
            if p+r<3:
                continue
            pairs = [(a,b) for a,b in combinations([i for i in range(-p,r+1) if i],2)
                     if gcd(a,b)==1 and not is_ap({0,a,b})]
            for h in range(r):
                d = sum(i+j>=3 for i in range(p+1) for j in range(h+1,r+1))
                u = sum(not (1<=a<=h<b and (a,b)!=(h,h+1)) for a,b in pairs)
                require(d-u<=int(min(p,r)>=2),("direct",p,r,h,d,u))
                checked += 1
    print("Auxiliary slot-by-slot rectangle checks:", checked)


def scope_test():
    # Center 7, avoider intersection exactly [13,14]. Original length
    # condition would require L>=22. Both endpoint-avoider cores are empty.
    n, c = 25, 7
    core = {13,14}
    avoiders = [set(range(i,j+1)) for i in range(8,14) for j in range(14,26)]
    avoiders[-12].add(1)  # the single altered interval [13,14]
    f = avoiders+[{c}|set(t) for k in (1,2) for t in combinations(
        [x for x in range(1,n+1) if x!=c],k) if core.intersection(t)]
    require(len({frozenset(s) for s in f})==len(f), "duplicate")
    require(set.intersection(*avoiders)==core, "core")
    require(all(is_ap(a & b) for a,b in combinations(f,2)), "example legality")
    require(not any(set.intersection(*(s for s in f if x not in s)) for x in (1,n)),
            "endpoint cores")
    require(sum(not is_ap(s) for s in avoiders) == 1, "altered interval")
    bound=comb(n,2)+1+min(c-1,n-c)//2
    print("Scope witness N=25, c=7, L=2: members",len(f),"avoiders",len(avoiders),
          "maximum intersection", max(len(a&b) for a,b in combinations(f,2)),
          "upper bound",bound,"B(25)",comb(n,2)+1+(n-1)//4)


if __name__=="__main__":
    proof_loops()
    test_grid()
    test_direct_rectangles()
    scope_test()
    print("PASS")
