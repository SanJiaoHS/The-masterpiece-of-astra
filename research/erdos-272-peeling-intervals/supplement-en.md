# Removing the interval-length restriction in Erdős problem 272

**AI-generated research supplement, 14 December 2026. Not peer-reviewed.** This is a stronger **partial** theorem, not a solution of the unrestricted problem. The argument below is self-contained, including the specification of its finite integer checks.

## 1. The result

Call a family $\mathcal F$ of distinct subsets of $[N]=\{1,\ldots,N\}$ *legal* if any two distinct members intersect in a nonempty arithmetic progression (AP). Singletons and pairs count as APs. An *interval* below means an ordinary **integer interval**, of step one, possibly a singleton.

Fix $c\in[N]$. The *avoiders* are the members of $\mathcal A=\{Q\in\mathcal F:c\notin Q\}$. A peeling step removes one avoider containing a point in no other **currently remaining** avoider. Only the avoiders are used for this peeling test. No member is deleted from the family whose size is being bounded.

**Theorem.** Suppose $\mathcal A$ is nonempty and some sequence of peeling steps, possibly empty, leaves either at most one member or a family consisting entirely of intervals. Then
$$
 |\mathcal F|\ \le\ \binom N2+1+
 \left\lfloor\frac{\min(c-1,N-c)}2\right\rfloor
 \ \le\ \binom N2+1+\left\lfloor\frac{N-1}4\right\rfloor=B(N).
 \tag{1}
$$
One sufficient condition is that each original avoider either is an interval or contains a point in no other original avoider. The bound does not impose a size restriction on the avoiders or on their intersections.

**Corollary.** If the nonempty avoider family has two consecutive integers in its total intersection, then (1) holds. There is no length or location requirement beyond those two consecutive points.

*Proof.* If there is only one avoider, apply the theorem directly. Otherwise any pair of distinct avoiders intersects in an AP containing those consecutive points, hence an interval. An avoider with no private point among the original avoiders is the union of its intersections with the others. These intervals contain the same two points, so their union is an interval. This is the sufficient condition above. $\square$

For example, it suffices that $\{c,x\}$ and $\{c,x+1\}$ belong to the family for two neighbors distinct from $c$ and at least one member misses $c$. Indeed, that member and every other avoider must meet both pairs. In an inclusion-maximal legal family the converse identification of the avoider core with the set of partners of $c$ also holds, since any pair meeting every member could be added.

## 2. Two competing uses of a pair

Translate $c$ to zero, writing the ground interval as $[-p,n]$. We may reflect, so $p,n$ are the two original side lengths in either order. Let $C=\bigcap_{Q\in\mathcal A}Q$ for the **original** avoiders. There is no centered singleton, and at most $|C|$ centered pairs. Let $Z$ be the family of centered members of size at least four.

Call a pair $\{x,y\}$ of distinct nonzero points *bad* if $\{0,x,y\}$ is not an AP. Let $\mathcal B$ be any collection of such nonzero point pairs, not necessarily bad, each missed altogether by some avoider. Let $K$ count the distinct bad pairs outside $\mathcal B$ contained in at least one member of $Z$. The number of centered triples is at most
$$
 \binom{N-1}{2}-|\mathcal B|-K. \tag{2}
$$
A pair in $\mathcal B$ gives a triple missing an avoider. A bad pair covered by $Z$ gives a triple whose intersection with its covering member would not be an AP.

For $X\in Z$, call $\{x,y\}\subset X\setminus\{0\}$ *private for $X$* if the AP hull of $\{0,x,y\}$ is not contained in $X$. This hull runs from the smallest to the largest of the three points in steps of $\gcd(|x|,|y|)$. Every AP containing the triple contains the hull. Thus a private pair is bad and belongs to no other centered member. This use of “private pair” is different from the single private point used for peeling.

Every non-AP $X\in Z$ has a private pair, by the following observation of Yang. If all pairs through a point of minimum nonzero absolute value $m$ passed the hull test, the gcd with every other point would be $m$: a smaller gcd supplies a smaller nonzero absolute value in $X$. The resulting hulls would fill the entire grid of step $m$ between the extremes. Call a non-AP $X\in Z$ *exceptional* if all its private pairs are in $\mathcal B$. Each nonexceptional non-AP member can be paid for by its own slot among the $K$ pairs in (2), and no AP member can use that slot.

## 3. A grid that pays for the exceptional members

Stop peeling before the final member would be removed. Record a witnessing point for each peeled member. All recorded points are distinct, outside $C$ and outside every remaining member, since at each step another avoider remains. If only one member remains, put $\mathcal B=\varnothing$; then
$$
 |\mathcal A|+|C|\le N
$$
because the recorded points and $C$ are disjoint subsets of the $N-1$ nonzero points. There are no exceptional members. This case will use the ordinary line estimate of §4.

Otherwise the remaining family $\mathcal R$ consists of intervals. These intervals intersect pairwise, so they have a common point (the maximum left endpoint is at most the minimum right endpoint). As they all avoid zero, after reflection they lie on the positive side. Write
$$
 \bigcap\mathcal R=[s,t],\qquad
 \bigcup\mathcal R=[s-\alpha,t+\beta].
$$
The union is an interval as well. Name the left and right distances from the core by
$$
 x_i=s-i\ (1\le i\le\alpha),\qquad y_j=t+j\ (1\le j\le\beta).
$$
Take $\mathcal B$ to be the pairs $\{x_i,y_j\}$ missed altogether by some member of $\mathcal R$. No negative point belongs to these pairs.

**Grid lemma.** With $E$ the number of exceptional members,
$$
 |\mathcal R|+E\le 1+\alpha+\beta+|\mathcal B|. \tag{3}
$$

*Proof.* In the grid $0\le i\le\alpha,\ 0\le j\le\beta$, allow the cells with $i=\alpha$ or $j=\beta$, and allow an interior cell $(i,j)$ exactly when $\{x_{i+1},y_{j+1}\}\in\mathcal B$. There are exactly $1+\alpha+\beta+|\mathcal B|$ allowed cells. Every interval $[s-i,t+j]$ of $\mathcal R$ occupies its own allowed cell: when not on the indicated boundary it misses the next two outside points.

We show that each exceptional $X$ has a private pair $\{x_i,y_j\}$ such that $X\cap[x_i,y_j]$ is **not** an AP. This is the key to using the *unshifted* cell $(i,j)$ for $X$.

First, $X$ has no negative point. If $-v$ is its negative point closest to zero, every pair involving $-v$ passes the hull test, as it cannot be in $\mathcal B$. A gcd smaller than $v$ would place a negative point closer to zero in $X$. Thus $v$ divides all points and the hulls fill the entire grid between the extremes, contrary to $X$ not being an AP.

Write the positive points of $X$ as $m<q<r<\cdots$; there are at least three. Some pair involving $m$ is private by the minimum-point argument of §2.

* If $\{m,q\}$ is not private then $q=2m$, because its hull with zero is present and $q$ is the next point. Choose any private $\{m,y\}$. If the trace of $X$ on $[m,y]$ were an AP, its first two points would fix its step at $m$. Together with zero this would fill the hull, a contradiction.
* If $\{m,q\}$ is private, $m$ is on the left of the core and $q$ on the right. The pair $\{q,r\}$ is therefore not in $\mathcal B$, so its hull with zero is present. Its gcd is either $m$ or $q$, since no other positive point of $X$ is at most $q$. The first possibility would force $q=2m$ and make $\{m,q\}$ nonprivate. Thus $q\mid r$, and consecutiveness forces $r=2q$. Now $\{m,r\}$ is private: otherwise its hull would have step $m$ and put $2m$ strictly between $m$ and $r$, forcing $q=2m$ again. The trace $\{m,q,2q\}$ is not an AP.

This proves the assertion. For the chosen pair $\{x_i,y_j\}$ the cell $(i,j)$ is allowed: if not on the boundary, a remaining interval missing $x_i,y_j$ also misses the two farther points $x_{i+1},y_{j+1}$. That cell cannot be occupied by an interval of $\mathcal R$, for that interval would be exactly $[x_i,y_j]$, giving a forbidden intersection. Two exceptional members cannot use the same cell because the pair is private. This proves (3). $\square$

The recorded peeling points, $C$ and the $\alpha+\beta$ fringe points of $\bigcup\mathcal R$ are disjoint: $C\subseteq\bigcap\mathcal R$. Consequently, in both cases,
$$
 |\mathcal A|+|C|+E\le N+|\mathcal B|. \tag{4}
$$
Combining (2) and (4), it remains to bound the number of AP members of $Z$ minus the number of bad pairs outside $\mathcal B$ that they cover. Indeed the nonexceptional non-AP members have already been paid for by disjoint private pairs, and $N+\binom{N-1}{2}=\binom N2+1$.

## 4. The AP line bound

Group AP members of $Z$ by their step $d$. In units of $d$ such a member is an integer interval $[-l,r]$ with $l+r\ge3$. Let $P,R$ be the respective maximum values of $l,r$ actually reached on this line. We count only *primitive* pairs, meaning the gcd of the two absolute coordinates in these units is one. In the original coordinates their gcd is $d$, so different lines use disjoint pairs.

**Line lemma.** On a fixed nonempty line the AP count exceeds its covered primitive bad-pair count outside $\mathcal B$ by at most $\mathbf1_{\min(P,R)\ge2}$.

*Proof.* In the one-remaining-member case, $\mathcal B=\varnothing$; allow all cells $0\le l\le P,\ 0\le r\le R,\ l+r\ge3$. In the interval case of §3 define
$$
 H=\left\lfloor\frac{s-1}{d}\right\rfloor .
$$
Some remaining interval begins at $s$. Every AP on the line must meet it, so **every** such AP has $r\ge H+1$. In this case allow just the cells with that additional restriction, so $0\le H<R$.

Fill all allowed cells. This cannot reduce the excess to be bounded: same-sign pairs were already covered at the largest reaches. A newly covered opposite-sign bad pair $\{-i,j\}$ has $i+j\ge3$, since $\{-1,1\}$ is good. In the interval case it also has $j>H+1$: all opposite-sign pairs with $j\le H+1$ and $i\le P$ were covered by a member attaining $P$, since that member reaches at least $H+1$ on the right. Consequently every new such pair, in either case, has its own absent allowed cell $(i,j)$. The number of new pairs cannot exceed the number of added cells.

Let $M(v,w)$ be the number of coprime ordered pairs in $[1,v]\times[1,w]$, and let $F(v)=\sum_{j=3}^v\varphi(j)$. Empty ranges contribute zero. The full primitive bad-pair supply before exclusions is
$$
 U_0=F(P)+F(R)+M(P,R)-\mathbf1_{PR>0}.
$$
This follows because the only primitive same-sign good pairs are $\{1,2\}$ and its negative, and the only primitive opposite-sign good pair is $\{-1,1\}$. All pairs counted here are covered by the cell $(P,R)$ after filling.

In the interval case the only possible blocked pairs in line coordinates are positive pairs $\{i,j\}$ with $i\le H<j$. Among the $M(H,R)-M(H,H)$ primitive pairs crossing this cut, if $H>0$ the pair $\{H,H+1\}$ cannot cost a slot. For $H=1$ it is already good. For $H\ge2$, a remaining interval avoiding $Hd$ and $(H+1)d$ would lie strictly between them: it contains $s$ with $Hd<s\le(H+1)d$. If $s=(H+1)d$ avoidance is impossible already. Otherwise that interval misses the entire grid of step $d$, contradicting legality. Thus a lower bound on the remaining supply is
$$
 U=U_0-M(H,R)+M(H,H)+\mathbf1_{H>0}. \tag{5}
$$

Here are full details of the numerical inequality. Let $D$ count the allowed cells, $S=P+R$. The elementary union bound
$$
 M(v,w)\ge (13/25)vw
$$
follows because the sum of reciprocal prime squares up to 13 plus $1/26$ is below $12/25$. The tail over odd integers $j\ge15$ is bounded using $1/j^2<1/(j^2-1)$ and telescoping. As $F(v)=(M(v,v)-3)/2$ for $v\ge2$ and $F(v)\ge(13/50)v^2-3/2$ also for $v=0,1$, we have $U_0\ge(13/50)S^2-4$.

In the ordinary case $D\le(P+1)(R+1)\le S^2/4+S+1$, so $U_0-D\ge S^2/100-S-5$, nonnegative for $S\ge105$. In the interval case,
$$
 \begin{aligned}
 D+M(H,R)-M(H,H)
 &\le (P+1)(R-H)+H(R-H)\\
 &=(P+H)(R-H)+(R-H)\le S^2/4+S.
 \end{aligned}
$$
Thus $U-D\ge S^2/100-S-4$, nonnegative for $S\ge104$.

The remaining comparisons use only the following finite loops. The attached standard-library Python verifier gives their exact implementation.
~~~text
for P,R >= 0 with 3 <= P+R < 105:
    D0 = number of rectangle cells with l+r >= 3
    assert D0 - U0 <= int(min(P,R) >= 2)
    if P+R < 104:
        for H = 0,...,R-1:
            D = number of those cells with r >= H+1
            assert D - U <= int(min(P,R) >= 2)
~~~
In the interval loop the only positive excesses are $1$ at $(P,R,H)=(2,2,0),(2,4,1)$. This establishes the line lemma. $\square$

## 5. Conclusion and interpretation

A step with $P,R\ge2$ requires $2d\le\min(p,n)$, so at most $\lfloor\min(p,n)/2\rfloor$ steps can contribute an extra unit. Summing the line lemma in (4) and (2) proves (1). $\square$

The removal of the length hypothesis rests on two facts. A centered non-AP member with only blocked private pairs rules out a particular interval **as a member**, not just a triple. This pays for it in the same grid as the avoiders. For AP members the possible lost positive pairs straddle a cut at $H$; the requirement of intersecting an interval beginning at $s$ simultaneously removes all demand with $r\le H$.

**A concrete scope witness.** On $[25]$, take $c=7$ and use as avoiders the 72 intervals $[i,j]$ with $8\le i\le13$ and $14\le j\le25$, replacing $[13,14]$ by $\{1,13,14\}$. Add all pairs and triples through 7 meeting $\{13,14\}$. Distinct avoiders still meet in intervals, and the added members meet each other and the avoiders in one or two points. The family has 119 members, the avoider core is exactly $[13,14]$, and both endpoint-avoider cores are empty. The largest pairwise intersection has size 17. Every legal extension still has this same core at 7 because the two pairs $\{7,13\},\{7,14\}$ enforce it and the old avoiders exclude all other points. Hence every such extension has at most 304 members, below $B(25)=307$. The earlier interval-length criterion required length at least 22 here. This example illustrates scope, not sharpness.

**Verification.** Run **python3 verify-supplement.py** with Python 3.8 or later; no third-party packages or network are needed. The two proof loops check 5,559 ordinary and 187,456 interval rectangles. Further finite tests of the trace lemma, direct slot counts and the witness above are auxiliary only; the structural proof is not inferred from sampling. The output is recorded in **verification-supplement.txt**.

The theorem leaves open families for which every possible center fails the peeling hypothesis. It does not assert that every extremal family is starred, nor does it settle any full order just by applying the hypothesis.

**References.** [Erdős problem 272](https://www.erdosproblems.com/272); T. Szabó, [Intersection properties of subsets of integers](https://doi.org/10.1006/eujc.1997.0176) (1999); Z. Yang, [arXiv:2607.23004](https://arxiv.org/abs/2607.23004), especially §§3–5 for the centered method and the private-pair observation; A. Albayrak, [endpoint dichotomy and short-intersection rank bound](https://aixiv.online/abs/2612.04041), v4.1 (12 Dec 2026); Li Xiang, [large-order result at revision c919139](https://github.com/lixiang90/Erdos272/tree/c9191399940f0fd6fc38039ff8ee2496eb8a9b3e), with threshold 736 in its public declarations. The present supplement does not use the large-order result.
