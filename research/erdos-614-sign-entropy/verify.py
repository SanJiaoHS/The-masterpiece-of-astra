"""Finite local audit for the m=10 sign-entropy bound (Python 3.9+, stdlib only).

This checks unions of 2 and 3 paths, not the asymptotic inequality. Any such
ordered family can be relabelled in first-appearance order with endpoints
0 and 1. A supergraph can add completions, never remove them. If a short
path has no completion in the union we allow either sign, with no forbidden
edge. Otherwise the common-edge options only shrink in a supergraph.
"""
from collections import Counter
from itertools import product
from fractions import Fraction

BASE = (0, 2, 3, 4, 5, 1)


def extend(last, used, frontier):
    """All simple 0-1 paths with four internal vertices, modulo new names."""
    if len(last) == 5:
        yield last + (1,)
        return
    for v in range(2, frontier + 1):
        if v not in used:
            yield from extend(last + (v,), used | {v}, max(frontier, v + 1))


def adjacency(family):
    g = [set() for _ in range(1 + max(map(max, family)))]
    for path in family:
        for a, b in zip(path, path[1:]):
            g[a].add(b)
            g[b].add(a)
    return g


def excluded_cycle(g):
    """Search only for lengths 3,4,5,10. Each cycle starts at its least vertex."""
    def visit(path):
        if len(path) in (3, 4, 5, 10) and path[0] in g[path[-1]]:
            return True
        return len(path) < 10 and any(
            visit(path + (v,)) for v in g[path[-1]]
            if v > path[0] and v not in path
        )
    return any(visit((v,)) for v in range(len(g)))


def canonical(path):
    return min(path, path[::-1])


def completions(g, window):
    def walk(path):
        if len(path) == 5:
            if window[-1] in g[path[-1]]:
                yield path + (window[-1],)
            return
        for v in g[path[-1]]:
            if v not in window and v not in path:
                yield from walk(path + (v,))
    yield from walk((window[0],))


def options(g, w):
    comp = list(completions(g, w))
    if not comp:
        return {("L", None), ("R", None)}
    first = {p[1] for p in comp}
    last = {p[-2] for p in comp}
    # Common-edge property follows from no C10 and girth at least six.
    assert len(first) == 1 or len(last) == 1
    return ({("L", next(iter(first)))} if len(first) == 1 else set()) | (
        {("R", next(iter(last)))} if len(last) == 1 else set()
    )


def domains(g, family):
    """Allowed predictions for each unoriented window, imposing regularity."""
    allowed = {}
    for path in family:
        for length in (1, 3):
            for i in range(6 - length):
                segment = path[i:i + length + 1]
                key = canonical(segment)
                if key not in allowed:
                    allowed[key] = options(g, key)
                left = path[i - 1] if i else -1
                right = path[i + length + 1] if i + length < 5 else -1
                if segment != key:
                    left, right = right, left
                allowed[key].discard(("L", left))
                allowed[key].discard(("R", right))
    return allowed


def check_transition(path, domains_):
    choices = []
    for i in range(3):
        w = path[i:i + 4]
        key = canonical(w)
        choices.append({
            side if w == key else ("L" if side == "R" else "R")
            for side, _ in domains_[key]
        })
    for signs in product(*choices):
        assert "LR" in "".join(signs), (path, signs)


def enumerate_unions():
    counts = Counter()
    for path2 in extend((0,), {0, 1}, 6):
        if path2 == BASE:
            continue
        family = (BASE, path2)
        g = adjacency(family)
        counts["pair_patterns"] += 1
        if excluded_cycle(g):
            continue
        counts["pair_graph_admissible"] += 1
        d = domains(g, family)
        if not all(d.values()):
            continue
        counts["pair_regular_possible"] += 1
        for path in family:
            check_transition(path, d)

        # A triple with a nonregular pair in its own union is impossible:
        # any common prediction in the triple also works in the pair, or the
        # pair had no completion and imposed no restriction.
        for path3 in extend((0,), {0, 1}, len(g)):
            if path3 in family:
                continue
            triple = family + (path3,)
            counts["triple_extensions_after_pair_filter"] += 1
            gt = adjacency(triple)
            if excluded_cycle(gt):
                continue
            counts["triple_graph_admissible_after_pair_filter"] += 1
            dt = domains(gt, triple)
            if all(dt.values()):
                counts["triple_regular_possible"] += 1
                raise AssertionError(triple)
    assert counts["pair_regular_possible"] > 0
    assert counts["triple_graph_admissible_after_pair_filter"] > 0
    counts["triple_regular_possible"] = 0
    return counts


def verify_numerics():
    # 2^(-1/8) lies strictly between these rational endpoints.
    lo, hi = Fraction(917004043, 10**9), Fraction(917004044, 10**9)
    assert 2 * lo**8 < 1 < 2 * hi**8
    assert (2 * Fraction(56950115, 10**8))**5 < 1 + lo
    assert 1 + hi < (2 * Fraction(56950116, 10**8))**5 < 2
    # Check the eight-transition parity union bound pointwise.
    for s in product((0, 1), repeat=9):
        assert int((1 - s[0]) == s[8]) <= sum(a == b for a, b in zip(s, s[1:]))
    print("0.56950115 < leading coefficient < 0.56950116 < 2^(1/5)/2")
    print("all 512 nine-sign words: parity check passed")


if __name__ == "__main__":
    verify_numerics()
    for key, value in sorted(enumerate_unions().items()):
        print(f"{key}: {value}")
    print("finite local audit passed; see the paper for the asymptotic proof")

