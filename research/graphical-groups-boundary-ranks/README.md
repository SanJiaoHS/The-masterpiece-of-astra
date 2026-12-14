# Boundary ranks for graphical groups · 图群共轭类计数的边界连接秩

**AI-generated research note, not peer reviewed. / AI 生成的研究札记，未经同行评审。**

[English paper](paper.en.md) · [中文论文](paper.zh.md) · [Checks](checks.txt) · [Review notes](REVIEW.md)

A graph, a residue-field size $q$, and a congruence level $k$ determine a finite graphical group. How much information must pass across a separator to count its conjugacy classes by size?

- **Exact rank:** for $b$ independent labelled boundary vertices, the generic ranks are polynomials in $k$ of degrees $2b$ (all class sizes) and $2b-1$ (ordinary class number) for $b>0$. The paper gives their exact generating functions and finite-alphabet versions.
- **Algorithm:** on graphs of fixed treewidth, compute a full symbolic answer in time polynomial in graph size and the numeric value of $k$. On a path, there are $(k+1)(k+2)/2$ refined one-vertex types and $k+1$ ordinary ones.
- **Scope:** finite levels, exact arithmetic, simple graphs. Connection rank constrains bilinear summaries, not all algorithms. This is a research preprint, not peer-reviewed.

问题是：沿分隔集拼接两张图时，要保留多少信息才能按大小统计图群的共轭类？文中用截断前缀树给出精确的连接秩与符号动态规划。在固定树宽下，无需逐一枚举 $(k+1)^n$ 种赋值分布。树宽固定时，算法用时是图的规模与层数数值 $k$ 的多项式，并非只依赖 $\log k$ 的多项式。这里不计算一次涵盖无限多层的有理函数。

## Run · 复现

Python 3.10+, standard library only. In this directory run:

```sh
python -B prefix_dp.py
python -B verify.py
```

The second command must end in `PASS`. The deterministic reference output is in [checks.txt](checks.txt). Do not use `python -O`: the verifier relies on assertions. No network access or external repository is needed.

只使用 Python 标准库。第二条命令末行应为 `PASS`，结果可与 [checks.txt](checks.txt) 逐行对照。验证依赖断言，不要使用 `-O`。无需联网或下载其他代码。

```python
from prefix_dp import class_polynomial, evaluate, histogram, type_count

edges = [(0, 1), (1, 2), (2, 3)]
C = class_polynomial(4, edges, k=2)
print(histogram(C, q=2))
# {0: 64, 1: 64, 2: 208, 3: 192, 4: 352, 5: 128, 6: 64}
print(evaluate(C, 2, 1))  # 1072
print(evaluate(C, 2, 2))  # 16384 = 4**7
print(type_count(2, 2), type_count(2, 2, ordinary=True))  # 42 14
```

- Vertices are numbered from zero. Sparse polynomial keys are exponent pairs $(i,j)$ for $q^i U^j$. In the histogram, key $j$ means a class of size $q^j$, not size $j$.
- Use `ordinary=True` for a separate symbolic computation at $U=1$. The implementation computes symbolic tables before numerical substitution; a cap at small alphabet size is available in `type_count`, not used to shrink the symbolic table. When $Q=q$, call `type_count(..., ordinary=True, alphabet=q)` for the actual ordinary rank.
- By default, the code eliminates a current minimum-degree vertex and fills its remaining neighborhood. This heuristic does not guarantee minimum width. An optional `order` accepts a vertex permutation. The cost depends on the induced width of that order.
- 顶点从零编号；多项式字典的键为 $q^iU^j$ 的指数对，直方图中的键 $j$ 表示类大小是 $q^j$。使用 `ordinary=True` 可单独计算普通类数。默认最小度消元不保证最小宽度，可以通过 `order` 指定次序。

## Files · 文件

| File | Purpose |
| --- | --- |
| [paper.en.md](paper.en.md), [paper.zh.md](paper.zh.md) | Matching English and Chinese preprints; §9 gives sources and scope. |
| [prefix_dp.py](prefix_dp.py) | Refined and ordinary symbolic table algorithms; rank recurrence. |
| [verify.py](verify.py) | Direct commutator images, symbolic Kruskal comparison, explicit gluing minors, path transfer. |
| [checks.txt](checks.txt) | Deterministic output of the verifier. |
| [REVIEW.md](REVIEW.md) | Assumptions, failure modes, independent checks and limits. |
| [SHA256SUMS](SHA256SUMS) | SHA-256 of the seven files above including this README; run `sha256sum -c SHA256SUMS` where available. |

The fixed-profile starting point is [Destopirow, §1, revision 8d6d374](https://github.com/Destopirow/graphical-zeta-forests/blob/8d6d3744e1d7bdc5ef40607c56db0de3c1299f64/PROOF.md). The separate finite-level rank and table arguments are given in full here.
