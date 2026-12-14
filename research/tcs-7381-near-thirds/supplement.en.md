# Best Fit near one third: an all-triples certificate and a localization lemma

*Supplement to [A two-threshold certificate](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7381-best-fit/research/tcs-7381-best-fit/paper.en.md), 14 December 2026. AI-generated, not peer reviewed. [中文版](supplement.zh-CN.md).*

## 1. Why exclude the half-size items?

The main witness includes a positive proportion of items of size $1/2$ whose optimal bins contain two items. This supplement shows that the loss does not require those items, nontrivial size spread, or even equal-size labels. **The asymptotic random-order ratio is at least $1.16513$ with all sizes strictly between $1/4$ and $1/2$, even in a shrinking neighborhood of $1/3$.** The bound therefore also holds for unrestricted [TCS-7381](https://prove2.me/theorems/55a0a23c-5642-5f9c-9427-18c6e87c7e95). It remains one-sided.

This size regime is often called the 3-Partition case; see [Ayyadevara et al., ICALP 2022, Theorem 4](https://doi.org/10.4230/LIPIcs.ICALP.2022.12). A [September 2026 preprint by Liu et al.](https://doi.org/10.2139/ssrn.7520339) reports an upper bound of $1.46401$ for $(1/4,1/2]$. Near-third examples already occur in the literature. For instance, [Albers, Khan and Ladewig, Algorithmica 2021, §4.2, Lemma 5](https://doi.org/10.1007/s00453-021-00844-5) obtain $1.3$ on five items with optimum two. That example concerns an absolute ratio. The numerical claim here is about **unbounded optimum and uniform label permutations**. We do not claim historical priority for localization or for near-third examples.

**Theorem S.** For every positive multiple $n$ of $2304$ there are two explicitly specified lists, each with $n$ items, optimum $n/3$, and all sizes within $2^{-n}$ of $1/3$. For both lists,

$$
\mathbb E_\pi[\operatorname{BF}(I_n^\pi)]\ge
\frac{388376666667}{10^{12}}\,n-O(\sqrt n).
$$

* In the first list an optimal packing consists entirely of triples summing to exactly one.
* In the second all subset sums are distinct, and no subset sums to one. Its optimum still consists entirely of triples, now not exactly full.

These are different lists. When the optimum exceeds one, multiple exactly full bins would themselves give equal subset sums.

## 2. A general localization lemma

**Lemma.** Fix any $n$-item labelled input with sizes in $(1/4,1/2]$, and any $\varepsilon>0$. Its optimum and its BF bin count **for each label permutation individually** can be preserved by changing the sizes to lie in $(1/4,1/2)\cap(1/3-\varepsilon,1/3+\varepsilon)$. One can additionally arrange either preservation of all exactly full triples or distinctness of all subset sums with no capacity equalities.

**Proof.** First replace each size $s$ by
$T_\gamma(s)=1/3+\gamma(s-1/3)$ with $0<\gamma<1$ sufficiently small to lie strictly inside the required interval. Any pair still fits, no four items fit, and for triples the deviation of their sum from one is multiplied by $\gamma$. Thus the feasible subsets, the exactly full triples, and the optimum are unchanged. In BF only one- and two-item bins can receive another item. Every two-item bin is strictly fuller than every one-item bin; among bins of the same cardinality all load comparisons and ties are preserved. Induction now gives exactly the same BF placements, including any creation-order tie breaks.

For the second option, let $s_i'$ be the **contracted** sizes, with labels $1\le i\le n$. Take $\delta>0$ strictly below all positive gaps among their subset sums, all nonzero distances from those sums to one, and all margins above the required open lower endpoint. Ignore empty collections of constraints. Replace $s_i'$ by $s_i'-\delta\,2^{-i}$. The total downward perturbation is less than $\delta$. No ordering between formerly unequal subset sums is reversed; all formerly equal sums of distinct subsets become different by uniqueness of finite binary expansions. Exactly full subsets become feasible with slack, and no infeasible subset becomes feasible.

A subtlety is that breaking a tie may change BF bin identities. Compare the unperturbed contracted process with the perturbed one, projecting the latter's bins to their loads **measured in the contracted sizes**. By induction the two multisets of projected loads agree. For the next arriving label, the feasibility of adding it to any bin agrees with the projected comparison to capacity. Every maximizer with the perturbed loads projects to a maximum feasible contracted load. If tied bins are chosen differently, in either multiset one copy of precisely the same load is replaced by that load plus the contracted size. Opening a bin likewise agrees. This proves the claim without requiring bin identities to agree. $\square$

In particular, for any prescribed positive sequence of widths $\varepsilon_n$, the supremum over lists in $(1/4,1/2]$ of length $n$ and any fixed feasible optimum is unchanged by requiring the shrinking interval and the generic no-tie condition. The same holds for the corresponding tail suprema. If all sizes are **exactly** $1/3$, BF is optimal; the equality of suprema is a statement about positive widths, not width zero.

## 3. Zero-half witness and exact check

Use the same $U_i,V_i$ as in the [main proof, §2](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7381-best-fit/research/tcs-7381-best-fit/paper.en.md), now with $k=768$, $z=0$ and $p=1/2304$. For each $i$ take $2n/2304$ copies of $U_i$ and $n/2304$ copies of $V_i$. There is no $Z$. Pack $(U_i,U_i,V_i)$ to see that $\operatorname{OPT}=n/3$. No bin can hold four items. Keep the zero-probability symbol $V_0=Z$ as a dummy in the recurrences; testing the extra unreachable states is harmless. The table and Lemma 2 in the main note still apply. In particular $C_t=(t-1)/2304<1$ even when it is zero.

Use $A=2/5$, $S=10^{12}$, $D=2304$ and $\lambda=388376666667/S$. The checker tests exactly (3)–(8) of the main proof, with only the above constants and target changed. The hypergeometric argument gives the asserted expected count for this uncontracted list; $3\lambda=1.165130000001$.

To produce the two lists in Theorem S, take $\gamma=2^{-n}$. The uncontracted sizes have denominator dividing $Q_0=240\cdot3^{767}$, so the contracted sizes have denominator dividing $Q=2^n Q_0$. For the second list take $\delta=1/(2Q)$ in the lemma. This is less than a grid step and leaves every item strictly in the claimed interval, since $|s-1/3|\le 1/30$ before contraction and the extra perturbation is at most $2^{-n}/(4Q_0)$. All sizes are rational, with a common denominator dividing $2^{2n+1} Q_0$. Both transformations preserve the count for every permutation. This proves Theorem S.

## 4. Reproduction

Use the files in this directory, Python 3 (standard library), and GCC or Clang with C++17 signed `__int128` support.

```sh
python3 expand.py samples.txt > strict-full.txt
sha256sum samples.txt strict-full.txt
g++ -std=c++17 -O2 -Wall -Wextra verify_strict.cpp -o verify_strict
./verify_strict strict-full.txt
```

Expected output:

```text
b6461e864981689762a4845e6b352a9d2d1b22c5cd15445d888e9c4e8c227342  samples.txt
775697afd4e59436970a1d229d7d499e213f8c971f05351a5d6dc61590a8d9b3  strict-full.txt
PASS K=768, target=116513/100000
lambda=388376666667/1000000000000, masks=295297, directly computed states=378374914, implicit states=43524514112
minimum a-state slack=11672623870/2304000000000000
largest tested gradient=921212677124352/2304000000000000 <= 921600000000000/2304000000000000
```

Here $100D^2S<6\cdot10^{20}$; the [main arithmetic audit](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7381-best-fit/research/tcs-7381-best-fit/verification.md) therefore applies with room to spare. All counters fit signed 64 bits. The implicit-state count includes the dummy symbol. As in the main note, those states are covered by induction, not enumerated.

**What compression does.** The 42,918 integers in [samples.txt](samples.txt) define a full witness of 295,296 integers. Keep every singleton entry. For a pair row $\{x,h\}$, $1\le x<h$, begin at $x=1$ and take
$d=\min(\max(1,\lfloor x/8\rfloor),\lfloor(h-1-x)/6\rfloor)$.
If $d=0$ keep the remainder verbatim. Otherwise retain the seven entries at $x,x+d,\ldots,x+6d$. Fill their block by degree-at-most-six interpolation at integer points, rounding to nearest with ties toward $+\infty$. Advance to $x+6d$, sharing that endpoint. [expand.py](expand.py) implements this with **integer arithmetic** using common denominator $6!\,d^6$. Interpolation is only a way of specifying a candidate. The reconstructed numbers themselves pass all the inequalities; the argument assumes no smoothness or interpolation error bound.

For optional discovery, build [the parent search tool](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/tcs-7381-best-fit/research/tcs-7381-best-fit/verification.md) and run `python3 search.py 768 0 0.4 candidate-768.txt` there. Copy this supplement’s `expand.py` into that working directory and run `python3 expand.py --pack candidate-768.txt > alternative-samples.txt` to sample the grid. Recheck any resulting witness after decoding; the floating-point search is not part of the proof.
