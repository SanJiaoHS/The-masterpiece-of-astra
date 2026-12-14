"""Independent finite checks for construct.py. Run: python3 -B verify.py

No external modules. Do not run with -O (the checks are assertions).
The expected sets are enumerated by exhaustive Cartesian products, not by
the recursive algorithm. Tests are evidence about code, not a proof.
"""
import itertools as it
import random
from collections import Counter

from construct import YES, NO, switching, rooted, ladder

if not __debug__:
    raise RuntimeError("Remove -O: this checker needs assertions.")


def nonempty_subsets(xs):
    return [s for k in range(1, len(xs) + 1) for s in it.combinations(xs, k)]


def assignments(graph):
    return it.product(*(range(len(graph[u])) for u in sorted(graph)))


def check_path(graph, path, expected):
    keys = sorted(graph)
    assert all(z.keys() == graph.keys() for z in path)
    codes = [tuple(z[u] for u in keys) for z in path]
    assert len(codes) == len(expected), (graph, len(codes), len(expected))
    assert set(codes) == expected, graph
    for a, b in zip(codes, codes[1:]):
        assert sum(x != y for x, y in zip(a, b)) == 1, (graph, a, b)
    return codes[-1]


def check_switch_graph(graph, stats):
    # Independently color every vertex by chasing the chosen pointers.
    accepts = {u: set() for u in (*graph, YES)}
    for a in assignments(graph):
        for u in accepts:
            v = u
            while v not in (YES, NO):
                v = graph[v][a[v]]
            if v == YES:
                accepts[u].add(a)
    viable = [u for u, good in accepts.items() if good]
    stats["networks"] += 1
    for s, t in it.product(viable, repeat=2):
        try:
            path = switching(graph, s, t)
            last = check_path(graph, path, accepts[s])
            assert last in accepts[t]
        except Exception as e:
            raise RuntimeError((graph, s, t)) from e
        stats["ordered_pairs"] += 1
        stats["settings"] += len(path)


def all_switches(n, repeated=False):
    rows = []
    for u in range(n):
        targets = (YES, NO, *range(u + 1, n))
        if repeated:
            rows.append([r for k in (1, 2, 3)
                         for r in it.combinations_with_replacement(targets, k)])
        else:
            rows.append(nonempty_subsets(targets))
    for choices in it.product(*rows):
        yield dict(enumerate(choices))


def cycles(n):
    # Possible simple directed cycles, up to cyclic rotation, in pointer order.
    for k in range(2, n + 1):
        for c in it.permutations(range(1, n + 1), k):
            if min(c) == c[0]:
                yield set(c), list(zip(c, c[1:] + c[:1]))


def in_scope(graph, possible_cycles):
    # SCCs containing a cycle are the connected classes of intersecting
    # simple directed cycles: two cycles sharing a vertex lie in one SCC;
    # conversely every arc internal to an SCC is on some directed cycle.
    # We ask if the intersection of ALL cycles of each class is nonempty.
    classes = []
    for verts, edges in possible_cycles:
        if not all(v in graph[u] for u, v in edges):
            continue
        covered, common = verts.copy(), verts.copy()
        others = []
        for union, intersection in classes:
            if covered & union:
                covered |= union
                common &= intersection
            else:
                others.append((union, intersection))
        if not common:
            return False
        classes = others + [(covered, common)]
    return True


def valid(graph, a):
    # Test root reachability by adding vertices whose chosen parent is known
    # to lead to 0. This does not use SCCs or the feedback-vertex reduction.
    reached = {0}
    while True:
        more = {u for u, row in graph.items() if row[a[u - 1]] in reached}
        if more <= reached:
            return len(reached) == len(graph) + 1
        reached |= more


def check_rooted(graph, possible_cycles, stats):
    stats["graphs"] += 1
    if not in_scope(graph, possible_cycles):
        stats["outside_class"] += 1
        return
    expected = {a for a in assignments(graph) if valid(graph, a)}
    if not expected:
        stats["not_reachable_in_class"] += 1
        try:
            rooted(graph)
        except ValueError as e:
            assert str(e) == "no rooted spanning tree"
            return
        raise AssertionError(graph)
    path = rooted(graph)
    check_path(graph, path, expected)
    stats["checked_graphs"] += 1
    stats["trees"] += len(path)


def all_rooted(n):
    # n non-root vertices. Each has a nonempty parent list excluding itself.
    # Arcs entering root 0 in out-arborescence orientation are immaterial.
    rows = [nonempty_subsets(tuple(v for v in range(n + 1) if v != u))
            for u in range(1, n + 1)]
    for choices in it.product(*rows):
        yield dict(enumerate(choices, 1))


def check_ladders():
    cases, states = 0, 0
    for n in range(1, 17):
        columns = [{0: j} for j in range(n)]
        for d in range(2, 10):
            expected = set(it.product(range(n), range(d)))
            graph = {0: tuple(range(n)), 1: tuple(range(d))}
            for i, a in sorted(expected):
                entry = {0: i, 1: a}
                path = ladder(columns, 1, d, entry)
                assert path[0] == entry
                assert check_path(graph, path, expected)[0] == n - 1
                cases += 1
                states += len(path)
    return {"cases": cases, "states": states}


def examples():
    counts = []
    for m in range(1, 5):
        graph = {1: tuple(range(2, 2 + m))}
        graph.update({2 + i: tuple(range(2 + m, 2 + 2 * m)) for i in range(m)})
        graph.update({2 + m + j: (1, 0) for j in range(m)})
        expected = {a for a in assignments(graph) if valid(graph, a)}
        assert len(expected) == m ** (m + 1) * 2 ** (m - 1)
        check_path(graph, rooted(graph), expected)
        counts.append(len(expected))
    return counts


def main():
    print("Ladder:", check_ladders(), flush=True)
    print("Example m=1..4, tree counts:", examples(), flush=True)
    for repeated, upper in ((True, 3), (False, 4)):
        stats = Counter()
        for n in range(upper + 1):
            for graph in all_switches(n, repeated):
                check_switch_graph(graph, stats)
        print("Labeled DAGs, repeated targets" if repeated else "Simple DAGs",
              dict(sorted(stats.items())), flush=True)

    stats = Counter()
    for n in range(5):
        possible = list(cycles(n))
        for graph in all_rooted(n):
            check_rooted(graph, possible, stats)
    print("Rooted, up to 4 non-root vertices:", dict(sorted(stats.items())), flush=True)

    rng = random.Random(7488)
    stats = Counter()
    for n in (5, 6):
        possible = list(cycles(n))
        for _ in range(500):
            graph = {}
            for u in range(1, n + 1):
                candidates = [v for v in range(n + 1) if u != v]
                graph[u] = tuple(rng.sample(candidates, rng.randint(1, 4)))
            check_rooted(graph, possible, stats)
    print("Sampled, 5 or 6 non-root vertices:", dict(sorted(stats.items())), flush=True)
    print("All checks passed.")


if __name__ == "__main__":
    main()
