# A one-sided interval-core bound for Erdős problem 272

**AI-generated research draft; not peer-reviewed.**

**Research note, 14 December 2026. Partial result, not a solution of the unrestricted problem.**

Let $[N]=\{1,\ldots,N\}$. Call a family $\mathcal F$ of distinct subsets of $[N]$ *legal* if the intersection of any two distinct members is a nonempty arithmetic progression (AP). Singletons and pairs are APs. The members themselves need not be APs. Write
$$
 B(N)=\binom N2+1+\left\lfloor\frac{N-1}4\right\rfloor.
$$
Szabó's construction gives this many members, and Yang proved the matching bound for families through a common element. We consider the harder question of upper bounds **without** a common element. The result here holds for all orders but requires a geometric hypothesis on one subfamily. Its point is to allow a completely uncontrolled fringe on the far side of the core.

## 1. The bound

**Theorem.** Fix $c\in[N]$ and let $\mathcal A=\{Q\in\mathcal F:c\notin Q\}$. Suppose $|\mathcal A|\ge2$ and
$$
 \bigcap_{Q\in\mathcal A}Q=[s,t],\qquad c<s,\qquad
 L=t-s+1\ge\max\{2,\,2(s-2)\}.
$$
Set $p=c-1,\ u=s-c-1,\ a=p+u=s-2,\ b=N-t$. Then
$$
 |\mathcal F|\ \le\ \binom N2+1+
 \left\lfloor\frac p2\right\rfloor+
 \mathbf1_{b>0}\left\lceil\frac u2\right\rceil
 \ \le\ B(N).
 \tag{1}
$$
Reflection gives the other orientation. In particular, when $u=0$ the extra term is at most $\lfloor p/2\rfloor$. Neither the number of members missing $c$ nor their diameters, their AP status or the size of pairwise intersections is otherwise restricted.

In an inclusion-maximal legal family, the core in the theorem consists precisely of the points $x\ne c$ for which $\{c,x\}$ belongs to the family: this pair could always be added if every member missing $c$ contains $x$. Thus the theorem has a formulation in terms of a visible run of two-element members.

## 2. Paying for the members missing the center

Translate $c$ to $0$, so the ground interval is $[-p,u+L+b]$. Write $I=[u+1,u+L]$, $E=[-p,u]\setminus\{0\}$ and $D=[u+L+1,u+L+b]$. Thus the two fringes $E,D$ have sizes $a,b$. Since $I$ contains two consecutive integers, every intersection of distinct members of $\mathcal A$ is an ordinary interval containing $I$.

Call a fringe point *shared* if it belongs to at least two members of $\mathcal A$. A shared left point is necessarily positive: the interval from a negative point to $I$ would contain the forbidden center $0$. Let $W$ be the set of shared fringe points. On each member $Q$ of $\mathcal A$, the shared points in $E$ form a final segment of $W\cap E$ and those in $D$ an initial segment of $W\cap D$: a second member containing any one of them forces all intervening points up to $I$ into $Q$.

Let $\mathcal B$ consist of mixed pairs $\{x,y\}$ with $x\in E\cap W,\ y\in D\cap W$ that some single $Q\in\mathcal A$ misses altogether. If one such pair is in $\mathcal B$, moving $x$ left and $y$ right among shared points preserves this property. We have
$$
 |\mathcal A|\le 1+a+b+|\mathcal B|. \tag{2}
$$
Indeed, members containing a nonshared fringe point can be charged to distinct such points. The others are determined by their missing initial segment on the left and missing final segment on the right among shared points. Code them by the empty symbol, one shared point if just one segment is nonempty, or the largest missing left and smallest missing right points if both are nonempty. The last code belongs to $\mathcal B$. This proves (2), including when some fringe points occur nowhere.

The singleton $\{0\}$ cannot occur and there are at most $L$ pairs through $0$. Of the $\binom{N-1}2$ possible triples through $0$, those with the other pair in $\mathcal B$ cannot occur. Further, call a pair $\{x,y\}$ of distinct nonzero points **bad** if $\{0,x,y\}$ is not an AP. If a bad pair is contained in a centered member of size at least four, its triple cannot occur either. Denote by $K$ the number of these covered bad pairs **outside** $\mathcal B$, and by $Z$ the family of centered members of size at least four. Adding the bounds gives
$$
 |\mathcal F|\le\binom N2+1+|Z|-K. \tag{3}
$$
We will pay for $Z$ without reusing the mixed pairs already spent in (2).

## 3. The members that are not progressions

The AP hull of $\{0,x,y\}$ is the interval from the least to the greatest of these three points on the grid of step $\gcd(|x|,|y|)$. Every AP containing the triple contains its hull. Call $\{x,y\}\subset X\setminus\{0\}$ *private* for a centered member $X$ if that hull is not contained in $X$. It is then bad, and no other centered member can contain the pair.

We use the following observation of Yang, with the proof recalled. A centered set without private pairs is an AP. Indeed, let $d$ be the least absolute value of a nonzero point; the hull through that point and any other point forces $d$ to divide the other point, since otherwise it supplies a smaller nonzero absolute value. Those same hulls now fill the entire grid between the extremes. The assertion is immediate for at most two points.

Call a non-AP $X\in Z$ exceptional if every private pair belongs to $\mathcal B$. We claim
$$
 \#\{\text{exceptional }X\}\le
 \mathbf1_{b>0}\lceil u/2\rceil. \tag{4}
$$
Such an $X$ has a private pair, hence meets both fringes. It must meet $I$. Otherwise every mixed pair in $X$ is private: the hull through $0$ and a point of each fringe has step at most $a$ and crosses $I$ of length at least $a$. Thus all mixed pairs are blocked. Take the largest left and smallest right points of $X$; a member of $\mathcal A$ missing both misses every fringe point of $X$ by the segment property, a contradiction.

The truncation $X_0=X\cap[-p,u+L]$ has no private pairs, as its hull tests are unchanged and no mixed pair survives. Thus $X_0$ is an AP of step $d\le a$. Write
$$
 H=\lfloor u/d\rfloor,\quad h=H+1,\quad
 k=\lfloor a/d\rfloor\ge1,\quad T=\lfloor(u+L)/d\rfloor\ge H+2k .
$$
The first positive grid point in $I$ is $hd$, and it belongs to $X_0$. For every right point $v$ of $X$, the hull through $0,hd,v$ is contained in $X$. Its first positive point is at most $hd$, hence lies in $X_0$, so it is a multiple of $d$. This proves $d\mid v$.

Use units of $d$ from now on. Since $X$ is not an AP, there is a first gap on the positive side. Let $e$ be the end of the initial run $0,1,\ldots,e$ and $y$ the next point. Then $e\ge h,\ y>T$ and $G=y-e\ge2$. For each $h\le z\le e$ the pair $\{z,y\}$ is not mixed. Its hull with zero includes $y-\gcd(y,z)$, giving
$$
 \gcd(y,z)\ge G\quad(h\le z\le e). \tag{5}
$$
In particular $2\le G\le h$, so $H\ge1$.

Here is the elementary restriction on (5). If $y>2h$, then necessarily $(h,y,e)=(2,6,4)$. Indeed $e\ge y-h$. For odd $y$ the integer $(y-1)/2$ is coprime to $y$ and lies in $[h,e]$; for $4\mid y$ use $y/2-1$. For $y\equiv2\bmod4$ and $y\ge2h+4$ use $y/2-2$. In the remaining case $y=2h+2\equiv2\bmod4$, $\gcd(y,h)=2$ forces $G=2,\ e=2h$; if $h\ge3$ then $y/2+2=h+3\le e$ is coprime to $y$. This leaves only $h=2$.

If $y\le2h$, then $H+2k<y\le2H+2$, and $k\ge H\ge1$ forces $k=H=1$, hence $(h,y,e)=(2,4,2)$. In either case $H=1$, so $u/2<d\le u$. For each such $d$ there is at most one exceptional member: for the same $y$ two of them would share the private pair $\{d,yd\}$, and if the two values of $y$ differ they would share $\{d,4d\}$ private for the case $y=4$. There are $\lceil u/2\rceil$ possible steps. This proves (4).

## 4. A rectangle count reserving all mixed pairs

For each step $d$ of an AP in $Z$, use coordinates divided by $d$. Such members are intervals $[-l,r]$ with $l+r\ge3$. Let $P,R$ be the largest left and right reaches on this line and put $H=\lfloor u/d\rfloor,\ T=\lfloor(u+L)/d\rfloor$. We call a pair of nonzero coordinates *primitive* if their absolute values are coprime. We count only primitive bad pairs; in original units their gcd is $d$, so different lines use disjoint slots. No such covered pair can be private for any non-AP member.

**Rectangle lemma.** The number of AP members on the line is at most the number of their covered primitive bad pairs outside $\mathcal B$ plus $\mathbf1_{P\ge2}$. When $R>T$ and $P+H>0$ no extra unit is needed.

*Proof.* Fill the rectangle of *existing* reaches $0\le l\le P,\ 0\le r\le R,\ l+r\ge3$. All same-sign pairs in it were already covered, because the largest reaches on both sides occur. Any newly covered opposite-sign pair $\{-i,j\}$ that is bad has $i+j\ge3$ and its cell $(i,j)$ was absent. Thus the number of new pairs is at most the number of added cells. To bound the original excess from above, it suffices to bound it in the full rectangle.

Let $M(v,w)$ count coprime pairs in $[1,v]\times[1,w]$ and $F(v)=\sum_{j=3}^v\varphi(j)$, with empty sums zero. There are
$$
 D(P,R)=\#\{(l,r):0\le l\le P,\ 0\le r\le R,\ l+r\ge3\}
$$
cells. The primitive bad-pair supply in the full rectangle, before exclusions, is
$$
 U_0=F(P)+F(R)+M(P,R)-\mathbf1_{PR>0}.
$$
Indeed, a primitive same-sign pair is good only at $\{1,2\}$ up to sign, and a primitive opposite-sign pair only at $\{-1,1\}$.

If $R\le T$ or $P+H=0$ there are no mixed pairs. In fact $D-U_0\le\mathbf1_{\min(P,R)\ge2}$. For $\min(P,R)\le1$ take, up to reflection, $P\le1$: cells $(0,r)$ for $r\ge3$ use $\{1,r\}$ and cells $(1,r)$ for $r\ge2$ use $\{-1,r\}$. For $P,R\ge2$, use $F(v)=(M(v,v)-3)/2$ and
$$
 M(v,w)\ge (13/25)vw. \tag{6}
$$
The union bound over common prime factors gives (6), since the sum of reciprocal prime squares through 13 plus $1/26$ is less than $12/25$; the tail over odd integers from 15 is bounded by telescoping $1/(j^2-1)$. With $S=P+R$ this gives $U_0-D\ge S^2/100-S+1$, nonnegative for $S\ge100$. Smaller values are covered by the finite check below.

If $R>T$ and $k=P+H\ge1$, then $T\ge2P+3H$. Discard **all** mixed pairs, not just those in $\mathcal B$. The supply becomes
$$
 U=F(P)+F(R)+M(P,T)-\mathbf1_{P>0}-M(H,R)+M(H,T).
$$
This is nondecreasing in $T$, so it suffices to take $T=2P+3H$. With $F(v)\ge(13/50)v^2-3/2$ also for $v=0,1$, and $M(H,R)-M(H,T)\le H(R-T)$, we obtain
$$
 \begin{aligned}
 U-D&\ge \tfrac{13}{50}(P^2+R^2)+(\tfrac{13}{25}P+H)T-kR-(R+P)-5\\
 &\ge \tfrac{13}{50}R^2+\tfrac{13}{10}k^2-kR-(R+k)-5\\
 &\ge \tfrac3{100}(R+k)^2-(R+k)-5.
 \end{aligned}
$$
The last quadratic comparison follows by completing the square ($23R^2-106Rk+127k^2\ge0$). This suffices when $R+k\ge40$.

For transparency the remaining integer checks are exactly the following loops, with $D,F,M$ as defined above; the attached verifier implements them with integer operations.
~~~text
for P,R >= 2 with P+R < 100:
    assert D(P,R) - U0(P,R) <= 1
for P,H >= 0 with k=P+H >= 1:
    T = 2*P+3*H
    for T < R < 40-k:
        assert D(P,R) - U(P,H,T,R) <= 0
~~~
The second loop may stop at $k=12$, since $R\ge2k+1$ and $R+k<40$. This proves the lemma. $\square$

## 5. Assembly

Each nonexceptional non-AP member spends a distinct private pair outside $\mathcal B$. Each AP line spends disjoint slots outside $\mathcal B$ by the rectangle lemma, with at most one extra member for a step $d$ with $2d\le p$. Combining (3) and (4) proves the first inequality in (1). If $b=0$ the extra term is at most $\lfloor p/2\rfloor$. If $b>0$ it is at most $\lceil a/2\rceil$, and $N-1=a+L+b\ge3a+1$; for every integer $a\ge0$, $\lceil a/2\rceil\le\lfloor(3a+1)/4\rfloor$. This proves the second inequality. $\square$

The key distinction is between pairs spent on the members missing the center and pairs spent on centered members. The argument does not assume that different AP steps supply separate inventories of **all** pairs: it uses their primitive pairs only. It does not assume that large sets missing the center are intervals; private fringe points in (2) are needed for precisely that reason.

## Context and limitations

- [Erdős problem 272](https://www.erdosproblems.com/272); T. Szabó, *Intersection properties of subsets of integers*, European Journal of Combinatorics 20 (1999), 429–444, [DOI](https://doi.org/10.1006/eujc.1997.0176).
- Z. Yang, [arXiv:2607.23004](https://arxiv.org/abs/2607.23004), especially §§3–5 for centered primitive-pair accounting and private pairs.
- A. Albayrak, [An endpoint dichotomy ...](https://aixiv.online/abs/2612.04041), v4.1 dated 12 Dec 2026. In contrast to a restriction on the two endpoint-avoider cores or on the maximum intersection size, (1) concerns one center and a long **one-sided** interval.
- Li Xiang, [Erdos272, commit c919139](https://github.com/lixiang90/Erdos272/tree/c9191399940f0fd6fc38039ff8ee2496eb8a9b3e), reports the unrestricted value for $N\ge736$. The present result applies, under its hypothesis, also to smaller orders. We have not recompiled those Lean proofs. No claim of exhaustive novelty or of solving all remaining orders is made.
