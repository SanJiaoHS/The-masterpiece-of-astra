"""Validate the distributed CSV and polygon certificates without importing the solver."""
import csv
import json
from itertools import permutations
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def shape(vertices):
    """Translate each grid isometry to put the least vertex at the origin."""
    def normal_form(sign, order):
        points = sorted(tuple(sign * v[i] for i in order) for v in vertices)
        return tuple(tuple(x - y for x, y in zip(v, points[0])) for v in points)

    return min(normal_form(s, order)
               for s in (1, -1) for order in permutations(range(3)))


def area(vertices, n):
    """Verify clockwise convexity and supporting grid lines while computing area."""
    assert 3 <= len(vertices) <= 6
    assert len(set(map(tuple, vertices))) == len(vertices)
    for v in vertices:
        assert len(v) == 3 and all(type(t) is int for t in v)
        assert sum(v) == 0 and max(map(abs, v)) <= n
    total = 0
    for a, b in zip(vertices, vertices[1:] + vertices[:1]):
        assert sum(x == y for x, y in zip(a, b)) == 1
        for v in vertices:
            if v != a and v != b:
                assert (b[0]-a[0])*(v[1]-a[1]) < (b[1]-a[1])*(v[0]-a[0])
        total += b[0]*a[1] - a[0]*b[1]
    assert total > 0
    return total


def separated(p, q):
    """A separating axis can be taken normal to an edge of either polygon."""
    return any(max(s * v[i] for v in p) <= min(s * v[i] for v in q)
               for i in range(3) for s in (1, -1))


def check_partition(n, witness, pieces_expected, defect):
    polygons = witness["pieces"]
    assert len(polygons) == pieces_expected
    sizes = [area(p, n) for p in polygons]
    assert sizes == witness["areas"]
    assert max(sizes) - min(sizes) == defect
    assert len({shape(p) for p in polygons}) == len(polygons)
    for i, p in enumerate(polygons):
        assert all(separated(p, q) for q in polygons[:i])
    # With containment and disjoint interiors, full area certifies coverage.
    assert sum(sizes) == 6*n*n


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    with (DATA / "defects.csv").open(encoding="utf8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    examples = json.loads((DATA / "examples.json").read_text(encoding="utf8"))
    assert len(rows) == 9999 and len(examples) == 255
    checked = 0
    for n, row in enumerate(rows, 2):
        assert int(row["n"]) == n
        sizes = [int(row[f"area{i}"]) for i in range(1, 5)]
        assert min(sizes) > 0 and sum(sizes) == 6*n*n
        assert max(sizes) - min(sizes) == int(row["D4"])
        if n > 256:
            continue
        record = examples[str(n)]
        assert sizes == record["four"]["areas"]
        assert row["one_D4_form"] == record["four"]["form"]
        check_partition(n, record["four"], 4, int(row["D4"]))
        checked += 1
        assert len(record["three"]) == (int(row["D3_orbits"]) if n >= 4 else 0)
        for witness in record["three"]:
            check_partition(n, witness, 3, int(row["D3"]))
            checked += 1
    print(f"Verified {len(rows):,} CSV rows and {checked} polygon certificates.")


if __name__ == "__main__":
    main()
