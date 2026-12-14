# Verification and scope / 复核与适用范围

[English proof](paper.en.md) · [中文证明](paper.zh-CN.md)

This is an AI-generated, non-peer-reviewed special case of [TCS-7488](https://prove2.me/theorems/c38c5823-4343-58bf-9da3-50a35ebb5c9f). The core is arbitrary, but the required added spokes are not optional.  
本札记由 AI 生成，未经同行评审。核心图可以任意选取，但定理要求的偶数长度辐条不能从结论中省去。这不是 TCS-7488 一般情形的解答。

## Reproduction / 复现

Run with Python 3.10 or newer, no third-party modules. The recorded run used CPython 3.12.16. Use assertions, not `-O`.  
使用 Python 3.10 或更高版本，无须第三方模块。以下记录使用 CPython 3.12.16。请保留断言，勿使用 `-O`。

```sh
python3 -B verify.py
```

`construct.py` materializes paths and is intended for small instances. `verify.py` enumerates independent expected sets, checks exact coverage and uniqueness, inspects every move, and verifies endpoint acceptance in the abstract system. For the physical graph tests, the checker builds actual spoke vertices, tries every parent function on those vertices and the core, and tests reachability of the root. It then decodes each generated state to a full pointer assignment and checks the set, length and single-parent transitions directly.

`construct.py` 把路径完整保存在内存中，适合小实例。`verify.py` 独立穷举预期集合，检查是否不重不漏、每一步是否合法，以及抽象系统的端点是否接受。对实际图，检验程序建出所有辐条内部顶点，枚举这些顶点和核心顶点的每一种父指针组合，并检验是否都能到达根。随后把生成的状态还原为完整的指针配置，直接比较集合、长度和相邻两项改变的父指针数量。

### Test domain / 检验范围

* Every start at a boundary row for 1–30 columns and all even row counts from 2 through 24.  
  1 至 30 列、2 至 24 之间所有偶数行的矩形，穷举两条边界行上的起点。
* Every 0–3 vertex system with one designated length-2 option to $+$ per vertex, and any subset of unit-length options to the other core vertices and either terminal. All allowable source and target requests are tested. A separate seeded sample allows repeated choices and mixed lengths.  
  0 至 3 个核心顶点，每个顶点有一个指向 $+$ 的长度为 2 的指定选项。其他长度为 1 的选项可任意选取，指向其余核心顶点或两个终点之一。穷举所有允许的起点和目标请求。另以固定种子抽样，允许重复选项和混合长度。
* All loopless simple directed cores on 0–4 labeled vertices, each with a single bidirected length-2 spoke per vertex. For 0–3 vertices we also allow every subset of additional direct spokes. Another 36 graphs have a bidirected pair as their core, two primary spokes of lengths independently selected from 2, 4, 6, and either no extra spoke or an extra spoke of length 1, 2 or 3 at the first vertex.  
  对 0 至 4 个标号顶点的全部无自环简单有向核心图，每个顶点添加一条长度为 2 的双向辐条。核心顶点数为 0 至 3 时，另允许任意子集的顶点添加直连辐条。另有 36 个实例的核心为两个双向相连的顶点，两条主辐条的长度分别独立取 2、4、6，并在首个顶点处选择不加额外辐条或再加一条长度为 1、2、3 的辐条。

### Recorded output / 实测输出

```text
Rectangles: 11160 starts
Two-terminal exhaustive: {'requests': 66129, 'states': 5315177, 'systems': 4165}
Two-terminal mixed sample: {'requests': 969, 'states': 265119, 'systems': 100}
Physical graphs, length-2 spokes: {'graphs': 4627, 'trees': 537733}
Physical graphs, mixed spokes: {'graphs': 36, 'trees': 1107}
All checks passed.
```

## Independent count / 独立计数

For a complete bidirected core on $n\ge1$ vertices and one spoke of even length $L$ per vertex, collapse active spokes to edges of a tree on the core and root. If the root has degree $k$, exactly $n-k$ dormant spokes contribute $L$ cut positions each. In the Prüfer sequence of that tree, $k-1$ entries equal the root. Thus each root symbol has weight 1, and each of the $n$ other symbols has weight $L$. Summing the weights over all length-$(n-1)$ sequences gives $(1+nL)^{n-1}$ trees. The following separate check passed for all 13 parameter pairs in the code, including $(n,L)=(4,2)$ with 729 trees.

对 $n\ge1$ 个顶点的完全双向核心图，设每个顶点恰有一条偶数长度 $L$ 的辐条。将被选中的辐条缩成边，得到核心顶点和根上的一棵树。若根的度数为 $k$，则恰有 $n-k$ 条未选用的辐条，每条有 $L$ 个切分位置。该树的 Prüfer 序列中有 $k-1$ 项是根，因此根符号的权重为 1，其他 $n$ 种符号各有权重 $L$。对所有长度为 $n-1$ 的序列求权重和，得到 $(1+nL)^{n-1}$ 棵树。以下独立检验的 13 组参数全部通过，其中 $(n,L)=(4,2)$ 时有 729 棵树。

```python
from construct import YES,gray
for n in range(1,6):
    for d in (2,4,6):
        g={v:((YES,d),)+tuple((w,1) for w in range(n) if w!=v) for v in range(n)}
        count=(n*d+1)**(n-1)
        if count>30000:
            continue
        got=len(gray(g))
        assert got==count
        print((n,d),got)
```

## Limits and attribution / 局限与文献

The counts test the implementation, not the induction for all sizes. In particular, the rectangular argument cannot simply discard its parity hypothesis: a three-by-three grid is bipartite with sides of sizes 5 and 4, so no Hamilton path can start in the smaller side, for example at the middle of a boundary row. This does not disprove Gray codes for odd spokes.

以上计算检验的是实现，不能代替对任意规模的归纳证明。矩形引理中的偶数条件不能直接删去：三行三列的网格图是两侧分别有 5 个和 4 个顶点的二分图，哈密顿路径不能从较小一侧的顶点出发，例如一条边界行的中点。这不意味着奇数长度的辐条不可能存在格雷码。

The [benchmark](https://vaclavrozhon.github.io/TCS500/solution-assessments.json) reviewed the general question on 23 November 2026. On 14 December 2026 we checked the primary references listed in the paper, searched for pivot Gray codes for subdivided cones and spokes, and checked the [OpenAI math catalog](https://github.com/openai/math/blob/main/overview.tex) for overlapping titles or summaries. No exact match was identified in those materials; this is not evidence of priority over all literature.

[题库](https://vaclavrozhon.github.io/TCS500/solution-assessments.json)对一般问题的评估日期为 2026 年 11 月 23 日。2026 年 12 月 14 日，我们核对了正文列出的一手文献，检索细分锥图和辐条的生成树格雷码，并查看了 OpenAI 数学论文目录中的相关标题与摘要。核查范围内没有发现完全相同的结论，但这不能证明首创性。
