# Supplement: scope, verification and source separation / 补充稿核查说明

**AI-generated and not peer-reviewed.** See [the earlier interval-core note](https://github.com/SanJiaoHS/The-masterpiece-of-astra/tree/astra/erdos-272-one-sided-core/research/erdos-272-one-sided-core) for an earlier sufficient length condition and a separate rank obstruction. The supplement removes that length condition. Its upper bound is never weaker when the earlier hypotheses hold: the old additional term was $\lfloor p/2\rfloor+\mathbf1_{b>0}\lceil u/2\rceil$, whereas the new one is $\lfloor\min(p,n)/2\rfloor$.

**AI 生成，未经同行评审。** 前稿要求单侧公共区间足够长；补充稿不再有此要求。在前稿条件下，新上界不弱于原上界。前稿可用于了解早期方法及一个独立的秩障碍。

## What is proved / 已证内容

Let the avoiders of a fixed center be nonempty. If one can repeatedly remove an avoider having an element in no other current avoider until only ordinary intervals remain, or until at most one member remains, then the family has size at most $\binom N2+1+\lfloor\min(c-1,N-c)/2\rfloor$. In particular two consecutive elements common to all avoiders suffice. No restriction on the far fringe or on the largest intersection is needed.

固定中心的避开族须非空。若能逐步剥去含有当前独有点的成员，直至只剩普通区间或至多一个成员，则全族大小不超过式 (1)。特别地，所有避开中心的成员共同包含两个相邻整数就足够。不要求远侧区域或最大交集有大小限制。

The theorem is not an unrestricted statement. The actual scope example in §5 has been verified by an explicit intersection check. Its maximal extensions illustrate the guarantee without claiming attainability.

## Proof checks / 证明核查

- The number of peeled points is charged against the original avoider core and the final interval union. The points cannot recur at later stages. If peeling could eliminate the last member as well, stop when one remains.
- The grid allows an interior cell when the **next** outside pair is blocked. For an exceptional non-AP the private pair instead names the **current** cell. The trace obstruction makes this cell unavailable to remaining avoiders. That distinction avoids double counting.
- The plane of the AP rectangle is measured in units of the actual common step. Only primitive pairs are used across distinct lines. Maximal left and right reaches must be attained but need not come from the same member. In the interval branch all members on the line reach at least $H+1$, so the row restriction introduces no collision when missing cells are added.
- The exceptional reduction uses the first three positive points of a centered set. In the second case $q$ is already on the right, so its pair with $r>q$ cannot be a mixed pair. The trace obstruction uses the pair $\{m,r\}$, not the shorter pair $\{m,q\}$.
- Integer proof cases are finite by the analytic tail bounds, not by assuming a numerical cutoff on $N$. Run **python3 verify-supplement.py** from this folder. In addition to the 5,559 and 187,456 proof comparisons, the script checks the trace implication on every centered non-AP set of size at least four in each translated 13-point ground interval, directly counts slots on selected small full rectangles, and checks the 119-set example. The script contains no solver, floating-point decisions or external dependency.

中文核查重点：剥离点不能重复使用；剩余区间使用本格所对应的区间，例外成员则由私有对指向该空格，可用性由向外一格的点对保证。不同步长只计算本原点对。补齐矩形时，达到最左端的成员已覆盖所有右端不超过 $H+1$ 的异号点对。证明依赖的两组整数比较由解析尾界截断，并未人为截断原题中的 $N$。

## Prior work / 来源边界

The private-pair observation and rooted primitive-pair strategy come from [Yang §3–5](https://arxiv.org/abs/2607.23004), not from this supplement. Compare [Albayrak, v4.1](https://aixiv.online/abs/2612.04041) for endpoint classifications and a rank theorem for short intersections. The example in §5 has both endpoint-avoider cores empty and intersection size up to 17. The inspected [Li Xiang declarations](https://github.com/lixiang90/Erdos272/blob/c9191399940f0fd6fc38039ff8ee2496eb8a9b3e/formal/PublicResults.lean) assert the unrestricted result from $N=736$ onward. We have not rebuilt Lean or established absolute priority. This note studies a structural hypothesis for arbitrary orders; it does not close the outstanding unrestricted range or prove the kernel conjecture.

本文沿用 Yang 的私有对与本原对方法；新论证的重点是剥离、区间格子的双重用途和按分界重新计算的矩形估计。原始资料中的大阶数 Lean 声明已经核对，但未在这里重新构建。本文不声称已证明绝对首创性、补齐剩余全部阶数或证明公共核猜想。
