# Proof review and finite checks · 证明复核与有限检查

[English manuscript](paper.en.md) · [中文稿](paper.zh-CN.md)

## Scope / 适用范围

The upper bounds apply to uniformly permuted labelled multisets of sizes **strictly above $1/4$ and at most $1/2$**. No perfect offline partition, i.i.d. input, or fixed support size is assumed. The $15/11$ proof requires Any Fit with nonanticipating choices. The $47/35$ appendix additionally requires that an available pair have priority over any singleton, as in Best Fit. Neither is an unrestricted upper bound for [TCS-7381](https://prove2.me/theorems/55a0a23c-5642-5f9c-9427-18c6e87c7e95). The finite checks are not premises of either proof.

两个上界均针对尺寸**严格大于 $1/4$ 且不超过 $1/2$** 的带标签物品多重集，其排列均匀随机。不要求存在恰好装满的离线方案，不要求独立同分布输入，也不限制物品尺寸的种类数。$15/11$ 只要求算法属于不能预知未来排列的 Any Fit；附录的 $47/35$ 还要求可接收当前物品的二元箱优先于单件箱，Best Fit 满足此条件。两者都不是 [TCS-7381](https://prove2.me/theorems/55a0a23c-5642-5f9c-9427-18c6e87c7e95) 的一般上界。两项证明都不以有限测试为前提。

## Audit points / 关键核查点

1. **Before versus after.** The indicator $S_t$ is observed before the arrival at $t$. A completion counted by $C_0$ adds one more candidate start to $N_0$ as well as possibly accepting a second charge. The final two or three positions are subtracted in the expectation estimates, not silently included.
2. **The order of the four samples matters.** The first two are the provisional pair. The last two give separate chances to fit it. For a fixed four-subset one must average over internal order; it is not a symmetric sum test.
3. **Conditional law.** The algorithm can bias the remaining distribution *given its state*. The proof bounds the expectation of the absolute discrepancy of the entire random suffix statistic from its full-list value, then multiplies that discrepancy by an indicator of magnitude at most one. It never assumes that the remaining labels are independent of the packing.
4. **Uniform remainder.** The four-item proof uses $r_0=q(4-q)/3$ directly. Eliminating $N_0$ gives a denominator $4-q^2\ge3$, so no division by a small $q$, $r$ or $1-q$ occurs.
5. **Endpoint sizes.** At $1/4$ four items may fit; above $1/2$ two items can be incompatible. In either case the counting identities cannot be invoked unchanged.

1. **到达前与到达后。** $S_t$ 取第 $t$ 件到达前的状态。计入 $C_0$ 的成三步不仅可能多对应一个窗口，也会给 $N_0$ 多贡献一个候选起点。末尾两个或三个无法作为起点的位置在期望估计中已扣除。
2. **四件物品的顺序有意义。** 前两件是候选配对，后两件提供两次尝试。固定四元素子集后必须对内部顺序取平均，不能只看对称的总和条件。
3. **条件分布。** 给定当前算法状态，剩余物品的分布可能有偏。证明先估计随机后缀统计量与整表统计量之差的绝对值期望，再利用起点指示量至多为一。没有假设剩余标签与当前装箱独立。
4. **一致的余项。** 四件情形直接使用 $r_0=q(4-q)/3$。消去 $N_0$ 后分母为 $4-q^2\ge3$，不需要除以可能很小的 $q$、$r$ 或 $1-q$。
5. **端点。** 允许 $1/4$ 可能装入四件；允许大于 $1/2$ 则可能有两件不能同箱。上述计数恒等式在这两种情况下均不可直接照搬。

## Reproduce / 复现

Run `python3 verify.py` using the Python standard library (checked under Python 3.12). No network, floating-point tolerance or external package is used. The script has SHA-256 `558355635ec29f7b312e6b4c53041b1f221f0d1eafe5694e97c498e2c0c9f403` with LF newlines.

运行 `python3 verify.py` 即可，只需 Python 标准库（使用 Python 3.12 测试）。不使用网络、浮点容差或外部包。脚本按 LF 换行时的 SHA-256 见上。

```text
Any Fit distinct load-history runs: 116772
Best Fit labelled size sequences: 87360
Three-row orbits: 4608
Subset variance cases: 59
PASS
```

* For every sequence of lengths 3 through 8 over $\{13,15,17,24\}/48$, branch over all distinct feasible load/count choices. Bins identical in both attributes need not be branched separately. Check the singleton invariant, (1), the earliest-completion rule and the refined caps of (2). On BF branches also check the four-item windows.
* Enumerate the nine cyclic orbits for each ordered trio of feasible unordered three-item multisets from this same alphabet, allowing repeated rows.
* For five small lists, enumerate every remaining-label subset of every eligible size and compute its three- and four-item fitting probabilities exactly, including internal orders. Check means, variance bounds, the with-replacement discrepancy, and the independent-draw lower bound for $r$.
* The 16 displayed mathematics blocks in the English and Chinese versions were compared, ignoring only terminal punctuation.

- 枚举 $\{13,15,17,24\}/48$ 上所有长度为 3 至 8 的序列，并对每一种可行的不同载荷、件数选择分支。两项属性均相同的箱子不必分开枚举。检查单件箱不变量、(1)、最早成三步规则与 (2) 的分类上限；对 BF 路径额外检查四件窗口。
- 对同一尺寸集合的所有可行无序三件多重集，选出有序三行，允许重复行。逐一枚举每三行的九个循环轨道。
- 对五份小型输入，枚举所有合法大小的剩余标签子集，并精确计算三件、四件事件及相应内部顺序的概率。核对均值、方差界、有放回与无放回的差异，以及独立抽样时 $r$ 的下界。
- 已比对中英文稿的 16 个独立公式块，只忽略末尾标点。

## Literature boundaries / 文献边界

The statements were compared with the size assumptions of [ICALP 2022, Theorem 4](https://doi.org/10.4230/LIPIcs.ICALP.2022.12) and the [SSRN abstract, September 2026](https://doi.org/10.2139/ssrn.7520339). The latter's reported $1.46401$ is a BF-specific comparator, not an input to the proof, not an assertion of a current record, and not a bound for the unrestricted problem. No claim of exhaustive prior-art coverage or independent peer review is made.

已对照 [ICALP 2022 定理 4](https://doi.org/10.4230/LIPIcs.ICALP.2022.12) 与 [2026 年 9 月的 SSRN 摘要](https://doi.org/10.2139/ssrn.7520339) 的尺寸范围。后者所报告的 $1.46401$ 仅是 BF 在此受限情形下的比较基准，不是本证明的前提，不代表已确认的当前纪录，也不是不限制尺寸时的上界。不声称检索穷尽了所有先前工作，本文亦未经同行评审。
