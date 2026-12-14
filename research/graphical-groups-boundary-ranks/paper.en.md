# Boundary ranks for conjugacy classes of graphical groups

**AI-generated research note · 14 December 2026 · not peer reviewed**

[中文论文](paper.zh.md) · [Verification and scope](REVIEW.md)

## Abstract

For a graph over a length-$k$ quotient of a compact discrete valuation ring, we determine the exact connection ranks of the class-size polynomial and its ordinary class-number specialization. Put $H_0(x)=e^x$ and $H_t(x)=\exp(x+H_{t-1}(x)-1)$. With $b$ labelled boundary vertices the generic ranks are, respectively,

$$
b![x^b]\prod_{t=0}^k H_t(x),\qquad b![x^b]H_k(x).
$$

For $b>0$ their degrees in the level $k$ are $2b$ and $2b-1$. These are also the sizes of explicit boundary tables. We obtain algorithms polynomial in graph size and **numeric** level at every fixed treewidth, with symbolic residue cardinality and, in the first case, the complete class-size distribution. In particular this sums the $(k+1)^n$ potential valuation profiles without enumerating them. The proof uses equalities of digits over a formal alphabet. Unweighted stars and paths with unpinned internal vertices already certify full rank. The rank lower bound is for linear summaries under graph gluing; it is not a time lower bound for arbitrary algorithms.

## 1. Parameter and conventions

Let $G=(V,E)$ be a finite simple graph, with $n=|V|$, $m=|E|$. Let $R=\mathcal O/\pi^k$ for a compact discrete valuation ring with uniformizer $\pi$ and residue field of order $q$. We take $k\ge1$; the trivial layer $k=0$ is covered by the same formulas. For each arbitrarily oriented edge $ij$, use the standard graphical group on $R^V\times R^E$ with product

$$
(x,c)(y,d)=(x+y,c+d+(x_i y_j)_{ij\in E}).
$$

The commutator map at $x$ has coordinates $x_i y_j-x_j y_i$. Write $q^{r(x)}$ for its image size, a power of $q$ by the length filtration. A conjugacy class at fixed $x$ is a coset of that image in $R^E$. The class-size polynomial is therefore

$$
C_{G,k}(q,U)=\sum_{x\in R^V}q^{mk-r(x)}U^{r(x)}.
\tag{1}
$$

Thus the coefficient of $U^r$ counts classes of **size** $q^r$; setting $U=1$ counts all classes. We work first with the two independent variables $q,Q$ and the transform

$$
A_{G,k}(q,Q)=\sum_{x\in R^V}Q^{nk-r(x)},\qquad
C_{G,k}(q,U)=q^{(m-n)k}U^{nk} A_{G,k}(q,q/U).
\tag{2}
$$

Section 2 constructs $A$ as a polynomial over the integers, independent of the ring apart from $q,k$. Both transforms are exact: $0\le r(x)\le\min(m,n)k$. Nothing in the argument requires $2$ to be invertible.

A $b$-boundaried graph has distinct labelled vertices $1,\ldots,b$ forming an independent set. Glue two such simple graphs $F,J$ along equal labels and nowhere else, using disjoint copies of all other vertices. The resulting graph $F\oplus J$ is simple; no edge is duplicated. The connection matrix for a parameter $P$ has entry $P(F\oplus J)$. Its rank is the supremum over finite submatrices. The change in (2) preserves the rank over the corresponding rational function fields: $m$ is additive on gluing and $n$ is additive minus $b$, so only invertible row and column factors and a common scalar are involved. When discussing $U=1$ we instead set $Q=q$. The boundary convention matters for the unnormalized $C$.

## 2. One equality per digit

Write $\lambda_i=k-\min(v_\pi(x_i),k)$, using $v_\pi(0)=\infty$. There are

$$
f_q(0)=1,\qquad f_q(d)=(q-1)q^{d-1}\quad (1\le d\le k)
$$

choices at length $d$. For each $x_i$ choose a lift $\pi^{k-\lambda_i}u_i$ with $u_i$ a unit; when $x_i=0$ take the nonzero lift $\pi^k$, so $\lambda_i=0$ and $u_i=1$. At $\lambda_i=k$ the coordinate $x_i$ is a unit. Substitute $y_i=u_i z_i$ in the commutator equations. This is a bijection on all $y$, for every permitted choice of the units. The edge condition becomes

$$
\pi^{\lambda_i}z_i\equiv \pi^{\lambda_j}z_j
\pmod{\pi^{\lambda_i+\lambda_j}}.
\tag{3}
$$

Indeed, after cancelling $u_i u_j$ the original difference is, up to sign, $\pi^{k-\lambda_i-\lambda_j}$ times the difference in (3), so the valuation inequalities agree even if the displayed scale has negative valuation. The congruence does not depend on the lifts of $z_i,z_j$ because each requested precision is at most $k+\lambda_i$ and $k+\lambda_j$.

Fix representatives of the residue field including zero, and list digits from low to high powers. A vertex carries a word $W_i$ of $\lambda_i$ initial zeros followed by $k$ arbitrary letters. It records $\pi^{\lambda_i}z_i\bmod \pi^{k+\lambda_i}$. Equation (3) requires common prefix length at least $\lambda_i+\lambda_j$. For a fixed length profile, constraints only identify letters at equal positions, sometimes with the distinguished zero. If $D$ is the number of unforced equivalence classes of letters, the kernel has size $q^D$, so $D=nk-r(x)$. In particular $r(x)$ depends only on the profile.

Replacing the alphabet by any $Q$ letters, one still distinguished as zero, now gives exactly $Q^{nk-r(x)}$ assignments. Giving each word weight $f_q(\lambda_i)$ proves (2) as a formal weighted coloring rule. Equivalently, $Q=q^s$ counts $s$ freely chosen kernel vectors for a common $x$ (repetitions allowed); $q^{-snk} A(q,q^s)=q^{-mk} C(q,q^{1-s})$. We do not need an interpolation assumption about the kernel: equality of letters already proves the identity. The formula also gives nonnegative coefficients for $C_{G,k}(1+X,U)$, a property already obtained by the rooted-forest formula cited below.

## 3. Clipping words to boundary types

Let $a_i$ be the length of the initial zero run of $W_i$, capped at $k$. Then $0\le\lambda_i\le a_i\le k$. Retain only $(a_i,\lambda_i,p_i)$ where $p_i$ is the word of length $\lambda_i$ immediately following the first $a_i$ zeros. For $a_i<k$ and $\lambda_i>0$, its first letter is nonzero. A zero-length $p_i$ is empty. The number of original words per retained color is

$$
L_Q(a,\lambda)=
\begin{cases}
1 & a=k,\\
(Q-1)Q^{k-a-1} & a<k,\ \lambda=0,\\
Q^{k-a} & a<k,\ \lambda>0.
\end{cases}
\tag{4}
$$

Indeed at $a<k$ the next letter must be nonzero, either already retained or still to be chosen. The weight of a color is $f_q(\lambda)L_Q(a,\lambda)$.

For distinct indices define $c_{ij}=\min(a_i,a_j)$ when $a_i\ne a_j$ and $c_{ij}=a_i+\operatorname{lcp}(p_i,p_j)$ otherwise. Then

$$
ij\text{ is compatible}\ \Longleftrightarrow\
\lambda_i+\lambda_j\le c_{ij}.
\tag{5}
$$

Unequal zero runs give the exact length of the common prefix. In a common layer $a$, the tested depth is at most $a+\min(\lambda_i,\lambda_j)$, so discarded tails cannot change the test.

The type of a labelled tuple consists of all $a_i,\lambda_i$ and the pairwise common-prefix lengths within each layer. For words of length at most $a$, such a type can be represented by an unordered rooted tree of height at most $a$ with labels ending at its nodes, retaining every level but no unused branches. This description is canonical: recursively separate labels ending at the root, then group the rest by equality of first letters and strip one letter. Conversely the tree determines the lengths and all common-prefix depths. All realizations of a type are related by permutations of the children at every node, independently within each layer. For finite alphabets the root in layer $a<k$ has $Q-1$ possible children; every other branching limit is $Q$. Any type on $b$ labels occurs when $Q\ge b+1$.

Let $H_t(x)$ be the exponential generating series of these trees at height at most $t$ with no branching cap, counting labels, with the empty type allowed. At height zero all labels end at the root. Otherwise there is a set of root labels and an unordered set of nonempty child types. Consequently

$$
H_0(x)=e^x,\qquad H_t(x)=e^x\exp(H_{t-1}(x)-1).
\tag{6}
$$

Independent layers use disjoint subsets partitioning the labels, hence the number of generic types is

$$
R_b(k)=b![x^b]\prod_{t=0}^{k}H_t(x).
\tag{7}
$$

## 4. Exact boundary rank with class sizes retained

**Theorem 1.** The connection rank of $A$ over $\mathbb Q(q,Q)$, equivalently of $C$ over $\mathbb Q(q,U)$, is $R_b(k)$. The same formula holds over $\mathbb Q(U)$ for every fixed residue cardinality $q\ge2$.

**Upper bound.** First fix $q$ and a sufficiently large integer $Q$. For each boundaried graph $F$ and type $\tau$, fix any realization of its boundary colors. Let $M_{F,\tau}$ be the sum of the products of all **interior** color weights over compatible extensions to $F$. Child permutations in Section 3 show independence of the chosen realization. Let $D_\tau$ denote the sum of the products of boundary weights over all realizations of $\tau$. Then

$$
A(F\oplus J)=\sum_\tau M_{F,\tau}D_\tau M_{J,\tau}.
\tag{8}
$$

No boundary weight appears twice. This bounds every finite matrix rank by $R_b(k)$. Every minor of size $R_b(k)+1$ vanishes for infinitely many $Q$ at each fixed $q$, hence as a polynomial in $Q$. Infinitely many prime powers $q$ give the assertion in both variables.

**Lower bound.** Choose any fixed prime power $q$ and any integer $Q>\max(q^k,b)$. Then every type occurs with $D_\tau>0$. Two families of graphs suffice to separate all types. In each, start with the independent boundary, leaving unused boundary vertices isolated.

**Leaf probe.** Add a new leaf adjacent to $i$. Its contribution to $M$ is

$$
q^{a_i}Q^{k-\lambda_i}.
\tag{9}
$$

Indeed, for leaf length $d$, the first $d$ zeros must match, so $d\le a_i$. Of its $k$ free letters exactly $\lambda_i$ are prescribed. Sum $f_q(d)$ from zero to $a_i$.

**Common-neighbor probe.** Add a new vertex adjacent to both $i$ and $j$. Its contribution is

$$
q^{c_{ij}-\min(\lambda_i,\lambda_j)}Q^{k-\max(\lambda_i,\lambda_j)}.
\tag{10}
$$

The new length $d$ must satisfy $d\le\min(a_i,a_j)$. The two prescriptions agree precisely if $d+\min(\lambda_i,\lambda_j)\le c_{ij}$: this test never goes beyond the clipped depth in a common layer. Since

$$
\min(a_i,a_j)\le c_{ij}\le\min(a_i,a_j)+\min(\lambda_i,\lambda_j),
$$

the admissible lengths run from zero to $c_{ij}-\min(\lambda_i,\lambda_j)$. The longer prescription fixes $\max(\lambda_i,\lambda_j)$ free letters.

The disjoint ranges in (9) for different $\lambda_i$ follow from $Q>q^k$. Thus (9) recovers all $\lambda_i,a_i$; then (10) recovers the remaining prefix depths. The probes do not pin or weight any vertices in the input graph.

For completeness, (8) is a finite-rank factorization whose rank is attained. Rows of $M$ multiply pointwise when graphs with fresh interiors are glued and the boundary labels retained. The bare boundary gives the constant row $1$. For each target type $\tau$ and every $\sigma\ne\tau$, choose a separating probe $P$ and form the linear combination of rows corresponding to the function

$$
\frac{M_{P,\cdot}-M_{P,\sigma}}{M_{P,\tau}-M_{P,\sigma}}.
$$

Multiplying these functions over $\sigma\ne\tau$ gives the indicator of $\tau$. Only graphs built with at most $R_b(k)-1$ new vertices occur in this expansion. Thus some finite square row selection $M_0$ is invertible. Its principal gluing minor has determinant $(\det M_0)^2\prod_\tau D_\tau\ne0$. This same minor is a nonzero polynomial, proving the generic lower bounds. The argument also handles $b=0$ with the empty product. $\square$

These explicit separating graphs have a decomposition with central bag equal to the boundary and one bag of size at most three for each new vertex. No generic-rank theorem for graph homomorphisms is needed to obtain this restricted witness family.

### Finite alphabets, including small $Q$

For an integer alphabet size $P\ge2$, let $T_0^{(P)}(x)=e^x$ and $T_t^{(P)}(x)=e^x E_P(T_{t-1}^{(P)}(x)-1)$, where $E_d(z)=\sum_{j=0}^d z^j/j!$. Write $B_0^{(P)}=e^x$ and $B_t^{(P)}=e^x E_{P-1}(T_{t-1}^{(P)}-1)$ for $t\ge1$. The different cap in $B$ affects only its root.

**Corollary 1.** At any prime power $q$ and any integer $Q\ge2$ different from $q$, the rational rank of $A(q,Q)$, equivalently of $C(q,q/Q)$, is

$$
R_b(k;Q)=b![x^b] T_k^{(Q)}(x)\prod_{t=0}^{k-1}B_t^{(Q)}(x).
$$

**Proof.** These are precisely the realizable types: layer $k$ has root capacity $Q$, the other positive-height layers $Q-1$, and all deeper branching has capacity $Q$. Factorization (8) applies to them with positive diagonal. The issue is that different pairs $(a,\lambda)$ can now have the same normalized leaf value $q^aQ^{-\lambda}$.

Attach a new neighbor to the chosen boundary vertex and give the neighbor $j$ private leaves. After division by $Q^{k(j+1)}$ the values are weighted power sums of $q^B Q^{-d}$, where $d$ is the neighbor length and $B$ its capped initial zero run. All realized atoms have positive weights, since each is a sum of positive color weights divided by $Q^k$. The possible values belong to the fixed list $\{q^B Q^{-d}:0\le d\le B\le k\}$. For $L$ distinct values, powers $j=0,\ldots,L-1$ recover the total weight at each by an invertible Vandermonde matrix. Thus they recover the minimum realized value.

Necessarily $d\le a$. If $d+\lambda\le a$ the required zeros force $B\ge d+\lambda$. Otherwise the required prefix forces $B=a$, also true when $a=k$. Both $(d,B)=(0,\lambda)$ and $(a,a)$ are feasible: in the first case choose the shortest allowed zero run, and in the second copy the boundary's prescribed letters after the first $a$ zeros, breaking the run there if still free and $a<k$. The minimum is consequently

$$
\begin{cases}
(q/Q)^a & Q>q,\\
\min(q^\lambda,(q/Q)^a) & Q<q.
\end{cases}
$$

For $Q>q$ this gives $a$ and the leaf value gives $\lambda$. For $1<Q<q$ equal leaf values with increasing $a$ require strictly increasing $\lambda$, so both terms in the minimum strictly increase. The two tests together therefore recover $(a,\lambda)$ in every case. Now (10) and the finite row argument finish the proof. $\square$

## 5. The collapse at the ordinary class number

At $Q=q$, the parameter $A$ counts pairs $(x,y)$ with zero commutator. A smaller description now uses one tree, through the two-coordinate vector $v_i=(x_i,y_i)$ at each vertex.

For $v_i\ne0$, write $v_i=\pi^{k-\ell_i}w_i$, where $w_i$ is primitive modulo $\pi^{\ell_i}$, meaning at least one entry is a unit. Take its direction up to multiplication by a unit. Each direction of length $\ell_i$ has $f_q(\ell_i)$ vectors. The unique length-zero color is the zero vector. Directions form a rooted tree by reduction: the root has $q+1$ children, then each nonterminal node has $q$. To see this, use unique representatives $(1,t)$ with arbitrary $t$ or $(t,1)$ with $t$ a nonunit. At length one these give $q$ and $1$ possibilities; at each further digit each choice has $q$ lifts.

Write $h_{ij}$ for the length of the common initial path, zero if either vector is zero. Two primitive directions agree to precision $d\le\min(\ell_i,\ell_j)$ exactly when their determinant vanishes modulo $\pi^d$, by the same charts or a change of basis. The edge rule is therefore

$$
\ell_i+\ell_j\le k+h_{ij}.
\tag{11}
$$

Using the truncated exponential above, define $T_0=J_0=e^x$, and, suppressing the parameter $q$,

$$
T_t=e^x E_q(T_{t-1}-1),\qquad
J_t=e^x E_{q+1}(T_{t-1}-1)\quad(t\ge1).
\tag{12}
$$

**Theorem 2.** The connection rank of $C(q,1)$ is $b![x^b]J_k(x)$ over $\mathbb Q$ at a fixed prime power $q$. Over $\mathbb Q(q)$ it is

$$
S_b(k)=b![x^b]H_k(x).
\tag{13}
$$

**Proof.** The boundary data are lengths $\ell_i$ and common depths $h_{ij}$. The argument of (6) with offspring caps gives (12); in degree $b$ the caps are irrelevant when $q\ge b$. Child permutations and positive weights again give (8) for $A(q,q)$.

A leaf and a common neighbor now have respectively

$$
q^{2k-\ell_i},\qquad q^{2k-\ell_i-\ell_j+h_{ij}}
\tag{14}
$$

possible vectors. For the second count suppose $\ell_i\ge\ell_j>0$. A change of basis over $R$ sends a primitive lift at $i$ to $(1,0)$; write the lift at $j$ in these coordinates as $(u,v)$. The new vector $(X,Y)$ must have $Y\equiv0\bmod\pi^{\ell_i}$, then $vX\equiv0\bmod\pi^{\ell_j}$. Now $\min(v_\pi(v),\ell_j)=h_{ij}$. This gives (14); zero vectors impose no condition, and omitting the second condition gives the leaf count. The probes separate all realizable types. The finite indicator argument of Theorem 1 proves equality at each $q$. A finite minor witnessing rank $S_b(k)$ at any $q\ge \max(2,b)$ is generically nonzero, while larger minors vanish at infinitely many such $q$. Equation (2) transfers the ranks to $C$. $\square$

For example $b=1$ gives $(k+1)(k+2)/2$ refined states but just $k+1$ ordinary states. At $k=1$ the ordinary types are a subset of zero labels and a set partition of the rest into at most $q+1$ direction classes. Omitting this cap at small $q$ can overstate the numerical rank.

## 6. A table algorithm at fixed width

**Theorem 3.** Given a nice tree decomposition of width $w$ with $N$ nodes, one can compute $C_{G,k}(q,U)$ with at most $R_{w+1}(k)$ entries per bag. For $C_{G,k}(q,1)$ it suffices to use $S_{w+1}(k)$ entries, or the capped count from (12) at fixed $q$. Both algorithms use a number of bit operations polynomial in $N,n,m,k$ at fixed $w$, with an additional polynomial dependence on $\log q$ for numerical $q$.

**Tables.** Use a rooted decomposition with empty root and leaves, introduce and forget vertices, introduce each edge once while both endpoints are present, and binary joins with identical bags. For any type on a bag, store the extension sum for a **fixed** realization of that type. Include every edge constraint already introduced, and multiply only the weights of vertices no longer in the bag. Use the word model for $A(q,Q)$ and the direction model for $A(q,q)$. Conceptually take alphabets sufficiently large for all bag types. The rules below have polynomial coefficients and hence remain valid formally.

* An empty leaf has value $1$. At an introduced vertex, restrict the type to the old bag and copy that entry. At an introduced edge, zero the entry unless (5) or (11) holds.
* At a join, multiply the two entries for the **same** type. Both sums use the same concrete boundary colors. Their interiors are disjoint and no cross edge is missing, by the decomposition property.
* At a forget step, fix the remaining type and sum over its one-label extensions. Multiply each child entry by the forgotten color weight and the number of ways to realize the extension for the fixed remaining colors. This charges each vertex weight once, including vertices introduced separately below a join.

Here is the extension count. For a word of length $d$ use only the existing tree in its layer; for directions use the one direction tree. Let $s$ be the maximum common depth with the other labels in that tree, zero if none. If $s=d$, the word is forced (also when empty). Otherwise its prefix of length $s$ is fixed, with the root fixed when $s=0$. At that node let $r$ be the number of children already in use. The count is

$$
(B-r)P^{d-s-1},
\tag{15}
$$

where $P=Q$ for words and $P=q$ for directions. The capacity $B=P$ except at the root: there it is $Q-1$ for layers $a<k$, $Q$ for layer $k$, and $q+1$ for directions. The new word must take an unused branch, and its remaining letters are free. One may generate all extensions without duplicates by ending at an existing node, or choosing an existing prefix node and the final depth for a new branch. Include an empty layer's root and enforce the depth and finite branching caps when applicable. The type forgets the names of unused branches, which is why (15) is necessary. For the finite specializations of Corollary 1 use the corresponding capped types and (15) literally.

At the empty root the answer is $A$. For symbolic tables the rules agree at infinitely many large $Q$ for each prime power $q$ in the refined case, and infinitely many large $q$ in the ordinary case. Thus they are polynomial identities. Apply (2) termwise; no polynomial division routine is required.

**Cost.** Write $b=w+1$ and $L=R_b(k)$ or $S_b(k)$. The type counts are nondecreasing in bag size by adding a label at a specified root. A type has at most $(k+1)^2(1+bk)$ one-label extensions: choose a layer and final depth, then one of at most $1+bk$ existing prefix nodes in that layer. An endpoint at the final depth and a branch at a smaller depth are disjoint cases. Restriction and canonical representation by pairwise depths cost $\operatorname{poly}(b,k)$ per type. Precomputing types by successive label addition and using sorted dictionaries therefore takes $L\operatorname{poly}(b,k)$ operations, using $\log L=O(b^2\log(k+2))$ from the tuple description. At each forget step each child type is processed once. The total is $NL\operatorname{poly}(b,k)$ table operations; joins are pointwise.

For bit costs let $D=2nk$ and $B_\ast=1+\lceil n\log_2(4(b+3)(k+1)^2(1+bk))\rceil$. With $h$ interior vertices each entry has bidegrees at most $(hk,hk)$ in $(q,Q)$, or degree at most $2hk$ in the ordinary case. Indeed (4) has $Q$-degree $k-a$ and (15) adds at most $\lambda\le a$. The coefficient $\ell^1$ norm of any forget multiplier is at most $4(b+3)$, using (4), (15) and $f_q$. Each forget sums at most the extension bound above and each join multiplies entries on disjoint interiors. Induction thus bounds the coefficient bit lengths by $O(B_\ast)$, including partial sums under schoolbook arithmetic. Dense bivariate multiplication costs at most $O((D+1)^4 B_\ast^2)$ bit operations per product, or $O((D+1)^2 B_\ast^2)$ for the univariate version. Monomial reindexing and writing the dense output add polynomial cost in $n,m,k$; substituting a numerical $q$ adds at most $O((n+m)k\log q)$ bits per coefficient. These bounds are intentionally conservative.

The scope is fixed width, not fixed graph and arbitrarily compressed level. No polynomial dependence on $\log k$ is asserted. The reference implementation first computes symbolic polynomials, then substitutes a numerical $q$ if requested. It does not prune the symbolic tables to the smaller caps at a fixed alphabet; the capped algorithm described above is a separate numerical option. A factorization of gluing through a vector space with a bilinear pairing needs dimension at least the corresponding connection rank, by matrix rank. This does not rule out faster nonlinear algorithms or compression specific to an input.

## 7. Degrees in the level

**Theorem 4.** For $b\ge1$, $S_b(k)$ and $R_b(k)$ are polynomials in $k$ of degrees $2b-1$ and $2b$ respectively, with nonnegative integer coefficients in the basis $\binom{k}{j}$. Their leading coefficients are

$$
b![z^b]\sqrt{2z}\tan\sqrt{z/2},
\qquad b![z^b]\sec^2\sqrt{z/2},
\tag{16}
$$

respectively. Both ranks are $1$ at $b=0$.

**Proof.** First consider the integer coordinates of a generic type. In a tree with $r>0$ labels, besides the $r$ terminal depths, at most $r-1$ distinct positive common-prefix depths are needed. Indeed nodes with at least two occupied child branches number at most $r-1$; a common depth at a node bearing a terminating label is already recorded. This gives at most $2b-1$ positive values for the single tree. For the layered model with $p$ nonempty layers the bound is $b+(b-p)+p=2b$, including the layer indices. Feasibility only uses the order and equalities of these coordinates and zero: replace the distinct positive values by $1,\ldots,j$ in increasing order, preserving the hierarchy and depth caps. Conversely any choice of $j$ increasing positive values at most $k$ restores a type. Generic branching has no cap, so even the special role of layer $k$ in (4) has no effect on this count. This proves the binomial-basis statement and degree upper bounds.

For exact leading terms write $h_t(x)=H_t(x)-1$ and $e_b=[t^{2b-1}x^b]h_t(x)$. From (6),

$$
h_t-h_{t-1}=x+\sum_{j\ge2}\frac{(x+h_{t-1})^j}{j!}.
$$

The coefficient of $x$ is $1$ on the right. In degree $b\ge2$ only the product $h_{t-1}^2/2$ can contribute at order $t^{2b-2}$: $j$ factors have degree at most $2b-j$ in $t$, and a bare $x$ lowers this bound by one. Comparing finite differences gives $e_1=1$ and

$$
(2b-1)e_b=\tfrac12\sum_{i=1}^{b-1}e_i e_{b-i}.
$$

Every $e_b>0$. The formal series $f(z)=\sum_{b\ge1}e_bz^b$ is therefore the unique zero-constant solution of $2zf'-f=z+f^2/2$. Direct differentiation verifies $f=\sqrt{2z}\tan\sqrt{z/2}$. Finally

$$
\log\prod_{t=0}^k H_t=(k+1)x+\sum_{t=0}^{k-1} h_t.
$$

Its coefficient of $x^b$ has leading term $e_b k^{2b}/(2b)$. On exponentiating, the leading-coefficient series is $\exp(\sum_{b\ge1}e_b z^b/(2b))=\sec^2\sqrt{z/2}$ by logarithmic differentiation. This proves (16), including positivity. $\square$

## 8. Checks and perspective

For the path $P_4$ over $\mathbb Z/4$, direct enumeration of the $4^4$ choices of $x$ and $4^4$ commutator arguments per $x$ gives

$$
C_{P_4,2}(2,U)=64+64U+208U^2+192U^3+352U^4+128U^5+64U^6.
$$

The coefficients sum to $1,072$; weighting by the class sizes, equivalently setting $U=2$, gives $16,384=4^7$. This check does not rely on the digit or forest formula. For a path of arbitrary length one can also use the one-vertex boundary directly: given a color, sum the previous message against the weights of adjacent colors, then sum the final message against vertex weights. The refined one-vertex types are the pairs $(a,\lambda)$, the ordinary types just lengths.

**Reproducibility.** The companion program implements these tables by variable elimination. Lift incident factors to their common bag by restriction, multiply, then forget the eliminated vertex. Its width is the induced width of the selected ordering; the default minimum-degree heuristic need not minimize it. On $P_{30}$ at $k=3$ this order uses ten stored types on its one-vertex separators. The full polynomial has 2,354 nonzero monomials, while the raw profile space has $4^{30}$ elements. Both tables and an independent 64-color transfer on literal pairs over $\mathbb Z/8$ give the same class number at $q=2$.

The tests compare 258 graph/ring cases by direct commutator images and 360 graph/level cases by independent symbolic Kruskal summation. For example the explicit gluing minors at $(k,b)=(2,2)$ have ranks $14,41,42$ for $(q,Q)=(2,2),(4,2),(2,4)$, respectively. Their nonzero determinants modulo $1\,000\,000\,007$ certify rational lower bounds; the upper bounds are proved above. The checks are examples, not a substitute for the proofs.

On unrestricted input graphs, a standard hardness contrast follows from the same coloring rule. For fixed $k\ge1$, prime power $q$ and integer $Q\ge2$, replace each full word of length parameter $\lambda$ by $f_q(\lambda)$ identical copies and use the compatibility rule on all pairs including loops. This fixed target is reflexive, connected by the all-zero word of parameter zero, and not complete because two distinct parameter-$k$ words disagree at a required letter. By the Dyer–Greenhill dichotomy, computing $A(q,Q)$ is #P-complete under polynomial-time Turing reductions. Repeated input edges and loops may be removed. At $Q=q$, (2) gives hardness of the ordinary class number by exact rescaling. It belongs to #P: guess $x$, compute $r$ by the digit equivalences, and use $mk-r$ free residue letters to count its classes. This is the finite-level analogue of a known finite-field reduction, not a new dichotomy theorem.

## 9. Relation to earlier work

* [Rossmann, *Enumerating conjugacy classes of graphical groups over finite fields*](https://arxiv.org/abs/2107.05564), Theorem A and §§8.3–8.4, treats the first layer and asks for higher-layer combinatorial formulas. [Rossmann–Voll, *Groups, graphs, and hypergraphs*](https://arxiv.org/abs/1908.09589) gives the uniform zeta-function context; [*Ask zeta functions of joins of graphs*](https://arxiv.org/abs/2505.10263) already describes relevant minors (Theorem 6.1 and Corollary 6.3).
* The [Destopirow research note, §1, revision 8d6d374](https://github.com/Destopirow/graphical-zeta-forests/blob/8d6d3744e1d7bdc5ef40607c56db0de3c1299f64/PROOF.md) computes a fixed profile by an augmented maximum spanning tree. Directly summing that expression uses $(k+1)^n$ profiles. Its all-level counts and positivity are not claimed here as new. Equation (3) also explains that tree formula: at letter position $h$ connect $ij$ when $\lambda_i+\lambda_j\ge h$ and join $i$ to a zero marker when $\lambda_i\ge h$. Include an absent letter as an isolated, unused component. Summed over $1\le h\le2k$, graph ranks equal $\sum_i\lambda_i+r(x)$, since each forced slot and every independent identification of free letters contributes one. The usual descending edge sweep sums exactly these ranks.
* [Pak, *Counting subgroups and conjugacy classes of permutation groups*](https://hexagonmath.org/pdf/2611.01433v1), Lemma 5.1 and Corollary 6.3, uses the commuting-pair target for the first layer at odd primes. The hardness observation above uses [Dyer–Greenhill](https://pages.cs.wisc.edu/~jyc/880/Dyer-Greenhill.pdf) and its [corrigendum](https://pages.cs.wisc.edu/~jyc/880/Dyer-Greenhill-corrigendum.pdf). The degree problem for the first layer is studied by [Carnevale–Prosperi–Rossmann](https://arxiv.org/abs/2612.16653).
* Connection rank and weighted graph homomorphisms go back to [Freedman–Lovász–Schrijver](https://arxiv.org/abs/math/0404468) and [Lovász](https://arxiv.org/abs/math/0408232). Boundary tables for graph polynomials are classical; compare [Noble's Tutte algorithm](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/evaluating-the-tutte-polynomial-for-graphs-of-bounded-treewidth/3225A0B606C63B7FC3EE1DC0714595A2). Here the content is the particular clipped hierarchy, exact ranks with unpinned simple probes, and level-dependent symbolic transfers.

These results concern a finite level given as input. They do not compute a rational function summing all levels at once, settle all questions about its poles, or establish priority over unexamined work. This note has not been peer reviewed.
