# Scope and audit / 适用范围与核查

**AI-generated, not peer-reviewed.** This note proves a conditional family-size theorem. It does not prove that every extremal family has a common point or settle the unrestricted finite range of Erdős 272.

**AI 生成，未经同行评审。** 本文证明的是带条件的集合族大小上界，不证明所有极值族都有公共点，也没有解决第 272 题剩余的全部有限阶数。

## Sources and separation from prior work

- [Original problem](https://www.erdosproblems.com/272); the [community status data](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) listed it as open. The English and Chinese papers paraphrase the problem, not a claim that the status label is always up to date.
- [Yang, arXiv:2607.23004](https://arxiv.org/abs/2607.23004) §§3–5 supplies the centered counting framework, the private-pair idea and the exact starred bound; §7 contains structural reductions. These are not claimed as our discoveries.
- [Albayrak, v4.1, 12 Dec 2026](https://aixiv.online/pdf/2612.04041) studies the two endpoint-avoider cores and proves a rank bound in the case of intersections of size at most five. The claimed finite coverage through 15 comes from Yang and Albayrak's earlier paper, not from the auxiliary checks here. Other work cited there gives a near-star estimate for one avoider. The interval-core theorem here allows many avoiders, both endpoint-avoider cores empty, long intersections and irregular members.
- [Li Xiang, revision c9191399940f0fd6fc38039ff8ee2496eb8a9b3e](https://github.com/lixiang90/Erdos272/tree/c9191399940f0fd6fc38039ff8ee2496eb8a9b3e) states the exact unrestricted value for $N\ge736$. The [public declarations](https://github.com/lixiang90/Erdos272/blob/c9191399940f0fd6fc38039ff8ee2496eb8a9b3e/formal/PublicResults.lean) explicitly give this hypothesis on 'upper_bound', 'exact_value' and 'paper_exact_value'. We inspected the declarations and paper source, not a rebuild of the Lean project. Thus the threshold 19,227 cited by an earlier paper is outdated. Based on these specific sources the finite target interval was 16–735 at the time of the check, 14 Dec 2026 UTC. Neither the references nor their repository dates certify absolute priority or novelty.
- The [OpenAI mathematics catalog](https://github.com/openai/math/blob/main/CONTENTS.md) was also checked for this problem; no relevant solution was identified. This was a targeted search, not a proof of absence.

The candidate contribution is the mixed-pair accounting for a one-sided interval core, the first-gap bound on its exceptional charges, and the rectangle estimate with those mixed pairs reserved. It is independent of the large-order machinery. A conclusion that follows trivially for $N\ge736$ from another result is not being counted as a new solution of those orders.

## A scope witness

Take $N=25$, $c=3$, $I=[6,15]$. Use all 33 intervals $[i,j]$ with $4\le i\le6$ and $15\le j\le25$, replacing $[6,15]$ by $\{1\}\cup[6,15]$. These are the avoiders. Add all pairs and triples through $3$ that meet $I$. This is a legal family of 228 sets. The avoiders intersect in $I$ and include a non-AP. Distinct avoiders meet in intervals, and the added sets meet them in one or two points. Both endpoint-avoider cores are empty: there are two pairs through $3$ meeting only at $3$, and an avoider of $3$ missing the corresponding endpoint. The family also has intersections of size at least 10. Any maximal extension stays in this regime because the pairs through $3$ and each point of $I$ force the avoider core to contain $I$; old avoiders force it to be no larger. The initial theorem bounds any such extension by 303, compared with $B(25)=307$. This is a witness to the scope of the hypothesis, not an extremal example or proof that the upper bound is sharp.

## Reproducibility

Run **python3 verify.py** with standard Python 3, no packages or network. Compare with **verification.txt**. The proof uses only the first two finite loops: 4,656 ordinary and 1,023 reserved rectangles, all integer comparisons. All other tests are sanity checks, not substitutes for the arguments for arbitrary order. The direct-count auxiliary test starts at $T\ge2$, as required for the reserved formula: at $H=T=1$ the pair $(1,2)$ is good and should not be subtracted. That out-of-domain case was caught in an initial stress test and is excluded by the hypothesis $T\ge2P+3H,\ P+H\ge1$.

Audit points:

1. Shared fringe points, not arbitrary fringe points, have the segment property. If a member missing the center has a nonshared fringe point, it is paid for by a point, not an assumed interval boundary.
2. Moving the two coordinates of a blocked pair farther apart is allowed only among shared points. In the proof for a member missing the core, all its fringe points are shared because **every** mixed pair was shown private and blocked.
3. The prefix argument works because the hull with zero is contained between the three input points. Truncation therefore introduces no new failed hull test in this prefix.
4. A rectangle fills only the reaches actually attained on a fixed step. The extra opposite-sign bad pairs are charged to their own absent cells. Newly created same-sign supply would invalidate this argument if the reaches were artificially enlarged.
5. The indicator for a nonempty right fringe is essential in the final rounding argument at $a=1,b=0$.

## A separate obstruction to a rank shortcut

On $[7]$, take $P=[1,7]$ and $Q=\{1,3,5,7\}$. For each take the four sets obtained by optionally deleting either endpoint, and add $[1,4]$ and $[4,7]$. These ten APs intersect pairwise but have no common point; their largest intersection has size six. Against the empty-set and pair columns the vectors
$$
 e_X-e_{X\setminus\{1\}}-e_{X\setminus\{7\}}+e_{X\setminus\{1,7\}},
 \quad X=P,Q
$$
each give the unit column at $\{1,7\}$, hence their difference is a nonzero row dependence. Thus the row-independence assertion for maximum intersection five cannot simply be extended to six. This does **not** disprove the cardinality bound.

## 中文核查摘要

现有结果中的有中心计数与私有对方法来自 Yang。Albayrak 的端点分类与最大交集不超过五的秩定理并不覆盖上述 $N=25$ 的例子。Li Xiang 的公开 Lean 声明在所核查版本中明确写有 $736\le N$；这里只核对声明与论文，并未重编译。根据上述来源，需重点关注的是 $16\le N\le735$。本文没有把这整个区间都解决。

例子中删去中心的 33 个成员有一个并非等差数列；两个端点各自的避开族都没有公共点，且存在长度至少 10 的交集。将该族扩充到任何极大族都不改变中心避开族的公共核，所得上界是 303，较 $B(25)=307$ 少 4。

复核只需运行 **python3 verify.py**。论文依赖前两组矩形整数计算，其余为辅助核查。最后的七点反例只说明一种秩证明不能直接推广到最大交集为六，不是否定原猜想。
