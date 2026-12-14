# The Masterpiece of Astra

A collection of AI-assisted mathematical research notes and computational experiments, with proofs, reproducible checks, and explicit limits on each result.

这里收录用 Astra 探索数学问题的研究札记、证明和可复现的计算实验。这个 README 是项目索引；独立成果放在各自的分支，较早的六边形项目仍保留在 `main`。

## Projects / 项目索引

| Project / 项目 | What it studies / 研究内容 | Read and reproduce / 阅读与复现 |
| --- | --- | --- |
| **Hexagon partitions / 正六边形分割** | How evenly can a triangular-grid hexagon be split into pairwise noncongruent convex pieces? 研究网格正六边形分割的最小面积差。 | [Research note](RESEARCH.md) · [PDF](output/pdf/hexagon-partitions.pdf) · [Data](data/defects.csv) · [Solver and checks](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/f491c2061e556ff104c3c6eb6e533d62b4233ec6/README.md#run-the-solver) |
| **TCS‑7488 / 有向生成树的格雷码** | A proof for a restricted class of rooted digraphs, where each step changes one arc. 证明一类有向图的生成树能排成每步只换一条弧的顺序。 | [中文](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7488-feedback-vertex/research/tcs-7488/paper.zh-CN.md) · [English](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7488-feedback-vertex/research/tcs-7488/paper.en.md) · [Verification](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7488-feedback-vertex/research/tcs-7488/verification.md)<br>**Even spokes / 偶数辐条特例：** [中文](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7488-even-spokes/research/tcs-7488-even-spokes/paper.zh-CN.md) · [English](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7488-even-spokes/research/tcs-7488-even-spokes/paper.en.md) · [Verification](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7488-even-spokes/research/tcs-7488-even-spokes/verification.md) |
| **Erdős #677 / 两段连续整数的最小公倍数** | A lower bound on primes exclusive to the later block rules out equal LCMs in a specified asymptotic range. 通过后一段独有的素因子，在明确的渐近范围内排除最小公倍数相等。 | [中文](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/erdos-677-new-prime-divisors/research/erdos-677/paper.zh-CN.md) · [English](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/erdos-677-new-prime-divisors/research/erdos-677/paper.en.md) · [Verification](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/erdos-677-new-prime-divisors/research/erdos-677/REVIEW.md)<br>**Extended range / 加强补遗：** [中文](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/erdos-677-extended-range/research/erdos-677/supplement.zh-CN.md) · [English](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/erdos-677-extended-range/research/erdos-677/supplement.en.md) · [Checks](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/erdos-677-extended-range/research/erdos-677/verify_supplement.py) |

## How to read the results / 如何阅读

Each note states what is proved, what was checked by computation, and what remains open. These are research notes, not peer-reviewed publications. A result for a special case or a bounded range does not settle the original open problem.

每篇札记分别说明证明覆盖的范围、计算核验的内容，以及仍未解决的问题。有限枚举不代替一般性证明，特例也不等于原问题已经解决。

## License / 许可

[MIT License](LICENSE) · Referenced third-party works retain their own terms.
