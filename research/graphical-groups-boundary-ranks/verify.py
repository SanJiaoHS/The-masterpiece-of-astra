"""Reproduce the finite checks for the boundary-rank note.

No network, third-party packages, downloaded verifier, or floating point.
Run: python -B verify.py
"""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
from math import comb
from random import Random

from prefix_dp import (A_polynomial, Palette, class_polynomial, evaluate,
                       histogram, type_count)


def all_graphs(n):
    possible = tuple(combinations(range(n), 2))
    for mask in range(1 << len(possible)):
        yield [e for i, e in enumerate(possible) if mask >> i & 1]


def direct(n, edges, q, k, mode="mod"):
    """Enumerate commutator images, not valuations, words or trees."""
    N = q**k
    if mode == "mod":
        # Called here only for prime q.
        def det(a, b, c, d):
            return (a*d-b*c) % N
    elif mode in {"dual", "F4"}:
        assert N == 4
        # Two binary digits encode x + y*t; t^2=0 or t^2=t+1.
        def mul(a, b):
            lo = (a & b & 1)
            cross = ((a & 1)*(b >> 1)) ^ ((b & 1)*(a >> 1))
            high = (a >> 1)*(b >> 1)
            return lo ^ (cross << 1) ^ (3*high if mode == "F4" else 0)

        def det(a, b, c, d):
            return mul(a, d) ^ mul(b, c)
    else:
        raise ValueError(mode)
    vectors = list(product(range(N), repeat=n))
    hist = Counter()
    for x in vectors:
        image = {tuple(det(x[u], x[v], y[u], y[v]) for u, v in edges)
                 for y in vectors}
        size, r = len(image), 0
        while q**r < size:
            r += 1
        assert q**r == size
        hist[r] += N**len(edges)//size
    return dict(sorted(hist.items())), len(vectors)**2


def kruskal_A(n, edges, k):
    """Independent symbolic baseline: maximum spanning tree per profile."""
    counts = Counter()
    for lam in product(range(k+1), repeat=n):
        parent = list(range(n+1))

        def root(u):
            while parent[u] != u:
                u = parent[u]
            return u
        augmented = [(lam[u]+lam[v], u, v) for u, v in edges]
        augmented += [(x, i, n) for i, x in enumerate(lam)]
        weight = 0
        for t, i, j in sorted(augmented, reverse=True):
            s, r = root(i), root(j)
            if s != r:
                parent[r] = s
                weight += t
        r = weight - sum(lam)
        assert 0 <= r <= min(n, len(edges))*k
        support = sum(v > 0 for v in lam)
        for j in range(support+1):
            counts[sum(lam)-j, n*k-r] += (-1)**j * comb(support, j)
    return {p: c for p, c in counts.items() if c}


def specialize_Q_to_q(A):
    out = defaultdict(int)
    for (i, j), c in A.items():
        out[i+j, 0] += c
    return {p: c for p, c in out.items() if c}


def zplusone(C):
    out = defaultdict(int)
    for (i, j), c in C.items():
        for s in range(i+1):
            out[s, j] += c * comb(i, s)
    return out


def matrix_basis(rows, prime):
    """Select independent rows over F_prime; no numerical tolerances."""
    pivots = {}
    for row in rows:
        cur = list(row)
        for i, u in enumerate(cur):
            u %= prime
            if not u:
                continue
            if i not in pivots:
                inv = pow(u, -1, prime)
                pivots[i] = tuple(x*inv % prime for x in cur)
                yield tuple(row)
                break
            piv = pivots[i]
            for j in range(i, len(cur)):
                cur[j] = (cur[j]-u*piv[j]) % prime


def gram_test(k, b, q, Q):
    """Use untrimmed literal words; no type test, cap or orbit formula.

    Columns are concrete boundary tuples grouped only by equal probe
    responses. Rows are actual simple graphs made of fresh probe copies.
    Each Gram entry counts the parameter A on the glued graph, modulo P.
    A full-rank minor modulo P certifies a rational lower bound.
    """
    P = 1_000_000_007
    colors = [(d, (0,)*d + stream)
              for d in range(k+1)
              for stream in product(range(Q), repeat=k)]
    weights = [1 if d == 0 else (q-1)*q**(d-1) for d, _ in colors]
    adj = [{j for j, (e, v) in enumerate(colors) if w[:d+e] == v[:d+e]}
           for d, w in colors]
    deg = [sum(weights[j] for j in row) for row in adj]
    t = (k+1)*(k+2)//2
    stars = [tuple(sum(weights[j]*pow(deg[j], h, P) for j in row) % P
                   for h in range(t)) for row in adj]
    pairs = [[sum(weights[v] for v in r & s) % P for r in adj] for s in adj]
    atom_weight = Counter()
    for boundary in product(range(len(colors)), repeat=b):
        feature = tuple(v for i in boundary for v in stars[i])
        feature += tuple(pairs[i][j] for i, j in combinations(boundary, 2))
        weight = 1
        for i in boundary:
            weight *= weights[i]
        atom_weight[feature] += weight
    cols = list(atom_weight)
    gens = list(zip(*cols))
    todo = deque([(1,)*len(cols)])
    chosen = []

    def candidates():
        while todo:
            yield todo.popleft()
    for row in matrix_basis(candidates(), P):
        chosen.append(row)
        if len(chosen) == len(cols):
            break
        for g in gens:
            todo.append(tuple(a*c % P for a, c in zip(row, g)))
    diag = [atom_weight[x] for x in cols]
    Gram = [tuple(sum(x*y*d for x, y, d in zip(row, r, diag)) % P
                  for r in chosen) for row in chosen]
    rank = sum(1 for _ in matrix_basis(Gram, P))
    expected = type_count(b, k, ordinary=(q == Q), alphabet=Q)
    assert rank == expected == len(cols), (k, b, q, Q, rank, expected, len(cols))
    return rank


def checks():
    path = [(0, 1), (1, 2), (2, 3)]
    C = class_polynomial(4, path, 2)
    result, count = direct(4, path, 2, 2)
    assert result == histogram(C, 2) == dict(enumerate((64, 64, 208, 192, 352, 128, 64)))
    assert sum(result.values()) == 1072 and evaluate(C, 2, 2) == 4**7
    print("P4 Z/4: exponent -> classes:", result, "; total 1072; mass 16384")
    print("P4 Z/4: direct center-argument pairs:", count)

    graphs = [(n, G) for n in range(5) for G in all_graphs(n)]
    pairs = direct_cases = 0
    for n, G in graphs:
        tests = [(2, 2, "mod"), (2, 1, "mod"), (3, 1, "mod")]
        if n <= 3 or G == path:
            tests.extend([(2, 2, "dual"), (4, 1, "F4")])
        if n <= 2:
            tests.append((3, 2, "mod"))
        by_level = {k: class_polynomial(n, G, k) for k in (1, 2)}
        for q, k, mode in tests:
            brute, nchecks = direct(n, G, q, k, mode)
            assert histogram(by_level[k], q) == brute, (n, G, q, k, mode)
            pairs += nchecks
            direct_cases += 1
    print("direct images: %d graph/ring cases, %d center-argument pairs" %
          (direct_cases, pairs))

    rng = Random(20261214)
    extra = []
    for n in (5, 6, 7):
        for _ in range(4):
            G = [(i, i+1) for i in range(n-1)]
            G += [(i, i+2) for i in range(n-2) if rng.randrange(2)]
            extra.append((n, G))
    extra += [(7, [(i, 6) for i in range(6)]),
              (7, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (5, 6)])]
    profiles = polynomial_cases = 0
    for n, G in graphs + extra:
        for k in range(4):
            oracle = kruskal_A(n, G, k)
            profiles += (k+1)**n
            polynomial_cases += 1
            A = A_polynomial(n, G, k)
            assert A == oracle, (n, G, k, A, oracle)
            assert A_polynomial(n, G, k, ordinary=True) == specialize_Q_to_q(oracle)
            C = class_polynomial(n, G, k)
            assert all(c >= 0 for c in zplusone(C).values())
            if n <= 4:
                order = list(range(n))
                rng.shuffle(order)
                assert A_polynomial(n, G, k, order=order) == oracle
            for q in (2, 3):
                assert evaluate(C, q, q) == q**((len(G)+n)*k)
                assert evaluate(C, q, 1) == evaluate(
                    class_polynomial(n, G, k, ordinary=True), q, 1)
    print("symbolic Kruskal cross-check: %d cases, %d profiles" %
          (polynomial_cases, profiles))

    for b in range(5):
        for k in range(3):
            for ordinary in (False, True):
                table = Palette(k, ordinary).types(b)
                assert len(table) == len(set(table)) == type_count(b, k, ordinary)
    for b in range(1, 8):
        for ordinary in (False, True):
            degree = 2*b-int(ordinary)
            seq = [type_count(b, k, ordinary) for k in range(degree+3)]
            for _ in range(degree):
                assert seq[0] >= 0
                seq = [b1-a for a, b1 in zip(seq, seq[1:])]
            assert seq[0] > 0 and len(set(seq)) == 1
    print("type generation: b=0..4, k=0..2; finite differences: b=1..7")
    print("Gram minors modulo 1000000007: (k,b,q,Q) -> rank")
    for test in [(1, 3, 2, 2), (1, 4, 2, 2), (1, 3, 3, 2),
                 (1, 3, 2, 3), (2, 2, 2, 2), (2, 2, 4, 2),
                 (2, 2, 2, 4), (2, 2, 2, 5), (3, 1, 2, 4)]:
        print(" ", test, "->", gram_test(*test))

    n, k = 30, 3
    stats = {}
    example = class_polynomial(n, [(i, i+1) for i in range(n-1)], k, stats=stats)
    assert evaluate(example, 2, 2) == 2**((2*n-1)*k)
    # A separate 64-color transfer over literal Z/8 pairs checks the
    # ordinary number at this nontrivial scale, without any types.
    vectors = list(product(range(8), repeat=2))
    counts = [1]*len(vectors)
    for _ in range(n-1):
        counts = [sum(c for c, (v, w) in zip(counts, vectors)
                      if (x*w-y*v) % 8 == 0) for x, y in vectors]
    assert sum(counts) == 8*evaluate(example, 2, 1)
    smaller = class_polynomial(n, [(i, i+1) for i in range(n-1)], k, ordinary=True)
    assert evaluate(smaller, 2, 1) == evaluate(example, 2, 1)
    print("P30 k=3: %d q,U terms; %s; q=2 class number %d" %
          (len(example), stats, evaluate(example, 2, 1)))
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions: do not use -O")
    checks()
