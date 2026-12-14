# A sign-entropy bound for the ten-vertex case of Erdős Problem 614

**AI-generated research note · 14 December 2026 · partial result, not peer reviewed**

[中文稿](paper.zh-CN.md) · [Scope and review notes](REVIEW.md) · [Optional finite audit](verify.py)

## 1. Result and scope

Let $f(n,k)$ be the fewest edges of an $n$-vertex simple graph in which every set of $k+2$ vertices induces maximum degree at least $k$ [1,2]. Write

$$
M_m(n)=\binom n2-f(n,m-2).
$$

In the complement, a forbidden $m$-set is a vertex set in which every vertex has at least two neighbours within the set. Call this a **supported** $m$-set. Thus $M_m(n)$ maximizes the edge count over graphs without such a set. Extra edges never destroy support.

**Theorem.** As $n\to\infty$,

$$
M_{10}(n)\le \frac{(1+2^{-1/8})^{1/5}}{2}\,n^{6/5}+O(n).
\tag{1}
$$

Equivalently, this gives a lower bound on $f(n,8)$ by subtraction from $\binom n2$. The coefficient in (1) is approximately $0.56950116$, below $2^{1/5}/2\approx0.57434918$ obtained by specializing Koch's Theorem 1 [4]. Shmalo [3] gives a limsup lower bound of $1/2$ from polarity graphs and asks if it is sharp. This uses the polarity quotient, not the ordinary bipartite incidence graph of a generalized hexagon; the latter gives only $2^{-6/5}$ after normalization. We do not settle that question or the general determination of $f$.

The argument uses the path predictions of [4, §2.1], proved here in the required special case. The additional idea is that high multiplicity forces successive predictions to alternate. The two ends of a walk cannot then behave like independent uniform vertices. We quantify this obstruction by comparing the entropy of the walk with that of its endpoints.

## 2. Short-cycle removal

Let $H$ be an $n$-vertex graph with no supported ten-set. We can remove $O(n)$ edges to obtain girth at least six. Each deletion preserves the hypothesis.

**Triangles.** Take a maximal vertex-disjoint packing of triangles. If it has at most three members, delete the edges incident to their at most nine vertices. Otherwise, any vertex $v$ has neighbours in at most one packed triangle not containing $v$: two such triangles, a third packed triangle avoiding $v$ and the first two, and $v$ would support ten vertices. Thus $v$ has at most five neighbours in the union of the packing, including at most two in its own triangle. Delete all edges incident to that union, at a cost of at most $5n$.

**Four-cycles.** Take a maximal edge-disjoint packing of four-cycles and let $J$ be their edge union. Any two distinct vertices lie together in at most four packed cycles. At most one uses their joining edge, while four using them as opposite vertices would give eight distinct common neighbours by edge-disjointness. These ten vertices would be supported.

If a subgraph of $J$ had minimum degree at least $58$, take a simple three-edge path $xuvy$ in it. Each endpoint belongs to at least $29$ packed cycles in $J$. Choose one through $x$ avoiding $u,v,y$, which exclude at most $12$ choices. Then choose one through $y$ avoiding $x,u,v$ and all four vertices of the first cycle, excluding at most $28$ choices. The cycles together with $u,v$ support ten vertices, a contradiction. Every nonempty subgraph of $J$ thus has a vertex of degree at most $57$; successively deleting such vertices shows $e(J)\le57n$. Delete $E(J)$, hitting every four-cycle by maximality.

**Five-cycles.** Two vertex-disjoint five-cycles are impossible. If there is one, delete its incident edges at a cost of at most $5n$. This finishes the reduction.

Denote the cleaned graph by $G$ and its average degree by $d$. It has no ten-cycle. We use only these two properties from now on: girth at least six and no ten-cycle. We may suppose $d$ is larger than any fixed absolute threshold needed below; otherwise (1) is immediate. Isolated vertices are allowed.

## 3. A prediction on each short path

A path has no repeated vertices, and length counts edges. For any ordered endpoints, two distinct five-edge paths which meet internally must have the same first edge or the same last edge. Indeed, a shared internal vertex at positions $i,j$ separates their prefixes and suffixes. If the prefixes differ, their union contains a cycle, so $i+j\ge6$. If the suffixes differ, $10-i-j\ge6$. Both cannot hold. Thus at least one of the two pieces is identical. Five-edge paths with disjoint interiors and the same ends would give a ten-cycle.

In consequence, in any nonempty family of five-edge paths with common ordered endpoints, there is a common first edge or a common last edge. If two first edges differ, that pair has a common last edge and every other member agrees with at least one of the two on the last edge.

For each oriented path $P$ of length one or three, consider all five-edge paths with the same ordered ends whose interior avoids $P$. Select a common first or last edge of this family as above. Record its side $L$ (first) or $R$ (last) and the edge itself. This is a **prediction** of a possible adjoining edge of $P$. For an empty family assign an arbitrary side but no predicted edge. Make each choice once up to reversal, reversing the side and keeping the edge when $P$ is reversed. For a nonsimple three-step walk assign an arbitrary side, antisymmetrically under reversal. This is possible because an odd-length walk in a loopless graph cannot equal its reverse.

An oriented five-step walk is **regular** if it is a path and none of its one- or three-edge subpaths correctly predicts an adjoining edge inside the walk. Explicitly, an $L$ prediction is tested only against the preceding edge, and an $R$ prediction only against the following edge, whenever these exist.

**Multiplicity lemma.** At most two regular paths have any given ordered pair of endpoints. If a regular path has a second such path, its three consecutive length-three windows contain a transition $LR$.

*Proof.* Two distinct regular paths with the same ends have a common first or last edge. In fact they differ on just one interval: the common-vertex argument above puts every shared interior vertex in the identical prefix or identical suffix. After stripping the maximal identical prefix and suffix, the differing pieces have disjoint interiors and equal length $j$. They make a $2j$-cycle, so $3\le j\le4$. At $j=3$ the central edge of either piece has a five-edge completion around the six-cycle. Its prediction is correct on one of its two neighbouring edges, contradicting regularity.

Suppose the first four edges differ. Write the paths as
$x_0x_1x_2x_3x_4x_5$ and $x_0y_1y_2y_3x_4x_5$. The eight-cycle supplies a completion of $x_0x_1x_2x_3$ via $y_1,y_2,y_3,x_4$. An $R$ prediction would correctly give $x_3x_4$, so its side is $L$ and it predicts $x_0y_1$. Likewise the window $x_1x_2x_3x_4$ must have side $R$ and predict $y_3x_4$, since the other side would correctly give $x_0x_1$. The vertices $y_1,y_3$ determine $y_2$ uniquely by the absence of four-cycles. If the last four edges differ, the last two windows instead have sides $L,R$, with the same uniqueness argument. The two alternatives require opposite signs on the middle window, so at most one alternative exists. $\square$

## 4. The sign obstruction

Use a stationary simple random walk $(X_i)$ on $G$, with the portion $-3\le i\le8$ sufficient. Its stationary law is $\pi(v)=d_v/(nd)$, where $d_v$ is the degree of $v$. The walk is reversible, even if $G$ is disconnected. Write $S_i$ for the side on $(X_i,\ldots,X_{i+3})$, and put

$$
r=\Pr(S_0=S_1),\qquad
A=\{(X_0,\ldots,X_5)\text{ is regular}\},\qquad p=\Pr(A).
$$

A backtrack at a given internal position has probability $\mathbb E_\pi(1/d_v)\le1/d$, with isolates omitted. A nonsimple five-step walk must backtrack since the girth is at least six. For each fixed subpath position a right prediction is correct with probability at most $1/d$ by conditioning on the window, and the same bound holds for a left prediction by reversal. There are four possible backtracks and at most $2(5+3)$ directional tests, so

$$
p\ge 1-20/d.
\tag{2}
$$

By stationarity $\Pr(LR)=\Pr(RL)=(1-r)/2$ on adjacent windows. The multiplicity lemma and a union bound over the two transitions yield

$$
\Pr(A\text{ and the endpoints admit two regular paths})\le1-r.
\tag{3}
$$

Now read a three-step sign **outward** at each endpoint: at $X_0$ read the walk towards $X_{-3}$, and at $X_5$ towards $X_8$. Only the first sign is reversed, so the pair is $(\operatorname{flip}(S_{-3}),S_5)$. Let $B$ mean equality of this pair. Eight sign changes from index $-3$ to index $5$ would give $S_{-3}=S_5$ and hence exclude $B$. Thus

$$
\Pr(B\mid A)\le8r/p.
\tag{4}
$$

Given the endpoints and $A$, the two outward walks are independent fresh three-step walks from their respective endpoints. This follows by the Markov property and reversibility, since $A$ uses only the central segment.

## 5. Entropy accounting

All logarithms are natural. Write $\mathsf H$ for Shannon entropy and $D$ for relative entropy. Let $\mu$ be the law of $(X_0,X_5)$ given $A$, and let $U$ be uniform on the $n$ vertices. We condition on regularity throughout to avoid an exceptional-set loss of order $(\log n)/d$.

Every regular path $x_0\ldots x_5$ has conditional probability

$$
\frac{1}{pnd}\prod_{i=1}^{4}\frac1{d_{x_i}} .
$$

At each internal position $i$ let $a_v=d_v\Pr(A\mid X_i=v)$ for positive degrees, and zero otherwise. Then $\sum_v a_v=pnd$, and $\Pr(X_i=v\mid A)=a_v/(pnd)$. Using $a_v\le d_v$ and convexity of $x\log x$ with $0\log0=0$ gives

$$
\mathbb E[\log d_{X_i}\mid A]
\ge \frac{\sum_v a_v\log a_v}{pnd}\ge\log(pd).
$$

Hence the entropy of the entire path under $A$ is at least $\log n+5\log(pd)$. Given the endpoints its remaining entropy is at most $(1-r)\log 2/p$ by (3), since a singleton contributes zero and a doubleton at most $\log 2$. The chain rule gives

$$
D(\mu\|U\otimes U)=2\log n-\mathsf H(\mu)
\le \log\frac{n}{(pd)^5}+\frac{1-r}{p}\log2.
\tag{5}
$$

For the reverse bound, compare $\mu$ to two independent uniform roots. Under both laws use the same conditional experiment to generate the two outward signs, assigning any fixed sign law to isolated roots. Under uniform roots the signs are independent and identically distributed, so the reference probability of $B$ is $b^2+(1-b)^2\ge1/2$ for some $b\in[0,1]$.

Appending the same conditional experiment leaves relative entropy unchanged. For any $\beta>0$, tilt the reference law by the factor $\exp(-\beta\mathbf 1_B)$ and normalize it. Nonnegativity of relative entropy with respect to this tilted law, followed by (4), yields

$$
D(\mu\|U\otimes U)
\ge -\beta\Pr(B\mid A)-\log\mathbb E_{\rm ref}e^{-\beta\mathbf 1_B}
\ge -8\beta r/p-\log\frac{1+e^{-\beta}}2 .
\tag{6}
$$

Set $\beta=(\log2)/8$. Combining (5) and (6) cancels $r$ exactly and gives

$$
(pd)^5\le n\,(1+2^{-1/8})\,2^{1/p-1}.
$$

By (2), $p=1-O(1/d)$, so this implies $d\le (1+2^{-1/8})^{1/5}n^{1/5}+O(1)$: equivalently $d\,p\,2^{-(1/p-1)/5}=d-O(1)$. Multiplying by $n/2$ and restoring the $O(n)$ deleted edges proves (1). $\square$

## References and comparison

1. T. F. Bloom, [Erdős Problem 614](https://www.erdosproblems.com/614); see also the [community status table](https://github.com/teorth/erdosproblems#table).
2. [A problem on sparse induced subgraphs](https://mathweb.ucsd.edu/~erdosproblems/erdos/newproblems/SparseInducedSubgraphs.html), UCSD Erdős problem archive; credits R. Faudree, C. C. Rousseau and R. H. Schelp, *Problems in graph theory from Memphis*.
3. Y. Shmalo, [Erdős Problem 614 for fixed k: orders of growth, the case k=5, and small values](https://doi.org/10.5281/zenodo.25072443), 10 December 2026, §§3 and 8; [source](https://github.com/yspennstate/erdos614/blob/a122a23fdf0e7046beb768b16292589263094e1e/erdos614.tex).
4. B. L. Koch, [Subgraphs of minimum degree two and Erdős problem 614](https://zenodo.org/records/25134963/files/Subgraphs_Erdos_614_v4.pdf), version 4.0, 12 December 2026, Theorem 1 and §2.1, especially Lemma 8.

The comparison is to these specific preprints. No claim of priority is made. The proof of the upper bound does not rely on the correctness of their arguments.
