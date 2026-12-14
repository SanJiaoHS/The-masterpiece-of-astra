# Review notes · 核查记录

**Status / 状态 (2026-12-14).** AI-generated partial result; not peer reviewed, not formalized, and not a proof of the unrestricted conjecture. The two versions are [English](paper.en.md) and [中文](paper.zh-CN.md).

这是 AI 生成的部分结果，未经同行评审和形式化验证。论文排除的是随长度增长的指定位置范围，而非所有位置；没有给出能实际代入的最小长度。本文不保证首创性。

## What to check first · 复核要点

1. **Direction and endpoints.** The later term has to be strictly above the preceding multiple of a prime. A zero residue does *not* put the next multiple in a block shorter than that prime. Formula (5) includes the left endpoint of the fractional-part arc, excludes the right endpoint, and is used only for primes larger than the block length.
2. **One mode, not statistical independence.** Only the earlier block is tested against its own first mode. For the later block the mixed frequencies are $n+k/2+hm$ with *fixed integer* $h$. When both $n/k$ and $(m-n)/k$ diverge, these have absolute value divided by $k$ tending to infinity, even for $h=0,-1$. This avoids the false assertion that all pairs of phases are jointly equidistributed. A continuous approximation to the later indicator uses only its marginal law.
3. **Order of limits.** The prime band $(ak,bk]$ is fixed before taking $k\to\infty$; its upper endpoint factor $b$ can then be arbitrarily large. No uniformity as $b$ varies with $k$ is required. The finitely many Fourier coefficients of any one approximation are treated before passing to the approximation limit.
4. **Variable derivative order.** The derivative bound is exactly the form in [Arias de Reyna, p. 1, (2)](https://arxiv.org/pdf/2407.02094#page=1). The constants are uniformly below 11. The powers of an interval length after undoing normalization are nonnegative. In the Type II sum the longer side is used for cancellation, ensuring its length scale is at least a constant times the square root of $X$. Near-diagonal pairs are estimated separately. A power-saving with an unspecified order-dependent constant would not by itself imply the stated range.
5. **Slow divergence.** For $|z|/X$ up to a fixed power of $\log X$ the argument uses the prime number theorem with an arbitrarily large fixed logarithmic saving, not the Type II estimate. The large exponent 10000 separates two regimes; it is not an effective threshold.
6. **Determinant condition.** The nonzero determinant argument applies to prime powers under one-way LCM divisibility. The support-only theorem does not assume this stronger hypothesis. Multiples of $bP$ form a sufficient discarded subset, including when $b$ and $P$ have a common factor.

中文复核提示：整除弧段是左闭右开；跨段比较只用一个傅里叶模式，不假定两相位独立。先固定素数区间比例再令长度趋于无穷。变阶导数估计需要统一常数，双线性和须沿长边求和；低频另用素数定理。第 4 节针对素数幂的命题需要最小公倍数整除条件，仅有素因子集合包含关系并不自动满足该条件。

## Reproducible finite checks · 可复现的有限核验

Run in this folder with Python 3.10 or later; no packages, input files beyond the two papers, network or random numbers are required. The recorded run used Python 3.12.16.

~~~sh
python3 verify.py
~~~

~~~text
PASS: 319,320 individual arc tests and 662,260 disjoint block pairs.
PASS: 157,964 factorial-divisibility tests for Proposition 3.
PASS: 1,578,038 nonzero common-prime-power determinant tests.
PASS: 167,400 integer log-prime coefficients of Vaughan's identity.
PASS: 29 paired displays (translated text labels and trailing punctuation ignored).
Finite checks only. The proof of the asymptotic statements is in the papers.
~~~

- Disjoint pairs use $1\le k\le40$ and $m+k\le220$. The prime support computed directly from each product is compared with the modular endpoint test. The example $(n,m,k)=(1,7,2)$ has no new primes but different LCMs: equality of support is genuinely weaker.
- The factorial test covers $2\le k\le69$, $2\le b\le24$, $0\le m\le100$. The determinant test checks individual shared prime powers across two blocks, **without** presupposing that a full LCM collision exists.
- Vaughan's identity is verified exactly as a vector of integer coefficients of $\log p$ for each prime $p\le300$, every positive integer through 300, and nine cutoffs. No floating-point comparison of logarithms is involved.
- The display check compares the two files after removing text labels and trailing punctuation. It also checks consecutive equation numbering. It cannot certify the surrounding translations.

在本目录运行上述命令即可，不需联网和安装第三方库。验证脚本检查有限范围内的整除指标、阶乘整除关系、非零行列式和 Vaughan 恒等式，并比对中英文的陈列公式。它不能证明无穷范围结论，不能确定有效阈值，也不替代对论证的独立审核。

## Literature scope · 文献核查范围

This is a bounded search, not a novelty certificate. The following sources help distinguish the question and nearby results.

- [Erdős Problems 677](https://www.erdosproblems.com/677) and [revision history](https://www.erdosproblems.com/history/677). The live problem page was not directly readable in this search; the indexed history was cross-checked with [Formal Conjectures 677](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/677.lean). The [teorth status table](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) listed 677 as “falsifiable” in the retrieved snapshot, with status date 2026-10-26. This is a database category, not evidence for a counterexample. The Lean statement linked here is not a formal verification of this note.
- [Balasubramanian–Shorey–Waldschmidt (1989), §5](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ActaMathHungar54-1989.pdf#page=10) concerns products with identical prime divisors, in contrast to the term-by-term condition earlier in that paper. [Danesh–Bianchetti (2026), Theorem 23](https://ijmttjournal.org/public/assets/volume-72/issue-9/IJMTT-V72I9P101.pdf#page=26) gives power-type location and gap estimates for an LCM collision.
- [Wu, Palomar summary](https://open-research-index.vercel.app/r/palomar/PALOMAR-2026-11-29-000011) describes special witnesses and bounded-length exclusions. [Julsgaard's preprint](https://aixiv.online/pdf/2612.03214) treats lengths five and six. These entries concern different parameter regimes; neither proof is used here. [Venkat’s note on equal prime support](https://hexagonmath.org/2611.00599v1) also treats unequal lengths, an important distinction for the related [Problem 931](https://www.erdosproblems.com/931).
- The [OpenAI math overview](https://github.com/openai/math/blob/main/overview.tex) and [revision history](https://github.com/openai/math/blob/main/history.md) were checked for relevant entries. The listed [joint Dickman law for consecutive integers](https://github.com/openai/math/tree/main/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026) concerns a density statement about adjacent integers, not a uniform lower bound for two arbitrary disjoint blocks. Nothing from that work is assumed in the proof.

检索未发现与本文结论逐字对应的定理，但搜索索引、论坛、预印本和未公开工作均可能不完整。这不是文献优先权证明。论文真正依赖的外部定理是带余项的素数定理与显式导数估计；其他材料用于界定问题和比较范围。
