# Verification and scope · 核验说明

This is a technical review checklist, not a claim of external peer review.

## 1. Proof-sensitive points

| Point | Resolution |
| --- | --- |
| Ring and characteristic | The proof works in any length-$k$ quotient of a compact DVR. No division by 2 or coefficient-field section is used. A representative system for digits suffices. |
| Zero and units | Zero has length $\lambda=0$ and chosen lift $\pi^k$. Units have $\lambda=k$. After multiplying the auxiliary coordinate by the inverse of the unit part, the required precision is $\lambda_i+\lambda_j$, valid even when it exceeds $k$. |
| Clipping | For equal zero-run cap $a$, the tested depth is at most $a+\min(\lambda_i,\lambda_j)$. For unequal caps, the shorter zero run already decides the common prefix. For $\lambda=0$, $a<k$ the first nonzero digit is discarded, so its multiplicity must be counted. |
| Boundary convention | The connection matrix has independent, distinct boundary labels. No real edge is repeated at gluing. In a decomposition the bags need not be independent: each edge constraint is introduced once. Vertex weights are charged once, when forgotten. |
| Rank lower bound | Both probes are simple graphs with unrestricted internal colors. Products use fresh internal vertices. The interpolation indicators span the finite row space, and a square minor has determinant equal to a square times a product of positive diagonal entries at the chosen specialization. |
| Finite alphabets | Off the diagonal $Q=q$, root branching in layers $a<k$ is $Q-1$, elsewhere $Q$. Leaf values can collide. Conditional star moments separate them by the minimum leaf value. On the diagonal the smaller projective tree has capacities $q+1,q,\ldots,q$. |
| Complexity | A generic rank over a rational function field may exceed the rank after numerical substitution. The supplied code builds the symbolic tables and then evaluates. The polynomial-time statement assumes a bounded-width decomposition or elimination ordering and counts dependence on numeric $k$, not only on its bit length. |

## 2. Computations

[verify.py](verify.py) uses four checks with distinct starting representations.

1. **Images.** For each actual $x$, form every commutator output as $y$ varies, deduplicate the output vectors and tally the class sizes. The 258 graph/ring cases use 4,881,312 pairs, including all labelled simple graphs on at most four vertices over $\mathbb F_2$, $\mathbb F_3$, $\mathbb Z/4$. Smaller tests also use $\mathbb Z/9$, $\mathbb F_4$, and $\mathbb F_2[t]/(t^2)$. This tests different characteristics and an extension field. The standalone $P_4$ example repeats one of those cases.
2. **Profile oracle.** For each valuation profile compute the augmented maximum spanning tree independently, then expand its polynomial weight. Compare the entire sparse bivariate polynomial and its ordinary specialization, not only their values. There are 360 graph/level cases, with 160,490 profiles. A second elimination ordering on the small graphs checks reindexing after a forget. The tests also verify class mass and nonnegativity after shifting $q$ by one.
3. **Gluing minors.** Enumerate untrimmed words and all concrete boundary tuples directly. For each tuple, tabulate counts for leaves, common neighbors and stars. Group tuples only by their numerical probe responses, not by the proposed type formulas. Select independent products of probe responses over a prime field, and construct their actual gluing Gram matrix using the sum of raw tuple weights. A nonsingular minor modulo $1\,000\,000\,007$ proves its integer determinant is nonzero. The matching upper bound comes from the proof. In particular:
   * $k=2,b=2$: ranks $14$ at $(q,Q)=(2,2)$, $41$ at $(4,2)$ and $42$ at $(2,4)$.
   * $k=1,b=4,q=Q=2$: rank $51$, not the uncapped ordinary value $52$.
   * $k=3,b=1,q=2,Q=4$: rank $10$ despite leaf-value collisions.
4. **Scale check.** For the 30-vertex path at $k=3$, compute both symbolic class tables and separately count consecutive compatible pairs of coordinates in $(\mathbb Z/8)^2$ by a 64-state transfer. Since $m=n-1$, divide the latter count by 8. The common answer at $q=2$ is $878258190380540742328346708824555520$. The refined symbolic polynomial has 2,354 nonzero terms.

The type generator and the generating-series recurrence are also compared for $0\le b\le4$, $0\le k\le2$. Finite differences for $1\le b\le7$ check the stated degrees and nonnegative binomial-basis coefficients on a finite range. No experimental verification replaces the proofs.

## 3. What is and is not claimed

The result addresses finite-level aggregation and the dimension required by bilinear gluing representations. It does not claim that all existing algorithms explicitly enumerate every profile, that the stated arithmetic cost is optimal, or that one finite table sums all levels. The unrefined first-layer homomorphism viewpoint, general connection-rank theory and the profile forest formula are credited in §9. Prior-art searches are not a guarantee of priority. The finite-alphabet corollary concerns integer $Q\ge2$; no classification of all complex substitutions is made here.

## 中文核验摘要

- 零坐标的长度为零；单位坐标的长度为 $k$。数位模型只使用同余等价关系，不要求剩余特征为奇数，也不把混合特征环误作向量空间。
- 连接矩阵拼接的是边界为独立集的简单图。树分解中的袋本身不必是独立集；每条边只检验一次，每个顶点只在遗忘时计权。满秩见证不需要给内部顶点预设颜色。
- 核验包含 258 个直接求交换子像的图与环组合、360 个独立符号 Kruskal 比对、9 组实际拼接子式，以及长度为 30 个顶点的路径上的独立双坐标递推。模素数的非零子式给出有理秩下界，一般上界依赖论文中的证明。
- 有限字母表容量会降低某些数值秩。特别地，$Q=q$ 时要改用方向树，而非将 $Q=q$ 机械代入分层类型数量。参考实现先算一般符号表再代值。文中只讨论整数 $Q\ge2$ 的有限特化，不对全部复数特化作断言。
- 连接秩不是任意算法的时间下界。这里不声称解决所有层的有理生成函数、极点分类或文献优先权问题。
