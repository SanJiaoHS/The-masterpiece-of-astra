# Verification and scope / 复核与适用范围

[English proof](paper.en.md) · [中文证明](paper.zh-CN.md)

**Result / 结论.** An AI-generated, non-peer-reviewed special case of [TCS-7488](https://prove2.me/theorems/c38c5823-4343-58bf-9da3-50a35ebb5c9f). It does not resolve the unrestricted question.  
本札记由 AI 生成，未经同行评审。证明的是 TCS-7488 的一个特例，并未解决一般问题。

## Reproduction / 复现

Use Python 3.10 or later, with no external packages. The recorded run used CPython 3.12.16. Do not enable optimization, which disables assertions.  
使用 Python 3.10 或更高版本，无第三方依赖。记录的运行使用 CPython 3.12.16。请勿开启会禁用断言的优化选项。

```sh
python3 -B verify.py
```

`construct.py` materializes the recursive paths for inspection; it is not a low-memory generator. `verify.py` independently forms the expected sets by exhaustive products and checks set equality, list length, one-coordinate changes, and the auxiliary endpoint condition. It tests class membership by intersecting simple cycles within each connected family of overlapping cycles, independently of the constructor’s topological-sort test. Every arc internal to a nontrivial strongly connected component lies on a simple directed cycle, so these cycle families correspond exactly to the cyclic components.

`construct.py` 会把递归路径完整保存在内存中，便于检查，不适合大规模生成。`verify.py` 另行穷举所有坐标组合，检查配置集合、列表长度、相邻项是否只改变一个坐标，以及辅助端点条件。它还独立枚举简单有向环，把通过共同顶点相连的环归为一组，检查每组所有环的顶点交集是否非空。非平凡强连通分量内每条弧都属于某个简单有向环，所以这样的分组恰好对应含环的强连通分量。该判定不依赖构造程序使用的拓扑排序。

### Test domain / 检验范围

- Ladder: every starting position for 1–16 columns and 2–9 lanes.  
  梯形乘积：1 至 16 列、2 至 9 行的每个起点。
- Switch networks: all subsets of targets consistent with a fixed topological order on 0–4 switches and two terminals, with nonempty rows; separately, all target multisets of size 1–3 per row on 0–3 switches. Test every ordered viable pair, including the accept terminal. These families overlap.  
  开关网络：固定拓扑序和两个终点，穷举 0 至 4 个开关、各行非空且选项不重复的全部网络；另行穷举 0 至 3 个开关、每行 1 至 3 个可重复目标的全部多重集。遍历包括接受终点在内的所有可接受有序点对。两组网络有重叠。
- Rooted graphs: all nonempty parent lists without loops or parallel choices on 0–4 non-root vertices, disregarding irrelevant arcs entering the root in the original orientation. A separate seeded sample draws 500 graphs for each of 5 and 6 non-root vertices, selecting 1–4 parents per row. Out-of-class instances are skipped, not claimed as verified.  
  有根图：非根顶点数为 0 至 4，每个父节点列表非空，无自环或平行选项；忽略原方向中指向根的无关弧。另以固定种子分别抽取 500 个有 5、6 个非根顶点的实例，每行 1 至 4 个选项。不属于定理范围的图被跳过，不算已验证实例。

### Recorded output / 实测输出

```text
Ladder: {'cases': 5984, 'states': 424864}
Example m=1..4, tree counts: [1, 16, 324, 8192]
Labeled DAGs, repeated targets {'networks': 5995, 'ordered_pairs': 65980, 'settings': 674455}
Simple DAGs {'networks': 10105, 'ordered_pairs': 184273, 'settings': 1733939}
Rooted, up to 4 non-root vertices: {'checked_graphs': 34735, 'graphs': 50979, 'not_reachable_in_class': 3244, 'outside_class': 13000, 'trees': 309929}
Sampled, 5 or 6 non-root vertices: {'checked_graphs': 334, 'graphs': 1000, 'not_reachable_in_class': 48, 'outside_class': 618, 'trees': 9963}
All checks passed.
```

The finite checks test the implementation. The proof of the infinite family is the induction in the paper, not extrapolation from these counts.  
上述数字只检验实现。无穷图族的结论来自论文中的归纳论证，不是对有限样本的外推。

## Proof audit / 证明复核

**Rejected shortcut.** It is false that an arbitrary start in a two-lane ladder always allows an arbitrary final column. Start in the middle column of a three-column ladder and also require the end there. A Hamilton path would join the two middle vertices. Closing the path with their rung would yield a Hamilton cycle containing that rung, impossible because the four corners force the perimeter. Lemma 2 only prescribes the **last** column of the base path, which Lemma 3 makes target-accepting by induction.

**已排除的错误捷径。** 双行梯形图不能任意指定起点和终点列。例如在三列双行图中，若起点和终点都在中间一列，哈密顿路径必连接中间两个顶点。加上中间的横档就会得到一个使用该横档的哈密顿环；但四个角点都只有两条边，已强制哈密顿环使用整个外围，矛盾。引理 2 只要求终点位于底层路径的**最后一列**，由引理 3 的归纳步骤保证这列满足目标条件。

**Literature check, 14 December 2026.** The [benchmark assessment](https://vaclavrozhon.github.io/TCS500/solution-assessments.json) dated its TCS-7488 review 23 November 2026. The [problem record](https://prove2.me/theorems/c38c5823-4343-58bf-9da3-50a35ebb5c9f) is dated 8 December 2026. We checked the three primary references in the note and searched the [OpenAI math catalog](https://github.com/openai/math/blob/main/overview.tex) for arborescences, Gray codes, switching networks, and Hamiltonian paths. We found no exact match for this theorem in those materials. This scoped check does not establish priority.

**文献核对，2026 年 12 月 14 日。** 上述题库的 TCS-7488 评估日期为 2026 年 11 月 23 日，题目记录日期为 12 月 8 日。除正文三项一手文献外，还在 OpenAI 数学论文目录中检索了有根有向树、格雷码、开关网络和哈密顿路径等主题。在核查范围内没有发现完全相同的结论，但这不能证明首创性。
