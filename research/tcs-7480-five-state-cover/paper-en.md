# A five-state case of the Aldous–Fill stationary cover-time conjecture

**AI-generated research draft · 14 December 2026 · Computer-assisted proof · Not peer reviewed**

[中文版](paper-zh.md) · [Integer verifier](verify.cpp) · [Independent checks](crosscheck.py) · [Scope and reproduction](README.md)

## Abstract

For an irreducible reversible discrete-time Markov chain on five states, started in stationarity, we obtain the sharp lower bound $25/3$ on the expected number of transitions needed to visit every state. Equality requires simple random walk on the loopless complete graph. The argument replaces the ten two-target hitting times in inclusion-exclusion by trial energies, leaving a homogeneous quintic in the edge conductances. A standalone integer computation certifies its sign. A quantitative third-discovery inequality handles the possibility of nonuniform holding. This treats **order five only** of TCS-7480; the general conjecture and a Lean formalization are not supplied.

## 1. Statement and context

Let $X_0$ count as visited and write
$$
C=\min\{t\ge 0:\{X_0,\ldots,X_t\}=V\}.
$$
Aldous and Fill [1, Open Problem 6.30] ask if $\mathbb E_\pi C\ge(n-1)H_{n-1}$ for every finite irreducible reversible chain, where $\pi$ is stationary and $H_k=\sum_{r=1}^k1/r$. Shmalo [2] treats three and four states, using ordered edge cones at order four and an occupation identity for holding. Goel [3, Theorem 1.4 and Problem 9.2] studies, among other regimes, third discovery and weighted cliques. Long [4] reports a local result near the uniform clique and a counterexample to a proposed elimination inequality. We do not assume that inequality or any of these preprints' theorems.

**Theorem 1 (computer-assisted).** Suppose $|V|=5$. Then
$$
\mathbb E_\pi C\ \ge\ B:=4H_4=25/3.
$$
Equality holds exactly when all off-diagonal transition probabilities are $1/4$ and the diagonal is zero. For a chain without holding, the proof gives the stronger estimate
$$
\mathbb E_\pi C\ \ge\ B+
\sum_i\pi_i\sum_{j\ne i}(p_{ij}-1/4)^2. \tag{1}
$$

We allow missing edges. For $i\ne j$ let $x_{ij}=x_{ji}\ge0$ be their conductances, with connected positive support, and put $d_i=\sum_{j\ne i}x_{ij}$, $T=\sum_i d_i$. Until Section 5 we take $p_{ij}=x_{ij}/d_i$, $p_{ii}=0$, and $\pi_i=d_i/T$. Connectivity makes the $d_i$ positive and all expectations below finite: there is a uniform positive probability to cover within a fixed finite number of steps from any starting vertex.

## 2. Third discovery with a variance term

Write $D_k$ for the first time at which $k$ distinct states have been visited. The following inequality works at any order $n\ge3$ without holding:
$$
\mathbb E_\pi D_3\ \ge\
2+\frac1{n-2}
+\sum_i\pi_i\sum_{j\ne i}\left(p_{ij}-\frac1{n-1}\right)^2. \tag{2}
$$

Indeed, the first unoriented edge $e=ij$ has law $q_e=2x_{ij}/T$ and its two orientations are equiprobable. On a positive edge put
$$
a=p_{ij},\quad b=p_{ji},\quad s=(a+b)/2,\quad r=ab/s=2x_{ij}/(d_i+d_j).
$$
Connectivity and $n\ge3$ give $ab<1$, $r<1$, and $s\ge r$. Conditional on the orientation $i\to j$, the mean number of subsequent steps confined to these two states before exiting is $b(1+a)/(1-ab)$ by summing alternating returns. Averaging the orientations,
$$
\mathbb E[D_3-2\mid e]=\frac{s+ab}{1-ab}
=s+\frac{sr(1+s)}{1-sr}
\ \ge\ s+\frac{r^2}{1-r}.
$$
Now $\sum_e q_e s_e=\sum_i\pi_i\sum_{j\ne i}p_{ij}^2$. Also Cauchy–Schwarz gives
$$
\sum_e q_e r_e
=\frac4T\sum_{i<j}\frac{x_{ij}^2}{d_i+d_j}
\ \ge\ \frac1{n-1},
$$
since $\sum_{i<j}(d_i+d_j)=(n-1)T$. Zero edges have weight zero. Jensen's inequality for the increasing convex function $r^2/(1-r)$ on $[0,1)$ and expansion of the square give (2).

## 3. Reducing order five to a quintic

For a nonempty target set $A$ let $h_A=\mathbb E_\pi\min\{t\ge0:X_t\in A\}$, abbreviating singleton and pair subscripts. Inclusion-exclusion for the unvisited states gives, at order five,
$$
\mathbb E_\pi C=\sum_i h_i-\sum_{i<j}h_{ij}+\mathbb E_\pi D_3+2. \tag{3}
$$
In fact, if $u$ states are unvisited at time $t$, the net contribution of targets of size at least three is $\binom u3-\binom u4$. This equals three when only one state has been seen, one when two have been seen, and zero otherwise. The one-state period lasts just one time unit.

Let $L=\operatorname{diag}(d)-X$ be the loopless weighted Laplacian, $X_{ij}=x_{ij}$ off the diagonal and $X_{ii}=0$. Write $L^+$ for the inverse on $\mathbf 1^\perp$ extended by zero and set $v_i=(L^+)^{1/2}e_i$, $m=\sum_i\pi_i v_i$. We use the variational formula
$$
\frac{h_A}{T}
=\min_{\substack{\operatorname{supp}(b)\subseteq A\\\mathbf1^\top b=1}}
\left\|m-\sum_i b_i v_i\right\|^2. \tag{4}
$$
The coefficients are real. To see (4), solve $z_A=0$ and $(Lz)_i=\pi_i$ off $A$; the grounded principal matrix is positive definite by connectedness. First-step equations give $Tz_i$ as the expected hitting time from $i$. The choice $b=\pi-Lz$ is feasible, with energy $z^\top Lz=\pi^\top z=h_A/T$. Every feasible variation $c$ has zero sum and support in $A$, so $c^\top L^+Lz=c^\top z=0$. This proves minimality.

Write $R_{ij}=\|v_i-v_j\|^2$. Applying (4) on a pair with trial coefficient $a_{ij}=1/2+\pi_i-\pi_j$ at $i$ and $a_{ji}=1-a_{ij}$ at $j$ yields
$$
h_{ij}\le a_{ij}h_i+a_{ji}h_j-T a_{ij}a_{ji}R_{ij}. \tag{5}
$$
The point of this trial is the cancellation $\sum_{j\ne i}a_{ij}=1+5\pi_i$. Since $\sum_i\pi_i h_i=T\sum_{i<j}\pi_i\pi_jR_{ij}$ by the variance identity, subtraction in (5) gives
$$
\sum_i h_i-\sum_{i<j}h_{ij}\ge
T\sum_{i<j}\bigl(1/4-\pi_i^2-\pi_j^2-3\pi_i\pi_j\bigr)R_{ij}. \tag{6}
$$

Let $\tau$ denote the weighted spanning-tree sum and $\tau_{ij}$ the weighted spanning two-forest sum with $i,j$ in different components. Each weight is the product of its edge conductances. Then $R_{ij}=\tau_{ij}/\tau$. Briefly, delete row and column $j$ of $L$. The diagonal entry $i$ of the inverse is the voltage at $i$ under unit current from $i$ to grounded $j$, hence $R_{ij}$. Cramer's rule expresses it as the determinant with $i,j$ removed divided by that with $j$ removed. Factoring $L$ through an oriented incidence matrix and using Cauchy–Binet, a minor with roots removed sums forests with exactly one root per component: cycles or rootless components force zero incidence determinant, and rooting each tree and eliminating nonroot leaves gives determinant of modulus one otherwise. In particular $\tau>0$ on connected support.

Define
$$
P(x)=\sum_{i<j}\left(T^2/4-d_i^2-d_j^2-3d_i d_j\right)\tau_{ij}-4T\tau. \tag{7}
$$
This is a degree-five polynomial in ten variables. The right side of (6) is $4+P(x)/(T\tau)$. The sign lemma below, (2) and (3) give (1), since $4+7/3+2=25/3$. This proof divides by $T\tau$ only for connected graphs.

## 4. Computer-assisted sign lemma

**Lemma 2.** $P(x)\ge0$ for all $x\in\mathbb R_{\ge0}^{10}$, even when the support is disconnected.

The accompanying **verify.cpp** is the finite part of the proof. It verifies a covering by cones on each of which all polarized entries are nonnegative. Here are the mathematical steps, including what its computation checks.

1. Number vertices $0,\ldots,4$ and edges in lexicographic order. Enumerate all edge subsets of size three and four, rejecting cycles. This gives 110 spanning two-forests and 125 trees. For each forest and each separated pair, expand the factor in (7) over **ordered** edges $a,b$, using $T^2/4=(\sum_e x_e)^2$. A tree contributes $-8$ times its monomial times each edge. If the resulting coefficient of $x^\alpha$ is $c_\alpha$, the symmetric five-linear form $F$ satisfying $F(x,x,x,x,x)=120P(x)$ takes value $c_\alpha\prod_e\alpha_e!$ on a tuple of coordinate rays with multiplicities $\alpha$. Only $\binom{14}5=2002$ sorted entries are needed.
2. For an edge order $p$ with $x_{p_1}\ge\cdots\ge x_{p_{10}}\ge0$, the ten generators are the prefix indicators $g_j=\sum_{i\le j} e_{p_i}$. Indeed the coefficients are $x_{p_j}-x_{p_{j+1}}$ with $x_{p_{11}}=0$. These closed cones include ties and zeros. Vertex relabeling preserves (7). Fixing the first edge to be $01$ leaves a stabilizer of size $2!\,3!=12$ acting freely on complete orders (fixing every edge fixes every vertex). Keeping the lexicographically least order in each orbit gives $9!/12=30{,}240$ cones.
3. At any cone, retain the tensor $F$ evaluated on its ten generators. If every entry is nonnegative then so is $P$ by multilinearity. Otherwise choose distinct indices $a,b$ from a negative entry. Replacing $g_a$ by $g_a+g_b$ in the first child and $g_b$ by that sum in the second covers the parent: compare the two old nonnegative coefficients and take their minimum as the coefficient of the sum. Every other generator stays fixed. An entry containing $k$ copies of the replaced ray becomes the sum over $j=0,\ldots,k$ of the parent entry with $j$ copies changed to the other ray, times $\binom kj$. The code chooses a pair heuristically, but checks both children. There is no inference from the heuristic.
4. All entries are signed 64-bit integers. Before polarization an absolute coefficient is at most $110\cdot10\cdot100\cdot4+125\cdot10\cdot8$ by direct counting. Polarization multiplies by at most 120. Thereafter the program enforces an absolute entry bound $10^{12}$ after each update; the sum of absolute multipliers is at most 32, so even intermediate sums fit. All guards are active independently of compiler assertions. Failure to certify, including a negative pure entry or a depth/node limit, aborts the run.

Run in the directory containing the source:

~~~sh
c++ -O3 -std=c++17 verify.cpp -o verify && ./verify
~~~

Observed output:

~~~text
trees=125 forests=110 entries=2002
orders=30240 direct=8662 nodes=537802 leaves=284021 depth=15 largest_abs_entry=3589920
PASS: P >= 0 on the nonnegative orthant.
~~~

Thus all leaf cones passed the coefficient check; this is an exact finite computation, not testing sampled conductances. The polynomial also vanishes at some disconnected inputs, so uniqueness will come from (1), not a strict sign assertion for $P$.

## 5. Arbitrary holding and equality

Let $s_i\ge0$ be holding masses, $S=\sum_i s_i$. Change the transition probabilities to $x_{ij}/(d_i+s_i)$ for $i\ne j$ and $s_i/(d_i+s_i)$ for $i=j$. This represents every reversible chain by taking $x_{ij}=\pi_i^{\,s} p^{\,s}_{ij}$ and $s_i=\pi_i^{\,s}p^{\,s}_{ii}$ for the desired stationary law and transition matrix. Use $A_s$ for its stationary mean cover time, $A_0$ for the loopless one and $c_i$ for the loopless mean from $i$.

For the loopless walk put
$$
K_{ij}=\frac1{d_j}\mathbb E_i\sum_{t=0}^{C-1}\mathbf1_{\{X_t=j\}}.
$$
Reversing every length-$t$ path with unvisited states shows $K_{ij}=K_{ji}$ by detailed balance. The entries are nonnegative and $K_{ii}\ge1/d_i$. Each pre-cover visit to $j$ costs on average $(d_j+s_j)/d_j$ steps after adding holding, and the new stationary masses are proportional to $d+s$. Therefore, as in [2, Proposition 3],
$$
(T+S)(A_s-B)=T(A_0-B)+\sum_i s_i(2c_i-B)+s^\top K s. \tag{8}
$$
In particular $s^\top K s\ge\sum_i s_i^2/d_i\ge S^2/T$.

If $A_0>B+1/36$, then $c_i\ge4$ for every $i$ and (8) is strictly greater than
$$
T/36-S/3+S^2/T=(S-T/6)^2/T\ge0.
$$

Suppose instead $A_0\le B+1/36$. For a singleton $i$, formula (4) and Cauchy–Schwarz, applied to $\pi-e_i$ and the test potential $e_i$, give
$$
A_0\ge h_i=T(\pi-e_i)^\top L^+(\pi-e_i)
\ \ge\ (1-\pi_i)^2/\pi_i.
$$
Consequently each $\pi_i>1/12$, since at $1/12$ the last expression equals $121/12>B+1/36$ and is decreasing on $(0,1]$. If any $p_{ij}>5/6$, its contribution to (1) exceeds
$$
(1/12)(5/6-1/4)^2=49/1728>1/36,
$$
a contradiction. From any starting point the probability of covering in exactly four steps is now at most $5/6$: at time three, either fewer than four vertices have been visited or just one specific vertex remains. Hence $c_i\ge4+1/6=B/2$ for every $i$. In (8) every term on the right is now nonnegative, and the quadratic term is positive when $S>0$.

This proves the bound with strict inequality for nonzero holding. Without holding, equality in (1)'s underlying bound $A_0\ge B$ forces all off-diagonal entries to be $1/4$. Conversely, for this chain the waiting time after $k$ states have been seen has mean $4/(5-k)$, for $1\le k\le4$. The sum is $25/3$. $\square$

## 6. Independent numerical cross-check (not part of the proof)

A separate Python program, **crosscheck.py**, solves the visited-set recurrence over rational numbers. For visited set $S$ and current state $i\in S$, it obtains the remaining mean cover times $u_i(S)$ by solving
$
L_{SS}u(S)=\left(d_i+s_i+\sum_{j\notin S} x_{ij} u_j(S\cup\{j\})\right)_{i\in S}
$
in decreasing order of visited sets, with $u(V)=0$. It compares the loopless result to the inclusion-exclusion and trial-energy expressions. It also checks holding examples directly, independently of the forest expansion. The 728 simple graphs are all connected labeled graphs on five vertices; 32 weighted cases are additional samples, not an exhaustive weighted search.

~~~text
simple_connected=728 equality_cases=1
weighted_connected=32 with_holding=760
PASS: rational finite examples only; run verify.cpp for the sign proof.
~~~

## Sources and scope

1. D. Aldous and J. A. Fill, [Reversible Markov Chains and Random Walks on Graphs, §6.6.4, Open Problem 6.30](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch6.S6.html).
2. Y. Shmalo, [The stationary cover time of reversible chains on three and four states](https://doi.org/10.5281/zenodo.24201019), November 2026.
3. D. Goel, [The Aldous–Fill (1994) Cover-Time Conjecture Holds Asymptotically for All Weighted Chains and Exactly for Trees, Cycles, and Unicyclic Graphs](https://hexagonmath.org/2612.00837v1), 8 December 2026.
4. C. D. Long, [A four-state counterexample to Goel’s Kron-gap conjecture and a strict local minimum for cover time](https://hexagonmath.org/2612.00978v1), 10 December 2026.
5. [TCS500](https://vaclavrozhon.github.io/TCS500/), problem TCS-7480.

This is an AI-generated research draft. The proof of the sign lemma depends on running the supplied program or independently verifying its conclusion. There is no claim of priority, independent peer review, a proof-assistant check, or resolution in arbitrary order.
