"""Reference construction for the switching lemma and TCS-7488 special case.

Pure Python 3.10+. This intentionally materializes the paths, for small-instance
verification rather than efficient generation. A setting maps each switch to
an INDEX in its labeled list of targets, not to a target vertex.
"""

YES, NO = -1, -2


def reflected(first, second):
    """Product on disjoint sets of coordinates."""
    return [a | b for i, a in enumerate(first)
            for b in (second if i % 2 == 0 else reversed(second))]


def ladder(path, u, d, entry):
    """Lemma 2: start at entry and end above the last base column."""
    assert d >= 2
    i = path.index({x: a for x, a in entry.items() if x != u})
    lane = entry[u]
    others = [j for j in range(d) if j != lane]
    out = [path[j] | {u: lane} for j in range(i, -1, -1)]
    lane = others[0]
    for j, col in enumerate(path):
        lanes = others if j <= i else range(d)
        order = [lane] + [a for a in lanes if a != lane]
        out.extend(col | {u: a} for a in order)
        lane = order[-1]
    return out


def route(graph, a, b):
    """Return a list of (switch, label) along a route from a to b, or None."""
    if a == b:
        return []
    if a in (YES, NO):
        return None
    for k, v in enumerate(graph[a]):
        suffix = route(graph, v, b)
        if suffix is not None:
            return [(a, k)] + suffix
    return None


def remove(graph, u, redirect):
    """Delete switch u, redirecting its incoming labels but never merging them."""
    return {v: tuple(redirect if w == u else w for w in row)
            for v, row in graph.items() if v != u}


def switching(graph, s, t=YES):
    """Lemma 3. Return a path ending at a t-accepting setting.

    Switches use nonnegative integer IDs, in increasing topological order.
    Each row is a nonempty tuple of (possibly repeated) target IDs; YES/NO
    are terminals. Both s and t must be viable. Internal recursive calls
    preserve these preconditions, including after bypassing forced switches.
    """
    if s == YES:
        required = dict(route(graph, t, YES))
        out = [{}]
        for u, row in graph.items():
            labels = list(range(len(row)))
            if u in required:
                labels.remove(required[u])
                labels.append(required[u])
            # Traverse copies of the previous path to finish in the last label.
            out = reflected([{u: j} for j in labels], out)
        # Earlier coordinates can reverse when a later one is added.
        for u, k in required.items():
            change_labels(out, u, k, out[-1][u])
        return out
    if s == t:
        t = YES

    for u, row in graph.items():
        if len(row) == 1:
            v = row[0]
            out = switching(remove(graph, u, v), v if s == u else s,
                            v if t == u else t)
            return [a | {u: 0} for a in out]
        seen = {}
        for j, v in enumerate(row):
            if v in seen:
                i = seen[v]
                smaller = graph | {u: row[:j] + row[j + 1:]}
                out = []
                order = (i, j)
                for a in switching(smaller, s, t):
                    if a[u] == i:
                        out.extend(a | {u: k} for k in order)
                        order = order[::-1]
                    else:
                        out.append(a | {u: a[u] + int(a[u] >= j)})
                        order = (i, j)
                return out
            seen[v] = j

    u = min(graph)
    if u != s:
        target = t
        labels = list(range(len(graph[u])))
        if t == u:
            j = route(graph, u, YES)[0][1]
            target = graph[u][j]
            labels.remove(j)
            labels.append(j)
        base = switching(remove(graph, u, NO), s, target)
        # Last column is traversed in reverse if len(base) is even.
        if len(base) % 2 == 0:
            labels.reverse()
        return reflected(base, [{u: j} for j in labels])

    sub = remove(graph, s, NO)
    viable = sorted((w for w in graph[s] if route(graph, w, YES) is not None),
                    key=lambda w: (w == YES, w))
    first = viable[0]
    if len(viable) == 1:
        return [a | {s: graph[s].index(first)}
                for a in switching(sub, first, t)]

    stages = switching(sub, first, viable[1])
    prefix = route(sub, t, first)
    if prefix is not None:
        for v, k in prefix:
            change_labels(stages, v, k, stages[0][v])
    out = [a | {s: graph[s].index(first)} for a in stages]
    reduced = remove(sub, first, NO)
    for i, v in enumerate(viable[1:], 1):
        target = (viable[i + 1] if i + 1 < len(viable)
                  else (t if prefix is None else YES))
        base = switching(reduced, v, target)
        block = ladder(base, first, len(graph[first]), stages[-1])
        out.extend(a | {s: graph[s].index(v)} for a in block)
        stages = block
    # In the prefix case, it is the initial endpoint that meets the target.
    return out if prefix is None else out[::-1]


def change_labels(path, u, a, b):
    """Swap labels a and b on the entire path. Only used for free coordinates."""
    for z in path:
        if z[u] in (a, b):
            z[u] = a + b - z[u]


def components(parents):
    """SCCs off the root, found here by transitive closure."""
    reach = {v: {v} | set(row) for v, row in parents.items()}
    for k in parents:
        for v in parents:
            if k in reach[v]:
                reach[v] |= reach[k]
    remaining = set(parents)
    while remaining:
        x = min(remaining)
        comp = {v for v in remaining if v in reach[x] and x in reach[v]}
        remaining -= comp
        yield comp


def split_order(parents, comp):
    """Find a feedback vertex and a topological order after splitting it."""
    for x in sorted(comp):
        order = [x]
        rest = comp - {x}
        while rest:
            incoming = {w for v in rest for w in parents[v]}
            if not (rest - incoming):
                break
            u = min(rest - incoming)
            order.append(u)
            rest.remove(u)
        if not rest:
            return order
    raise ValueError("a component has no common feedback vertex")


def rooted(parents):
    """Theorem 1. Vertices 1..n choose a parent, root 0 chooses nothing.

    parents is the dict {1: (possible parents of 1, ...), ...}. Rejects
    instances without a rooted spanning tree or outside the theorem's class.
    """
    out = [{}]
    for comp in components(parents):
        order = split_order(parents, comp)
        pos = {v: j for j, v in enumerate(order)}
        graph = {pos[v]: tuple(NO if w == order[0] else pos.get(w, YES)
                               for w in parents[v]) for v in order}
        if route(graph, 0, YES) is None:
            raise ValueError("no rooted spanning tree")
        local = [{order[j]: label for j, label in z.items()}
                 for z in switching(graph, 0)]
        out = reflected(out, local)
    return out
