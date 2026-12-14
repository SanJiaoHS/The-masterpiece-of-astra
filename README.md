# The masterpiece of astra

**How evenly can a hexagon be cut?**

[Read the research note](RESEARCH.md) · [Download the 18-page PDF](output/pdf/hexagon-partitions.pdf) · [Browse the data](data/defects.csv)

A regular hexagon of side $n$ contains $6n^2$ elementary triangles. Cut it along grid lines into convex pieces. No two pieces may be congruent, even after reflection. How small can the difference between the largest and smallest areas be?

At side 15, the best three-piece partition has areas **440, 451 and 459**. Requiring exactly four pieces increases the minimum difference from **19 to 26**.

![Optimal three- and four-piece partitions of a hexagon of side 15, with each area labeled](figures/start.png)

## What the note investigates

- **Three pieces.** At most two optimal partitions remain after identifying board symmetries. The note derives a natural density of $(1-1/\sqrt{3})/2$ for side lengths with two optima. The first tie between a T and two parallel chords is at 95. The next is at 694,792,635.
- **Four pieces.** An exact search returns the minimum defect $D_4(n)$ and a partition attaining it. The argument bounds the number of candidates independently of $n$ and the cost by $O(\log n)$ operations on integers with $O(\log n)$ bits.
- **Small gaps.** For fixed $0<\alpha<1$, the proposed asymptotic count of $2\leq n\leq N$ with $D_4(n)\leq n^\alpha$ is $N^\alpha/(4\alpha\sqrt{10})$.
- **Any number of pieces.** The strip construction gives a proposed upper bound of $(9.780+o(1))n^{5/6}$. Whether a gap of zero is possible remains unresolved here.

This is a **research draft for review**. It builds on [Érika Roldán’s preprint](https://arxiv.org/pdf/2612.12915v1), the [TrureTuring three-piece proof record](https://www.trureturing.org/research/roldan-2026-taeuber-arp-conjecture-63/), related four-piece work, and [Garrison, Seiler and Semchankau’s strip method](https://arxiv.org/abs/2609.01998). Section 17 distinguishes these sources from the derivations in this note. The draft has not been peer reviewed or formally verified. No claim of priority is made.

## Run the solver

Use Python 3.10 or later from the repository root. Solving, testing and regenerating the data require only the standard library.

```sh
python src/hexagon.py 12 15 95 140 456
```

The command emits one JSON object per side length. Each includes `D3`, `D4`, the four-piece `form`, the `areas`, the polygon vertices in `pieces`, and the number of candidates `examined`. Vertices are cyclic triples $(u,v,z)$ with $u+v+z=0$. For plotting, use $(u+v/2,\sqrt{3}v/2)$. Each area counts elementary triangles.

| Side | Three-piece minimum | Four-piece minimum | One optimal four-piece form |
| ---: | ---: | ---: | --- |
| 12 | 21 | 2 | Central chord |
| 15 | 19 | 26 | Cap and two cuts |
| 95 | 329 | 119 | Cap and two cuts |
| 140 | 462 | 311 | Cap and a Y |
| 456 | 1,156 | 2 | Central chord |

To inspect both optimal three-piece partitions at side 95, run this from the repository root.

```python
from src.hexagon import area, three

defect, solutions = three(95)
for key, pieces in solutions.items():
    print(key, defect, sorted(area(p) for p in pieces))
```

Both partitions have defect 329 and areas 17,871, 18,079 and 18,200. They lie in different symmetry classes.

![Moving the stem at side 8 and changing the cut pattern at side 95 both preserve the area list](figures/ties.png)

## Reproduce the checks

Run Python with assertions enabled. The full cell enumeration takes longer than the quick checks.

```sh
python src/verify.py
python src/check_witnesses.py
python src/check_cells.py 12
```

For the full checks and regenerated CSV and JSON, run

```sh
python src/check_cells.py 32
python src/verify.py --large-y --tables
```

- The certificate checker verifies all 9,999 CSV rows for area consistency and all 561 stored partitions for grid alignment, coverage, convexity, disjoint interiors, noncongruence and the reported defect. It checks feasibility. Optimality also needs the lower-bound arguments.
- The cell enumerator uses triangle centroids and sets. At side 2 it checks all 1,025 convex four-piece covers. From sides 2 through 32 it checks 130,541 three-piece and 35,733,543 four-piece candidates including repeats. For $n\geq3$ it shares Roldán’s structural classification with the solver.
- The larger Y test checks 3,734,191 potential apices in 40 cap remainders at 38 sampled side lengths. All 31 apices passing the area window survive the reduction.
- The frequency check counts 211,326 side lengths with two optimal three-piece orbits for $4\leq n\leq10^6$. Of these, exactly one is a tie between different cut patterns.
- The strip check covers every side length from 4,096 through 5,099 and includes a regression test for three pairs of congruent pieces in the uncapped construction.

## Files and conventions

| File | Contents |
| --- | --- |
| [RESEARCH.md](RESEARCH.md) | Definitions, proofs, limitations, and references |
| [src/hexagon.py](src/hexagon.py) | Integer polygon solver. `three(n)` and `three_count(n)` start at 4. `four(n)` starts at 2. |
| [src/check_cells.py](src/check_cells.py) | Separate enumeration using elementary triangle sets |
| [src/check_witnesses.py](src/check_witnesses.py) | Standalone validation of the distributed CSV and polygon data |
| [src/verify.py](src/verify.py) | Arithmetic checks, examples, strip generator and table builder |
| [data/defects.csv](data/defects.csv) | 9,999 rows for side lengths 2 through 10,000 |
| [data/examples.json](data/examples.json) | One four-piece witness per side from 2 through 256 and all optimal three-piece representatives from 4 through 256 |
| [src/typeset.py](src/typeset.py) | Builds the PDF and the five figures using the solver and the Markdown manuscript |

In the CSV, `D3_orbits` counts optimal three-piece partitions up to board symmetries. `parallel_optimal` is 1 exactly when parallel cuts attain the minimum. The columns `one_D4_form` and `area1` through `area4` describe one selected optimum. A tie can change which representative is reported. `candidates_scored` counts complete four-piece candidates passed to the scoring routine before filtering.

For the unrestricted construction, `strips(n)` in `src/verify.py` yields the rhombus index, strip width, piece count, minimum height and remainder. Section 15 explains how to reconstruct every piece. The construction assumes $n\geq4096$.

## Rebuild the illustrated note

The prebuilt PDF and figures are included. The optional pinned rendering environment targets Python 3.13. To rebuild them, install the optional rendering dependencies in a Python environment and run

```sh
python -m pip install -r requirements-pdf.txt
python src/typeset.py
```

The renderer is tailored to this manuscript. It uses the fonts bundled with Matplotlib. The tested build used Python 3.13.1. Regenerating the note writes to `output/pdf/` and `figures/`. No network access is needed once the dependencies are installed.


## License

[MIT License](LICENSE) · Copyright (c) 2026 SanJiaoHS. Referenced third-party works retain their own terms.
