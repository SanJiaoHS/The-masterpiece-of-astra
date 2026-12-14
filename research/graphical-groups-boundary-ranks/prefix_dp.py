"""Exact tables for graphical conjugacy-class polynomials.

Pure Python 3.10+. Sparse polynomials map (degree_x, degree_y) to integers.
A_polynomial uses variables (q,Q); class_polynomial uses (q,U).
ordinary=True specializes to U=1 with the smaller direction-tree table.
"""
from collections import defaultdict
from math import comb, factorial

ONE = {(0, 0): 1}


def plus_into(out, poly):
    for key, value in poly.items():
        new = out.get(key, 0) + value
        if new:
            out[key] = new
        else:
            out.pop(key, None)


def multiply(left, right):
    if not left or not right:
        return {}
    if left == ONE:
        return right
    if right == ONE:
        return left
    z = defaultdict(int)
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            z[a+c, b+d] += x*y
    return {key: value for key, value in z.items() if value}


def evaluate(poly, q, y):
    return sum(c * q**i * y**j for (i, j), c in poly.items())


def histogram(poly, q):
    out = defaultdict(int)
    for (i, j), c in poly.items():
        out[j] += c * q**i
    return dict(sorted((j, c) for j, c in out.items() if c))


def lcp(p, r):
    for i, (x, y) in enumerate(zip(p, r)):
        if x != y:
            return i
    return min(len(p), len(r))


def compatible(x, y):
    a, p = x
    b, r = y
    return len(p) + len(r) <= (min(a, b) if a != b else a + lcp(p, r))


def canonical(colors):
    """Rename children of every trie node by the first retained label."""
    renaming = defaultdict(dict)
    result = []
    for a, p in colors:
        new = []
        for i, v in enumerate(p):
            children = renaming[a, p[:i]]
            new.append(children.setdefault(v, len(children)))
        result.append((a, tuple(new)))
    return tuple(result)


class Palette:
    """Abstract words. Letter 0 here denotes the first allowed child,
    including at a root whose concrete alphabet excludes the zero digit.
    """
    def __init__(self, k, ordinary=False):
        if not isinstance(k, int) or k < 0:
            raise ValueError("level k must be a nonnegative integer")
        self.k = k
        self.ordinary = ordinary
        self.cache = {0: ((),)}

    def weight(self, a, d):
        f = {(d, 0): 1, (d-1, 0): -1} if d else ONE
        if self.ordinary or a == self.k:
            return f
        factor = {(0, self.k-a): 1}
        if d == 0:
            factor[0, self.k-a-1] = -1
        return multiply(f, factor)

    def extensions(self, typ):
        """Yield (new color, weight including extension multiplicity)."""
        layers = (self.k,) if self.ordinary else range(self.k+1)
        for a in layers:
            tree = defaultdict(set)
            tree[()]
            for b, p in typ:
                if b != a:
                    continue
                for s, u in enumerate(p):
                    tree[p[:s]].add(u)
                tree[p]
            for prefix, used in tree.items():
                s = len(prefix)
                yield (a, prefix), self.weight(a, s)
                delta = 0
                if s == 0:
                    if self.ordinary:
                        delta = 1
                    elif a < self.k:
                        delta = -1
                for d in range(s+1, a+1):
                    r = d-s
                    powers = (lambda e: (e, 0)) if self.ordinary else (lambda e: (0, e))
                    choices = {powers(r): 1}
                    if delta != len(used):
                        choices[powers(r-1)] = delta-len(used)
                    path = prefix + (len(used),) + (0,)*(r-1)
                    yield (a, path), multiply(self.weight(a, d), choices)

    def types(self, b):
        if b not in self.cache:
            self.cache[b] = tuple(t+(c,) for t in self.types(b-1)
                                  for c, _ in self.extensions(t))
        return self.cache[b]


def normalize_graph(n, edges):
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    out = set()
    for u, v in edges:
        if not (isinstance(u, int) and isinstance(v, int) and 0 <= u < n and 0 <= v < n):
            raise ValueError("vertices must be integers in range(n)")
        if u == v or (min(u, v), max(u, v)) in out:
            raise ValueError("expected a loopless simple graph without repeated edges")
        out.add((min(u, v), max(u, v)))
    return tuple(sorted(out))


def min_degree_order(n, edges):
    """Elimination heuristic; not guaranteed minimum width."""
    adj = {i: set() for i in range(n)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    order = []
    while adj:
        v = min(adj, key=lambda x: (len(adj[x]), x))
        neighbors = adj.pop(v)
        for u in neighbors:
            adj[u].discard(v)
            adj[u].update(neighbors-{u})
        order.append(v)
    return order


def A_polynomial(n, edges, k, ordinary=False, order=None, stats=None):
    """Table DP in variable-elimination form.

    At each elimination, pull all incident factors to their common bag
    by restriction, multiply (pointwise joins), then forget one vertex.
    No min-width claim: complexity depends on the chosen induced width.
    """
    edges = normalize_graph(n, edges)
    order = min_degree_order(n, edges) if order is None else tuple(order)
    if sorted(order) != list(range(n)):
        raise ValueError("order must be a permutation of range(n)")
    palette = Palette(k, ordinary)
    # None denotes an edge predicate, evaluated directly on its endpoints.
    factors = [(edge, None) for edge in edges]
    result = ONE
    width = 0
    for v in order:
        incident = [(s, table) for s, table in factors if v in s]
        factors = [(s, table) for s, table in factors if v not in s]
        scope = tuple(sorted({u for s, _ in incident for u in s if u != v}))
        bag = scope + (v,)
        width = max(width, len(scope))
        indices = [(tuple(bag.index(u) for u in s), table) for s, table in incident]
        output = {}
        for typ in palette.types(len(scope)):
            total = {}
            for color, mult in palette.extensions(typ):
                assignment = typ + (color,)
                term = mult
                for idx, table in indices:
                    if table is None:
                        if not compatible(assignment[idx[0]], assignment[idx[1]]):
                            term = {}
                            break
                    else:
                        key = canonical(assignment[j] for j in idx)
                        term = multiply(term, table[key])
                        if not term:
                            break
                plus_into(total, term)
            output[typ] = total
        if scope:
            factors.append((scope, output))
        else:
            result = multiply(result, output[()])
    if stats is not None:
        stats.update(induced_width=width,
                     max_stored_scope_types=max(len(v) for v in palette.cache.values()))
    assert not factors
    return dict(result)


def class_polynomial(n, edges, k, ordinary=False, order=None, stats=None):
    """Return C(q,U), or C(q,1) (with second degree zero)."""
    edges = normalize_graph(n, edges)
    m = len(edges)
    A = A_polynomial(n, edges, k, ordinary, order, stats)
    C = {}
    for (i, j), coeff in A.items():
        dx = (m-n)*k+i+j
        dy = 0 if ordinary else n*k-j
        if dx < 0 or dy < 0:
            raise ArithmeticError("non-polynomial term")
        plus_into(C, {(dx, dy): coeff})
    return C


def _egf_mul(a, b):
    return tuple(sum(comb(n, i)*a[i]*b[n-i] for i in range(n+1))
                 for n in range(len(a)))


def _node_egf(child, cap):
    b = len(child)-1
    root = (1,)*(b+1)
    nonempty = (0,) + child[1:]
    total = [1] + [0]*b
    power = tuple(total)
    for j in range(1, min(cap, b)+1):
        power = _egf_mul(power, nonempty)
        fact = factorial(j)
        for i, v in enumerate(power):
            assert not v % fact
            total[i] += v//fact
    return _egf_mul(root, total)


def type_count(b, k, ordinary=False, alphabet=None):
    """Generic count or cap-sensitive count; ordinary uses alphabet=q.

    For refined integer Q=q the actual rank is the ordinary answer, not
    this count of clipped-word types.
    """
    if b < 0 or k < 0 or (alphabet is not None and alphabet < 2):
        raise ValueError("expected b,k nonnegative and alphabet absent or at least 2")
    cap = b+1 if alphabet is None else alphabet
    T = (1,)*(b+1)
    layers = T
    if k == 0:
        return 1
    for t in range(1, k+1):
        if ordinary and t == k:
            return _node_egf(T, cap+1)[b]
        if not ordinary and t < k:
            layers = _egf_mul(layers, _node_egf(T, cap-1))
        T = _node_egf(T, cap)
    return _egf_mul(layers, T)[b]


if __name__ == "__main__":
    path = [(0, 1), (1, 2), (2, 3)]
    print("P4 over Z/4, exponent -> number of classes:")
    print(histogram(class_polynomial(4, path, 2), 2))
