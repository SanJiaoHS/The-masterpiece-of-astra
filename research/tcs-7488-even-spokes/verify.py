"""Run with python3 -B verify.py. All expected sets use direct enumeration.

In addition to checking the abstract two-terminal system, this expands
each spoke to its physical vertices and compares path output against
independent enumeration of all actual parent-pointer functions.
"""
import itertools as it
import random
from collections import Counter

from construct import YES, NO, gray, rectangle

if not __debug__:
    raise RuntimeError("Run without -O: this checker needs assertions.")


def subsets(xs):
    return [c for k in range(len(xs) + 1) for c in it.combinations(xs, k)]


def check_rectangles():
    cases = 0
    for n in range(1, 31):
        for m in range(2, 25, 2):
            expected = set(it.product(range(n), range(m)))
            for start, i in it.product((0, m - 1), range(n)):
                path = list(rectangle(n, m, i, start))
                assert len(path) == len(expected) and set(path) == expected
                assert path[0] == (i, start)
                assert path[-1][0] == n - 1 and path[-1][1] in (0, m - 1)
                for (x, y), (u, v) in zip(path, path[1:]):
                    assert abs(x - u) + abs(y - v) == 1
                cases += 1
    print("Rectangles:", cases, "starts", flush=True)


def local_states(options):
    ranges = [range(length) for _, length in options]
    return [(j, cuts) for cuts in it.product(*ranges)
            for j in range(len(options)) if cuts[j] == 0]


def terminal_sets(graph):
    # Enumerate all local choices and trace the resulting pointers from
    # every core vertex; no recursive terminal recoloring is used here.
    all_valid = set()
    accepted = {v: set() for v in graph}
    for a in it.product(*(local_states(graph[v]) for v in range(len(graph)))):
        yes = set()
        for v in graph:
            u, seen = v, set()
            while u >= 0 and u not in seen:
                seen.add(u)
                u = graph[u][a[u][0]][0]
            if u >= 0:
                break
            if u == YES:
                yes.add(v)
        else:
            all_valid.add(a)
            for v in yes:
                accepted[v].add(a)
    return {None: all_valid, **accepted}, {YES: all_valid, **accepted}


def legal_step(a, b):
    diff = [(x, y) for x, y in zip(a, b) if x != y]
    if len(diff) != 1:
        return False
    (j, p), (k, q) = diff[0]
    if j != k:
        return p == q
    return sum(abs(x - y) for x, y in zip(p, q)) == 1


def check_system(graph, stats):
    allowed, target_sets = terminal_sets(graph)
    stats["systems"] += 1
    for s, expected in allowed.items():
        for t, good in target_sets.items():
            try:
                path = gray(graph, s, t)
                assert all(z.keys() == graph.keys() for z in path)
                states = [tuple(z[u] for u in range(len(graph))) for z in path]
                assert len(states) == len(expected) and set(states) == expected
                assert states[-1] in good
                assert all(legal_step(a, b) for a, b in zip(states, states[1:]))
            except Exception as e:
                raise RuntimeError((graph, s, t)) from e
            stats["requests"] += 1
            stats["states"] += len(path)


def expand(graph):
    # Use direct physical neighbors for every spoke, defining the graph
    # before reading ANY output of the algorithm.
    next_id = len(graph)
    parents = {u: [] for u in graph}
    chains = {}
    for u, row in graph.items():
        for j, (w, d) in enumerate(row):
            assert w != NO and (d == 1 or w == YES)
            chain = (u, *range(next_id, next_id + d - 1), w)
            next_id += d - 1
            chains[u, j] = chain
            parents[u].append(chain[1])
            for i in range(1, d):
                parents[chain[i]] = [chain[i - 1], chain[i + 1]]
    return parents, chains


def physical_tree(a):
    reached = {YES}
    # A vertex reaches the root iff it eventually enters this fixed point.
    while True:
        more = {u for u, parent in enumerate(a) if parent in reached}
        if more <= reached:
            return len(reached) == len(a) + 1
        reached |= more


def decode(chains, n, state):
    a = [None] * n
    for u, (j, cuts) in state.items():
        a[u] = chains[u, j][1]
        for e, k in enumerate(cuts):
            chain = chains[u, e]
            for i in range(1, len(chain) - 1):
                a[chain[i]] = chain[i - 1] if i <= k else chain[i + 1]
    return tuple(a)


def check_graph(graph, stats):
    parents, chains = expand(graph)
    n = len(parents)
    expected = {a for a in it.product(*(parents[u] for u in range(n)))
                if physical_tree(a)}
    path = [decode(chains, n, state) for state in gray(graph)]
    assert len(path) == len(expected) and set(path) == expected, graph
    assert all(sum(x != y for x, y in zip(a, b)) == 1
               for a, b in zip(path, path[1:])), graph
    stats["graphs"] += 1
    stats["trees"] += len(path)


def families(n, terminals):
    rows = []
    for u in range(n):
        targets = [v for v in range(n) if u != v] + list(terminals)
        rows.append([((YES, 2),) + tuple((w, 1) for w in opts)
                     for opts in subsets(targets)])
    for rows_ in it.product(*rows):
        yield dict(enumerate(rows_))


def main():
    check_rectangles()
    stats = Counter()
    for n in range(4):
        for graph in families(n, (YES, NO)):
            check_system(graph, stats)
    print("Two-terminal exhaustive:", dict(sorted(stats.items())), flush=True)

    stats = Counter()
    rng = random.Random(7488)
    for _ in range(100):
        n = rng.randint(1, 3)
        graph = {}
        for u in range(n):
            choices = [w for w in range(n) if u != w] + [YES, NO]
            others = tuple((rng.choice(choices), rng.randint(1, 3))
                           for _ in range(rng.randint(0, 2)))
            graph[u] = ((YES, rng.choice((2, 4, 6))),) + others
        check_system(graph, stats)
    print("Two-terminal mixed sample:", dict(sorted(stats.items())), flush=True)

    stats = Counter()
    for n in range(5):
        for graph in families(n, (YES,) if n < 4 else ()):
            check_graph(graph, stats)
    print("Physical graphs, length-2 spokes:", dict(sorted(stats.items())), flush=True)

    stats = Counter()
    for u, v in it.product((2, 4, 6), repeat=2):
        for extra in ((), ((YES, 1),), ((YES, 3),), ((YES, 2),)):
            graph = {0: ((YES, u), (1, 1)) + extra, 1: ((YES, v), (0, 1))}
            check_graph(graph, stats)
    print("Physical graphs, mixed spokes:", dict(sorted(stats.items())), flush=True)
    print("All checks passed.")


if __name__ == "__main__":
    main()
