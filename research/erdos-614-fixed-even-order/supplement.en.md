# Directional predictions at every fixed even order

**AI-generated supplement · 14 December 2026 · partial result, not peer reviewed**

[中文稿](supplement.zh-CN.md) · [Ten-vertex proof](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/erdos-614-sign-entropy/research/erdos-614-sign-entropy/paper.en.md) · [Review notes](REVIEW.md) · [Optional finite audit](verify.py)

## Statement

Let $M_m(n)$ be the largest number of edges in a simple graph on $n$ vertices containing no $m$-vertex set in which each vertex has at least two neighbours within the set. We call such a set **supported**. This is the complement formulation of [Erdős Problem 614](https://mathweb.ucsd.edu/~erdosproblems/erdos/newproblems/SparseInducedSubgraphs.html): $M_m(n)=\binom n2-f(n,m-2)$.

**Theorem.** For every fixed integer $s\ge3$,

$$
M_{2s}(n)\ \le\ \frac{(1+2^{-1/(2s-2)})^{1/s}}{2}\,n^{1+1/s}+O_s(n).
\tag{G}
$$

This strictly reduces the coefficient $2^{1/s}/2$ in the **even-order part** of [Koch, Theorem 1, v4](https://zenodo.org/records/25134963/files/Subgraphs_Erdos_614_v4.pdf#page=1) for each fixed $s$. It is not a uniform-in-$s$ statement. It is also not always the strongest specialized estimate: for $s=3$, [Shmalo, §5](https://doi.org/10.5281/zenodo.25072443) gives leading coefficient $1/2$. No novelty or priority claim is made for any particular order. For $s=5$ this gives the ten-vertex bound in the accompanying note. The ingredients concerning short cycles and path predictions below are fixed-parameter versions of ideas in Koch, §§2–2.1; the proof is included to make all dependencies explicit.

## 1. Cleaning short cycles at fixed order

For each $r=3,\ldots,s$ in turn, suppose the current graph has girth at least $r$ and no supported set of order $2s$. We remove $O_s(n)$ edges to raise the girth by one.

Choose a maximal collection of edge-disjoint $r$-cycles. Let $J$ be their edge union. Two distinct packed cycles through $u$ can meet again only at a common antipode for even $r$. Indeed, their shorter arcs to a second common vertex form a closed trail of length at most $r$ and hence contain a cycle. Both arcs must have length exactly $r/2$, and the second common vertex is unique.

Set
$$
\ell=2s-2r+1,\qquad L=2s+3,\qquad D=6s+6 .
$$
Through each vertex group the packed cycles according to their antipode at that vertex; when $r$ is odd give each cycle a group of its own. At a vertex with at least $L$ groups (**free**), fix a family of $L$ representatives from different groups. They meet only at that vertex. At every other vertex (**restricted**), delete from $J$ its incident edges belonging to groups there of size less than $L$. Use the original groups throughout. This costs at most $2L^2 n$ edges. Denote the remaining graph by $J'$. At a restricted vertex $u$, each surviving incident edge belongs to a packed cycle in a group of at least $L$ members. Thus $r$ is even there; choosing this group gives a family of $L$ cycles through $u$ meeting pairwise exactly in $u$ and the same antipode. The cycles used as witnesses remain available in the original graph of this stage, regardless of the auxiliary deletion from $J$.

Suppose $J'$ has a subgraph of minimum degree at least $D$. We construct a simple path $x_0\ldots x_\ell$ within it. At $x_0$ fix the free family or, when restricted, use the group belonging to any surviving incident edge and denote its antipode by $a$. Choose the first $\ell-1$ edges greedily, avoiding repetitions and $a$ when present. The case $\ell=1$ requires no initial edge.

For the last step from $v=x_{\ell-1}$, forbid the set $F=\{x_0,\ldots,x_{\ell-1}\}$ together with $a$ if present. Also forbid any restricted candidate $u\notin F$ for which the packed cycle containing $vu$ has its antipode **to $u$** in $F$. This second rule excludes at most $|F|$ candidates: for fixed $z\in F$, the arc in that cycle from $v$ to $z$ avoiding $u$ has length $r/2-1$. It is unique by girth, since two different such arcs would yield a cycle of length at most $r-2$. This arc contains at least one edge, so identifies the packed cycle by edge-disjointness. In that cycle $z$ has only one antipode. Since $D>2(\ell+1)$ a permissible last vertex $x_\ell$ exists.

At $x_\ell$ take the free family or the family determined by the last edge. In the latter case its antipode $b$ is outside $F$. Choose a cycle from the first family avoiding the other $\ell$ vertices of the path and $b$ if present. Each forbidden vertex lies outside the fixed intersection of that family and therefore excludes at most one member. Then choose a cycle from the terminal family avoiding the first cycle and all path vertices except $x_\ell$. No vertex now forbidden is in the terminal family's fixed intersection, and at most $r+\ell<L$ choices are excluded. We obtain disjoint cycles joined by a path meeting them only at its ends. Their union is supported and has
$$
2r+(\ell-1)=2s
$$
vertices, a contradiction. Consequently $J'$ is $(D-1)$-degenerate and $e(J)\le(2L^2+D-1)n$. Delete $E(J)$ from the stage graph. Maximality ensures no $r$-cycle remains.

After these stages the cleaned graph $G$ has girth at least $s+1$ and no $2s$-cycle, the latter being a supported set. Write $d$ for its average degree; we can assume $d$ exceeds a sufficiently large constant depending on $s$.

## 2. Windows and multiplicity

Any two distinct length-$s$ paths with the same ordered endpoints must share an internal vertex, or they would make a $2s$-cycle. At a common vertex in positions $i,j$, differing prefixes imply $i+j\ge s+1$, and differing suffixes imply $2s-i-j\ge s+1$. Both are impossible together. Each common vertex thus belongs to the identical prefix or identical suffix. Any nonempty family of such paths shares a first or last edge: two different first edges force a common last edge, and every other path must share that last edge with at least one of those two paths.

For every integer $j$ with $\lceil(s+1)/2\rceil\le j\le s-1$, put $q_j=2j-s$. On each oriented $q_j$-edge path, consider completions by $s$-edge paths with the same ordered ends and disjoint interior. Predict their common first or last edge and record its side $L$ or $R$. An empty completion family has an arbitrary side but no prediction. Respect reversal on paths. Call an $s$-step walk regular if it is simple and no one of these predictions is correct on its corresponding adjoining edge inside the walk.

Given two distinct regular paths with common ordered ends, remove their maximal identical prefix and suffix. Their disjoint differing intervals have the same length $j$, with $\lceil(s+1)/2\rceil\le j\le s-1$, and form a $2j$-cycle. If $j\le s-2$ then $1\le q_j\le j-2$. A $q_j$-window strictly inside the differing interval has both neighbouring edges there. The remaining $2j-q_j=s$ edges of the cycle give a completion, forcing a correct prediction. This contradicts regularity.

Thus $j=s-1$. There are three windows of length $s-2$, starting at positions $0,1,2$. If the differing interval is the first $s-1$ edges, the first two windows must point $L,R$: otherwise the completion via the cycle predicts an edge of the original differing interval correctly. The two outward predictions fix the first and last edges of the alternate interval. Two distinct regular alternatives of this type would therefore agree on both those edges as well as the common final edge, forcing their disagreement to be shorter than $s-1$, already excluded. The last $s-1$ edges case instead requires the final two windows to point $L,R$ and has the same uniqueness property. The middle sign distinguishes the two cases. Thus at most two regular paths join the ordered endpoints, and whenever there are two, the signs contain $LR$.

## 3. Entropy and the parity of the two exterior signs

Run a stationary simple random walk $(X_i)$ on $G$ with law $\pi(v)=d_v/(nd)$, where $d_v$ is the vertex degree. Write $S_i$ for the sign on the $s-2$ step window starting at $i$. On nonsimple windows use independent fair signs at each index, independent of the walk. These are needed only to define a stationary sign process; regular windows are simple. Put $r_*=\Pr(S_0=S_1)$, let $A$ be regularity of the central $s$-step walk from $X_0$ to $X_s$, and put $p=\Pr(A)$.

A nonsimple $s$-step walk must backtrack. Each fixed backtrack or correct one-sided prediction has probability at most $\mathbb E_\pi(1/d_v)\le1/d$, using reversibility for the left side. Thus $p\ge1-O_s(1/d)$. Stationarity gives $\Pr(LR)=\Pr(RL)=(1-r_*)/2$. By the two possible locations of $LR$, the unconditioned probability of a regular path with a second regular alternative is at most $1-r_*$.

Read the left exterior sign as $\operatorname{flip}(S_{-(s-2)})$ and the right one as $S_s$. Conditional on $A$ and the endpoints, these signs are independent with the laws of fresh $s-2$ step signs from their respective roots. On simple windows this uses reversal; on nonsimple windows a flipped fair coin is still fair. This convention also works when $s-2$ is even and a nonsimple walk could be its own reverse. The two exterior windows are separated by $h=2s-2$ index steps, **even for every $s$**. If the outward signs are equal (event $B$), at least one of the $h$ adjacent pairs has failed to alternate. Consequently $\Pr(B\mid A)\le h r_*/p$.

For completeness let $\mu$ be the conditioned endpoints law, $U$ uniform on the $n$ vertices, and use natural logarithms. The conditional probability of a regular path $x_0\ldots x_s$ is $(pnd)^{-1}\prod_{i=1}^{s-1}d_{x_i}^{-1}$. At each internal position put $a_v=d_v\Pr(A\mid X_i=v)$, zero at isolates. Then $\sum_v a_v=pnd$, and Jensen's inequality for $x\log x$ gives
$$
\mathbb E[\log d_{X_i}\mid A]\ge\frac{\sum_v a_v\log a_v}{pnd}\ge\log(pd).
$$
The conditioned path entropy is at least $\log n+s\log(pd)$. Its conditional entropy given the endpoints is at most $(1-r_*)\log2/p$. Hence
$$
D(\mu\|U\otimes U)\le \log\frac{n}{(pd)^s}+\frac{1-r_*}{p}\log2 .
$$

Compare with two independent uniform roots using the same outgoing sign experiment, with a fixed fallback sign law at isolates. Under this reference distribution the signs are independent and identically distributed, so $\Pr_{\rm ref}(B)\ge1/2$. The common conditional sign experiment leaves relative entropy unchanged. Tilting the reference law by $\exp(-\beta\mathbf1_B)$, normalizing and using nonnegativity of relative entropy gives
$$
D(\mu\|U\otimes U)
\ge-\beta\Pr(B\mid A)-\log \mathbb E_{\rm ref}e^{-\beta\mathbf1_B}
\ge-\beta h r_*/p-\log\frac{1+e^{-\beta}}{2}.
$$
With $\beta=(\log2)/h$ the sign terms cancel. We conclude
$$
(pd)^s\le n(1+2^{-1/h})\,2^{1/p-1}.
$$
Since $p=1-O_s(1/d)$, the left side after taking $s$th roots and absorbing $2^{1/p-1}$ gives $d-O_s(1)$. Multiplying the resulting degree bound by $n/2$ and restoring the $O_s(n)$ removed edges proves (G). $\square$
