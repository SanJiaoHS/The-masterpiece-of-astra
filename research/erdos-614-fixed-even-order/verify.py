"""Finite consistency checks for the fixed-even-order proof. Python 3.9+.

Does not search all graphs and does not prove the general theorem. After
the paper's common-vertex lemma, every two-path union has a single interval
of difference; the audit covers all its lengths and offsets for 3 <= s <= 64.
"""
from itertools import product


def boundary_checks(s):
    count = 0
    for r in range(3, s + 1):
        length = 2 * s - 2 * r + 1
        L, D = 2 * s + 3, 6 * s + 6
        assert length >= 1 and 2 * r + length - 1 == 2 * s
        assert D > 2 * (length + 1)
        assert L > length + 1 and L > r + length
        if r % 2 == 0:
            arc = r // 2 - 1
            assert arc >= 1 and arc * 2 < r
        count += 1
    return count


def completion_sides(first, second, off, j, q):
    """Test each q-window lying in the differing interval, using the
    complementary arc of the actual cycle to constrain its two signs."""
    s = len(first) - 1
    assert first[off] == second[off] and first[off+j] == second[off+j]
    out = {}
    for i in range(off, off + j - q + 1):
        completion = (first[off:i+1][::-1] + second[off+1:off+j+1]
                      + first[i+q:off+j][::-1])
        assert len(completion) == s + 1 == len(set(completion))
        assert completion[0] == first[i] and completion[-1] == first[i+q]
        assert set(completion[1:-1]).isdisjoint(first[i:i+q+1])
        choices = set()
        if i == 0 or first[i-1] != completion[1]:
            choices.add("L")
        if i+q == s or first[i+q+1] != completion[-2]:
            choices.add("R")
        out[i] = choices
    return out


def interval_checks(s):
    nshort = nlong = 0
    first = list(range(s + 1))
    for j in range((s + 2) // 2, s):
        q = 2 * j - s
        assert 1 <= q < j
        for offset in range(s - j + 1):
            second = first.copy()
            second[offset+1:offset+j] = range(s+1, s+j)
            sides = completion_sides(first, second, offset, j, q)
            assert sides == completion_sides(second, first, offset, j, q)
            if j < s - 1:
                assert not sides[offset+1]
                nshort += 1
            else:
                assert sides == {offset: {"L"}, offset+1: {"R"}}
                nlong += 1
    return nshort, nlong


def parity(s):
    h = 2 * s - 2
    assert s - (-(s - 2)) == h and h % 2 == 0
    for signs in product((False, True), repeat=h + 1):
        if (not signs[0]) == signs[-1]:
            assert any(a == b for a, b in zip(signs, signs[1:]))
    return 2 ** (h + 1)


if __name__ == "__main__":
    assert __debug__, "run without -O"
    clean = short = long = 0
    for s in range(3, 65):
        clean += boundary_checks(s)
        a, b = interval_checks(s)
        short += a
        long += b
    print("s=3..64; cleaning cases:", clean)
    print("short differing intervals rejected:", short)
    print("long differing intervals with forced LR:", long)
    print("s=3..10; exterior sign words:", sum(map(parity, range(3, 11))))
    print("finite checks passed, not a proof for arbitrary graphs or orders")

