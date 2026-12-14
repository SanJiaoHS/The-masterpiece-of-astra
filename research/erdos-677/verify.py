#!/usr/bin/env python3
"""Exact finite checks accompanying the research note; Python 3.10+, stdlib only.

This does not prove the analytic estimates, determine a uniform threshold, or
resolve Erdős 677.  It checks the elementary reductions on explicit finite grids.
"""
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def require(condition, *context):
    if not condition:
        raise AssertionError(context)


def primes_up_to(n):
    flag = bytearray([1]) * (n + 1)
    flag[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if flag[p]:
            for j in range(p * p, n + 1, p):
                flag[j] = 0
    return [p for p, ok in enumerate(flag) if ok]


def check_indicators():
    """Two independent ways to count, plus endpoint inequalities in (5)."""
    limit = 220
    primes = primes_up_to(limit)
    count = pairs = 0
    for k in range(1, 41):
        support, arc = [], []
        for u in range(limit - k + 1):
            product = prod(range(u + 1, u + k + 1))
            left = {p for p in primes if product % p == 0}
            right = {p for p in primes if p > k and u % p >= p - k}
            require({p for p in left if p > k} == right, k, u)
            require(all(p in left for p in primes if p <= k), k, u)
            count += sum(p > k for p in primes)
            support.append(left)
            arc.append(right)
        for m in range(k, limit - k + 1):
            for n in range(m - k + 1):
                new = support[m] - support[n]
                require(new == arc[m] - arc[n], k, m, n)
                # The pointwise binary identity used before (8), summed.
                require(2 * len(new) == len(arc[m] ^ arc[n])
                        + len(arc[m]) - len(arc[n]), k, m, n)
                pairs += 1
        require(support[k] - support[0] == {p for p in primes if k < p <= 2*k}, k)
    # Zero new primes at small k need not be an LCM collision.
    require({2, 3} == {p for p in primes if 8 * 9 % p == 0}, "small example")
    require(lcm(2, 3) != lcm(8, 9), "small example")
    print(f"PASS: {count:,} individual arc tests and {pairs:,} disjoint block pairs.")


def check_factorial():
    """Test the actual divisibility, not just a real-valued inequality."""
    count = 0
    for k in range(2, 70):
        for b in range(2, 25):
            q, s = k // b, k - (k + b - 1) // b
            bound = factorial(k - 1) // factorial(q)
            require(bound <= k**s, k, b)
            for m in range(101):
                values = [z for z in range(m + 1, m + k + 1) if z % b]
                require(len(values) >= s, k, m, b)
                multiple = lcm(*values)
                require((multiple * bound) % prod(values) == 0, k, m, b)
                require(multiple * bound >= m**s, k, m, b)
                count += 1
    print(f"PASS: {count:,} factorial-divisibility tests for Proposition 3.")


def check_determinants():
    """Test every common prime power separately, avoiding a vacuous collision test."""
    count = 0
    ps = primes_up_to(160)
    powers = []
    for p in ps:
        q = p
        while q <= 160:
            powers.append(q)
            q *= p
    for k in range(2, 11):
        for n in range(0, 41, 4):
            for m in range(n + k, 140, 9):
                first, second = range(n + 1, n + k + 1), range(m + 1, m + k + 1)
                matches = [(w, z, q) for w in first for z in second
                           for q in powers if w % q == z % q == 0]
                for x in first:
                    for y in second:
                        g = gcd(x, y)
                        a, b = x // g, y // g
                        for w, z, q in matches:
                            if z % b == 0:
                                continue
                            determinant = a * (z - y) - b * (w - x)
                            require(determinant % q == 0 and determinant != 0
                                    and abs(determinant) <= (a+b)*(k-1), k, n, m, x, y, w, z, q)
                            count += 1
    print(f"PASS: {count:,} nonzero common-prime-power determinant tests.")


def check_vaughan():
    """Verify (11) over the integers coefficient by coefficient in log p."""
    limit = 300
    primes = primes_up_to(limit)
    one = [0] + [1] * limit
    mu = one.copy()
    for p in primes:
        for j in range(p, limit + 1, p):
            mu[j] *= -1
        for j in range(p*p, limit + 1, p*p):
            mu[j] = 0

    def conv(a, b):
        out = [0] * (limit + 1)
        for d in range(1, limit + 1):
            if a[d]:
                for i in range(1, limit // d + 1):
                    out[d*i] += a[d] * b[i]
        return out

    def split(a, u):
        return a[:u+1] + [0]*(limit-u), [0]*(u+1) + a[u+1:]

    count = 0
    for p in primes:
        lam = [0] * (limit + 1)
        valuations = lam.copy()
        q = p
        while q <= limit:
            lam[q] = 1
            for j in range(q, limit + 1, q):
                valuations[j] += 1
            q *= p
        for u in (1, 2, 3, 5, 10, 17, 50, 100, 300):
            ml, mh = split(mu, u)
            ll, lh = split(lam, u)
            term1 = conv(ml, valuations)
            term2 = conv(conv(ml, ll), one)
            term4 = conv(conv(mh, lh), one)
            for i in range(1, limit+1):
                require(lam[i] == term1[i] - term2[i] + ll[i] + term4[i], p, i, u)
                count += 1
    print(f"PASS: {count:,} integer log-prime coefficients of Vaughan's identity.")


def check_versions():
    def displays(filename):
        text = (ROOT / filename).read_text(encoding="utf-8")
        blocks = re.findall(r"\$\$(.*?)\$\$", text, re.S)
        tags = re.findall(r"\\tag\{(\d+)\}", text)
        require(tags == [str(i) for i in range(1, 14)], filename, tags)
        require(2*len(blocks) == text.count("$$"), "display delimiters", filename)
        return [re.sub(r"\\text\{[^{}]*\}", "", b).strip().rstrip(".,") for b in blocks]

    en, zh = displays("paper.en.md"), displays("paper.zh-CN.md")
    require(en == zh and len(en) == 29, en, zh)
    print(f"PASS: {len(en)} paired displays (translated text labels and trailing punctuation ignored).")


if __name__ == "__main__":
    check_indicators()
    check_factorial()
    check_determinants()
    check_vaughan()
    check_versions()
    print("Finite checks only. The proof of the asymptotic statements is in the papers.")
