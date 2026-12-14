"""Construct the Gray paths in Lemma 3. Python 3.10+, standard library only.

graph[v] = tuple of (target, length) options; index 0 is designated.
A state is a dictionary v -> (selected_index, tuple_of_positions).
Core IDs are nonnegative integers. YES and NO are terminal IDs.
This reference implementation materializes paths to make them inspectable.
"""
YES, NO = -1, -2


def reflected(xs, ys):
    """Product on disjoint coordinates; its final state combines both ends."""
    reverse_first = len(xs) % 2 == 0
    return [a | b for j, a in enumerate(xs)
            for b in (reversed(ys) if (j % 2 == 0) == reverse_first else ys)]


def rectangle(n, m, i, start):
    """Column/row order in Lemma 2. All indices start at zero."""
    assert n > i >= 0 and m >= 2 and m % 2 == 0 and start in (0, m - 1)
    forward = range(m) if start == 0 else range(m - 1, -1, -1)
    for j, row in enumerate(forward):
        for col in (range(i, -1, -1) if j % 2 == 0 else range(i + 1)):
            yield col, row
    for col in range(i + 1, n):
        for row in (reversed(forward) if (col - i) % 2 else forward):
            yield col, row


def gray(graph, source=None, target=YES):
    """Always orient the answer to finish with target accepting."""
    if not graph:
        assert source is None and target == YES
        return [{}]
    unrestricted = source is None
    if unrestricted:
        s = target if target != YES else min(graph)
        target = YES  # The original target is met at the initial endpoint.
    else:
        s = source
        if target == s:
            target = YES

    def redirect(w):
        if w == s:
            return NO
        if unrestricted and w == NO:
            return YES
        return w

    small = {u: tuple((redirect(w), d) for w, d in row)
             for u, row in graph.items() if u != s}
    row = graph[s]
    assert row[0][0] == YES and row[0][1] % 2 == 0
    live = [j for j, (w, _) in enumerate(row) if redirect(w) != NO]
    answer = []
    for stage, active in enumerate(live):
        destination = redirect(row[active][0])
        request = (redirect(row[live[stage + 1]][0])
                   if stage + 1 < len(live) else target)
        core = gray(small, None if destination == YES else destination, request)
        # Each unused non-designated position must finish at zero. This is
        # stronger than necessary, but convenient for the next transition.
        positions = [{}]
        for j in range(1, len(row)):
            d = 1 if j == active else row[j][1]
            positions = reflected(positions, [{j: k} for k in reversed(range(d))])
        vectors = [tuple(p[j] for j in range(1, len(row))) for p in positions]
        columns = [(state, vec) for j, state in enumerate(core)
                   for vec in (vectors if (len(core) - 1 - j) % 2 == 0
                               else reversed(vectors))]
        if not stage:
            order = ((j, 0) for j in range(len(columns)))
        else:
            previous = answer[-1]
            _, cuts = previous[s]
            assert cuts[active] == 0
            projection = {u: z for u, z in previous.items() if u != s}
            entry = columns.index((projection, cuts[1:]))
            order = rectangle(len(columns), row[0][1], entry, cuts[0])

        for j, lane in order:
            state, rest = columns[j]
            answer.append(state | {s: (active, (lane,) + rest)})
    return answer[::-1] if unrestricted else answer
