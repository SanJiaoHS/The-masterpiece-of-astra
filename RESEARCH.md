# How evenly can a hexagon be cut?

Optimal partitions, ties and small area gaps on the triangular lattice

Research note   /   14 December 2026   /   Draft for review

A regular hexagon of side 15 contains 1,350 elementary triangles. Cut along grid lines into three convex pieces. No two pieces may be congruent, even after reflection. The ideal area per piece is 450. The best attainable areas are 440, 451 and 459. Would a fourth piece bring the largest and smallest areas closer together?

![Figure 1. At side 15 the minimum gap rises from 19 for three pieces to 26 for four. Labels give areas in elementary triangles.](figures/start.png)

### Main results

For three pieces, at most two optimal partitions survive the symmetries of the board. About 21.13% of side lengths have two. A much rarer tie pairs a T-shaped cut with two parallel chords. The first two side lengths where this happens are 95 and 694,792,635.

For four pieces, this note gives an exact algorithm using $O(\log n)$ integer operations. It examines a bounded number of candidates, independent of side length $n$. The lower growth exponent of the optimal gap is $1/2$ in each nonzero residue class modulo 4 and zero in the remaining class. A counting theorem quantifies how often small gaps occur.

With the number of pieces free, a construction in three rhombi gives an upper bound of $(9.780+o(1))n^{5/6}$. The existence of a partition with gap zero remains unresolved here.

The starting point is Roldán’s preprint [1]. Sections 1–4 study three pieces, Sections 5–14 study four, and Section 15 treats unrestricted partitions. Sections 16–17 give checks, limitations and sources. The proofs in this draft have not been peer reviewed.

## 1. Three numbers for three pieces

### Model and prior work

Take unit basis vectors at an angle of 60 degrees. Write a lattice point as $(u,v)$ and set $z=-u-v$. The hexagon $H_n$ is given by $|u|,|v|,|z|\leq n$. A grid line fixes one of the three coordinates at an integer. Each piece is a convex union of elementary triangles. Pieces may share boundary points and must have disjoint interiors. The area unit is one elementary triangle, so the board has area $6n^2$. A full chord is the entire intersection of the board with an interior grid line. A T has a second cut ending in the interior of that chord.

Write $D_r(n)$ for the least possible difference between largest and smallest areas, called the defect, among partitions into exactly $r$ pairwise noncongruent pieces. The pieces cover the board. Count partitions up to rotations and reflections of the entire board. The pieces carry no labels.

Roldán proposed the three-piece minimum in Conjecture 6.3 of [1]. TrureTuring reports a Lean proof [2]. We derive a convenient equivalent formula while keeping track of equality cases, using Theorem 1, Lemma 4.5, Proposition 4.6 and Lemma 6.4 of [1].

### The first chord

Direct enumeration gives $D_3(2)=6$ and $D_3(3)=8$. For $n\geq4$, put $x=\lfloor\sqrt{3}\,n\rfloor$ and $s=2x+1$. A chord of length $k$ cutting off $m=k-n$ rows, $0<m<n$, leaves an outer trapezoid of area $k^2-n^2$. Define

$$
e_k=k^2-3n^2,\qquad r_k=\min_{j\in\mathbb{Z}}|m-4j|,\qquad g_k=(3n-k)r_k.
$$

$$
T_k=\max\{g_k,(3|e_k|+g_k)/2\},\qquad D_3(n)=\min\{T_x,T_{x+1},s\}.
$$

The term $s$ is a cutoff. The parallel partition can have a larger defect if a T wins outright. Fix the top trapezoid above $v=h=2n-k$. By reflection the stem of a T can be written as $u=w$, with $-n<w<m$. For $0\leq w<m$, the signed difference of the other two areas is $G=(3n-k)(m-4w)$ by [1, Lemma 6.4]. For $w<0$ it exceeds its value at zero. The defect $\max\{|G|,(3|e_k|+|G|)/2\}$ increases strictly with $|G|$. Thus $w$ must be a nearest integer to $m/4$. There are two choices exactly when $r_k=2$.

These choices are admissible. The piece with $u\geq w$ is a pentagon with one side longer than $n$. For $w>0$ the other piece is a pentagon with two such sides. At $w=0$ it is a quadrilateral with two sides of length $n$, whereas the top trapezoid has only one.

For $n=15$ we get $x=25$, $T_{25}=95$, $T_{26}=19$ and $s=51$. The winning cuts are $v=4$ and then $u=3$ in the lower part, as in Figure 1.

## 2. At most two optimal partitions

### Eliminating longer and shorter chords

Write $a=3n^2-x^2$ and $b=(x+1)^2-3n^2$, so $a+b=s$. Cut off opposite trapezoids with chord lengths $x,x+1$. They differ in size, and the middle piece is a hexagon. The deviations from the mean are $-a,b,a-b$. Their range is at least $s$, with equality precisely when $a,b\geq s/3$.

Since $x\geq3n/2$, we have $g_x,g_{x+1}<s$. If $\min(a,b)<s/3$, the corresponding T beats $s$. Otherwise the parallel cuts attain $s$. This proves the cutoff assertion.

A deviation $e$ forces the other two deviations to average $-e/2$, so the range is at least $3|e|/2$. A piece of at least $n$ full rows forces a range of at least $3n^2/2>s$. Chords shorter than $x$ or longer than $x+1$ have $|e_k|>s-2$, which also suffices. Every admissible Y has defect at least $12n-5$ by [1]. The three-piece classification now leaves just the candidates in Section 1.

### Counting symmetries

If two chords run across the board, their outer trapezoids must have distinct lengths. They must also face opposite directions. At 60 degrees between outward normals, the two caps overlap near a common corner. At 120 degrees, two coordinates can be chosen to exceed positive thresholds whose sum is $4n-2x-1<n$. Again the interiors overlap. Thus the parallel choice contributes one orbit.

In a T the full chord and its lone cap are intrinsic. Once the cap is at the top, the only nonidentity symmetry preserving it exchanges $u$ and $z$, swapping the two stem directions. Choosing $u=w$ removes that ambiguity. Distinct $(k,w)$ give distinct orbits.

### Can both T values win?

Put $j=(x-n)\ \mathrm{mod}\ 4$ and $L=3n-x$. For $j=0,3$, one $g$ vanishes. If the two T values agree and the nonzero $g$ is the winning maximum in its own formula, then $a+b\leq g/3+2g/3<s$. Otherwise equality reduces respectively to $18n^2-6x^2=5x+3n+2$ or $18n^2-6x^2=7x-3n+3$. Substitution of $x\equiv n$ or $n-1$ modulo 4 gives a discrepancy of 2 in each equation.

For $j=1,2$ and $n\geq9$, we have $g_x+g_{x+1}\geq3L-2>s$ since $9n-5x>3$. Both T values being at most $s$ would imply $3s+g_x+g_{x+1}\leq4s$. For $n=4,5,6,7,8$, the pairs $(T_x,T_{x+1})$ are $(24,5),(20,9),(12,23),(9,41),(40,20)$, respectively. Finally, when $r_k=2$, the equation $3|e_k|+g_k=2s$ is impossible modulo 3 for either $k$. A double T placement cannot tie the parallel partition. This proves the two-orbit bound. In fact all optima at a given $n$ have the same multiset of areas. The two nearest stem positions swap the residual areas. In a tie with parallel chords, the common cap has an extreme area since $g_k<s$. The range $s$ fixes the opposite extreme and the total fixes the third area.

## 3. Same area list, different cuts

![Figure 2. The top row has side 8 and the stem moves by one unit. The bottom row has side 95 and the cut pattern changes. In each row the two partitions have the same multiset of areas.](figures/ties.png)

### A T and two parallel chords

A tie requires $3a+g_x\geq2s$ and $3b+g_{x+1}\geq2s$, with one equality. Their sum rules out $j=0,3$. Section 2 leaves only the first equality for $j=1$ or the second for $j=2$. Completing the square gives $U^2-3V^2=6$, respectively with

$$
(U,V)=(18n+3,6x+5),\qquad (U,V)=(18n-3,6x+1).
$$

All positive solutions are $U_i+V_i\sqrt{3}=(3+\sqrt{3})(2+\sqrt{3})^i$, $i\geq0$. Indeed, for $V\geq3$ multiplication by $2-\sqrt{3}$ gives a smaller positive solution. Check $V=1,2$ directly. Modulo 72 the map $(U,V)\mapsto(2U+3V,U+2V)$ returns to its initial pair after 12 steps. Only indices $2,5,8,11$ give integral $n,x$. The branches are second, first, second, first, and the values of $j$ are $1,1,1,3$. Only $i\equiv5\ (\mathrm{mod}\ 12)$ survives.

Conversely, these solutions have $n<x<2n$ by $3V^2=U^2-6$ and $U\geq1713$. Now $3a=5x+2-3n$ implies $0<a<s$, so $x$ is the required floor. The other T exceeds $s$, proving a tie. The first three side lengths are 95, 694,792,635 and 5,072,543,460,409,975.

## 4. How often is the optimum unique?

### A rotation on the unit interval

Let $t=\{\sqrt{3}\,n\}$ denote the fractional part and put $\eta=(\sqrt{3}-1)/2$, $r=r_x$, $r'=r_{x+1}$. Then $a/s=t+O(1/n)$, $b/s=1-t+O(1/n)$ and $L/s=\eta+O(1/n)$. Parallel chords win precisely when both T values are at least $s$. Up to endpoint errors of order $1/n$, this means

$$
\frac{2-r\eta}{3}\leq t\leq\frac{1+r'\eta}{3}.
$$

The four values of $j$ correspond to $(r,r')=(0,1),(1,2),(2,1),(1,0)$. Only the middle two give nonempty intervals, each of length $\eta-1/3$. By equidistribution of irrational rotations [5], $\{n(\sqrt{3}-1)/4\}=(j+t)/4$ is uniform. Enlarging and shrinking each interval by a fixed tolerance, then sending that tolerance to zero, removes the endpoint errors.

![Figure 3. Each row fixes the residue j. The bands show limiting winners as the fractional part t varies. The exact formula resolves the moving endpoints.](figures/phase.png)

In rows 0 and 3 the limiting T values cross at $t=1/2+\eta/6$ and $t=1/2-\eta/6$, respectively, by equating their linear parts. The natural density of side lengths admitting optimal parallel cuts is $(3\sqrt{3}-5)/12$. For two optimal T placements we need $r_k=2$ on the winning side. This is the right band of row 1 or the left band of row 2, each of length $(2-2\eta)/3$. The side lengths in Section 3 grow exponentially with the index, so their density vanishes. The density of nonunique optima is therefore

$$
\frac{1-1/\sqrt{3}}{2}=0.2113248654\ldots
$$

For $4\leq n\leq10^6$ the integer formula gives 211,326 double optima. Just one pairs a T with parallel chords. Parallel chords win 16,345 times in total. The positive density of equality with the cutoff also gives $\limsup D_3(n)/n=2\sqrt{3}$.

## 5. An exact algorithm for four pieces

### Scope

Roldán [1, Proposition 7.1] classifies four-piece networks into those containing a full chord, two Y junctions, a Y and a T, and a windmill. She rules out four equal areas and constructs defect 2 when $n=2m$ and $k^2-10m^2=1$. Public TrureTuring records [3] address defect 1, lower bounds below $n$, and the classification of defect 2. Here the goal is the minimum for every $n$, including cases where it exceeds $n$.

**Proposition 1.** For every $n\geq2$ the algorithm in Sections 5–9 returns $D_4(n)$ and a realizing partition. It uses $O(\log n)$ arithmetic operations and comparisons on integers of $O(\log n)$ bits. This counts an integer product or division as one operation.

![Figure 4. Representatives of the three candidate families. From left to right, a central chord, a cap followed by two cuts, and a cap followed by a Y.](figures/forms.png)

### A guaranteed upper bound

Let $A=3n^2/2$ be the mean area. Define

$$
\delta(n)=\min_{k\in\mathbb{Z}}|2k^2-5n^2|,\qquad U_0=\max\{\delta(n),nc_j\},
$$

$$
j=n\ \mathrm{mod}\ 4,\qquad(c_0,c_1,c_2,c_3)=(0,1,2,1).
$$

Bisect the hexagon by a central chord. In one half, a parallel cut isolates a trapezoid with $k$ minimizing the expression for $\delta$. In the other, a transverse cut gives a parallelogram of area $2n(n-b)$ with $b$ a nearest positive integer to $n/4$. The difference within this half is $n|n-4b|$. Each pair averages $A$. The three trapezoids have parallel side pairs $(n,k),(k,2n),(b,n+b)$, all distinct. This realizes $U_0$.

For $n\geq5$ and $4\nmid n$, we may also cut both halves transversely at $b=\lfloor n/4\rfloor$ and $b+1$. The two parallelograms differ, as do the two trapezoids. The defect is $3n$ for odd $n$ and $2n$ for even $n$. Let $U$ be the better available bound.

## 6. Excluding networks without a chord

### The area window

Put $M=5n^2/2$ and $k=\lfloor\sqrt{M}\rfloor$. If $M\leq k^2+k$, then $\delta(n)\leq2k$. Otherwise $M\geq k^2+k+1/2$, so $\delta(n)\leq2k+1$. In either case the bound is strictly below $\sqrt{10}\,n$ and hence so is $U$. For defect at most $U$, the zero sum of the four deviations puts each area in

$$
[B_-,B_+]=[A-3U/4,A+3U/4].
$$

First suppose $n\geq100$. Then $1.476n^2<B_-\leq B_+<1.524n^2$. The geometric classification and sector formulas below come from [1, Proposition 7.1, Lemma 7.2 and Propositions 4.2–4.3].

### Two Y junctions

The two outer areas are $\Phi(l,m)$ and $\Phi(l+d,m+d)$, where

$$
\Phi(l,m)=2lm-(l-n)_+^2-(m-n)_+^2,\qquad x_+=\max(x,0).
$$

To see the parameters, take junctions $(p,q,-p-q)$ and $(p+c,q,-p-q-c)$ with $c\geq1$. The first pair is $(n+p,n+p+q)$. After swapping entries the second pair adds $d=2n-c-l-m$ to each. If $d=0$, reflection identifies the outer pieces. By choosing the smaller pair first we have $d\geq1$ and $l+m\leq2n-2$. Increasing both entries increases area along this diagonal, as is immediate from the positive-part formula.

If both entries are below $n$, the first step adds $2(l+m+1)>U$, by $2lm\geq B_-$ and the arithmetic-geometric mean inequality. For $m<n\leq l$ the increment is $2m+2n+1$. To stay below or equal to $U$ requires $m<0.582n$.

For fixed $m$ the maximum over $l$ is at $n+m$. If $m\leq n/2$, this gives at most $2nm+m^2\leq1.25n^2$. Otherwise $l\leq2n-m<n+m$ and

$$
\Phi(l,m)\leq\Phi(2n-m,m)=2n^2-3(n-m)^2<1.476n^2.
$$

Both possibilities violate the area window.

### A Y and a T

Two entire Y sectors survive. Normalize the apex as $(p,q,-p-q)$ with $p,q\geq0$ and $p+q<n$. The successive area differences in increasing order are $q(6n-4p-3q)$ and $2p(3n+q)$. Equal-area sectors are congruent by reflection. The second difference exceeds $U$ if positive, and the first exceeds $2nq$ if $q>0$. Thus only the smallest and middle sectors with $q=1$ could survive. But then $p\geq(6n-3-U)/4>0.70n$, and the smallest sector has area $2(n-1)(n-p-1)<B_-$.

## 7. The windmill and the chord cases

### Windmill

Let the central triangle have side $s$. We have $s^2\geq B_->n^2$. After a symmetry its three coordinates are bounded below by $-a,-b,-c$ with $a+b+c=s$. Its vertices are interior, so the pairwise sums are smaller than $n$ and all three parameters are positive. Extending the sides cyclically gives outer areas $F(a,b),F(b,c),F(c,a)$, where

$$
F(a,b)=2(n-a)(n+b)-b^2.
$$

Indeed, $u\leq-a,\ v\geq-b$ gives a parallelogram with a corner of side $b$ removed. Rename the largest parameter $a$ and the smallest $b$. In cyclic order $a,b,c$ we have $F(b,c)-F(a,b)\geq2(n+b)(a-b)$. For order $b,a,c$ we have $F(b,a)-F(a,c)\geq2(n+c)(a-b)$. Insert $F(b,b)$ and $F(b,c)$ respectively, using monotonicity in the second argument when the sum of arguments is below $n$.

Thus $a-b\leq1$. If all parameters coincide the outer pieces are congruent. Otherwise two parameters coincide and both $F(a,b)$ and $F(b,a)$ occur. Their difference in absolute value is

$$
4n-a-b\ \geq\ 4n-(2s+1)/3\ >\ U,
$$

using $s<1.235n$ and $n\geq100$. This excludes the last network without a full chord.

### The finite range

For $3\leq n<100$, insert the exact $U$ in the inequalities. Set $J=6n^2-3U$, $b_0=\lfloor(U-1-2n)/2\rfloor$ and $p_0=\lceil(6n-3-U)/4\rceil$. The function check_small_exclusions verifies

$$
4n^2<J,\qquad (U-2)^2<2J,\qquad 8(n-1)(n-p_0-1)<J,
$$

$$
b_0\geq1\ \Longrightarrow\ b_0\leq n-2,\quad 4\Phi(\min(2n-2-b_0,n+b_0),b_0)<J.
$$

The second line maximizes over $l$ first. As $m$ increases, the maximum is first $2nm+m^2$, then $\Phi(2n-2-m,m)$, increasing on each respective interval. For each integer $n<s<3n/2$ with $4s^2$ within $3U$ of $6n^2$ and $3\nmid s$, check $4n-\lfloor(2s+1)/3\rfloor>U$. These finite checks all pass. The case $3\mid s$ with spread at most one forces equality.

### Two allocations across a chord

If each side holds two pieces, one step away from the center makes the side totals differ by at least $2(4n-1)$, forcing defect at least $4n-1>U$. Hence the chord is central. Otherwise the lone piece has area below $3n^2$ and is an outer trapezoid, called a cap. For $n=2$ direct enumeration of convex covers of the 24 cells gives $D_4(2)=4$. Every convex grid piece is an intersection of the six supporting half-planes, so enumerating all coordinate bounds suffices.

## 8. Bounding the search

### Straight cuts

Assume $n\geq3$. For a central chord, try a cut in each half. For a lone cap, try every integer $n<k<2n$ with $k^2-n^2\in[B_-,B_+]$. There are at most three, since consecutive squares differ by more than $2n$ and the window width is $3U/2$. Place the cap above $v=h=2n-k$ and write $R=H_n\cap\{v\leq h\}$.

Three convex pieces in $R$ have at most one interior junction. Two common junctions would make their joining segment common to all three pieces by convexity, which is impossible. Three rays at a junction either include an opposite pair or form angles of 120 degrees. An opposite pair gives a chord. Without a junction each interface runs to the boundary. Thus two successive straight cuts and a Y exhaust the options.

Fix a direction and which side is a single piece. Require its area to lie in the window, and the remaining area to accommodate the other pieces. The retained area varies monotonically, so binary search locates the start of the range.

Parallel section lengths of a convex polygon form a concave function. At any feasible cut, on at least one side no section is longer. Both sides have area above $n^2$, the coordinate span is at most $2n$, and area equals twice the integral of section length. Thus the cut has length at least $n/4$. Between two feasible integer levels the area increases by at least $n/2$ by concavity. Each oriented choice has at most ten feasible levels.

### Y coordinates

For $n<128$ enumerate the interior lattice points of $R$. Otherwise the area window gives $0.40n\leq h\leq0.44n$ and all areas strictly between $1.48n^2$ and $1.52n^2$. Reflection exchanging $u,z$ lets us fix one orientation. Write the apex as $(p,-t,q)$ with $q=t-p$. Two sectors are

$$
W_1=R\cap\{u\geq p,\ v\leq-t\},\qquad W_2=R\cap\{v\geq-t,\ z\leq q\}.
$$

If $p\leq0$ and $t\leq0.24n$, then $W_1$ has area at least $1.52n^2$. If $p\leq0$ and $t>0.24n$, then $q>0.24n$ and $W_2$ has area at least $[2(0.40+0.24)(1+0.24)-0.24^2]n^2$. Both bounds follow by inclusion at the specified thresholds. Thus $p>0$. If $t\leq0$ then $W_2$ has area at most $2hn$, too small.

![Figure 5. A surviving Y at side 140. The highlighted point is the only interior junction of the three pieces below the cap.](figures/apex.png)

## 9. A one-dimensional search for the Y

Now $p,t>0$, so $W_1$ is a parallelogram of area $2(n-p)(n-t)$. Put $P=n-p$, $X=n-t$ and $L=n+h$. Then $P,X\geq0.74n$. If $q\leq0$, then $t\leq p$ and $PX\geq0.74n^2$ gives $t<0.15n$. Hence $W_2$ has area at most $2(h+t)n<1.18n^2$. We conclude $0<p<t$ and $h+q<n$.

In $(v,z)$ coordinates, $W_2$ is a parallelogram minus a triangular corner of side $t$, of area $2(h+t)(n+q)-t^2$. Adding and using $q=P-X$ gives

$$
|W_1|+|W_2|=X^2+2L(P-X)+n^2+2nh.
$$

Replace $P$ on the right by $3n^2/(4X)$ and subtract $3n^2$ to define

$$
G(X)=X^2+2L\left(\frac{3n^2}{4X}-X\right)+2n(h-n).
$$

The single-area window implies $|P-3n^2/(4X)|\leq3U/(8X)$. Thus on $0.74n\leq X\leq n$ every candidate satisfies the first bound below, and the derivative satisfies the second throughout the interval.

$$
|G(X)|\leq3U/2+3UL/(4X)<3U,\qquad G'(X)=2X-2L-3Ln^2/(2X^2)\leq-2.9n.
$$

The permitted interval has length at most $6U/(2.9n)<7$, so it contains at most seven integers. Binary search for the first $G(X)\leq3U$ and continue until $G(X)<-3U$. For each $X$, the condition $B_-\leq2PX\leq B_+$ leaves at most four integers $P$. The code compares integers after multiplying by $2X$.

### A numerical example

At $n=140$ take $k=221$. The region below the cap contains 43,801 interior lattice points. Here $U=318$ and the integer window is $[29162,29638]$. The only surviving values of $X$ are 107, 108 and 109. Six apices reach the polygon check. The winner in Figure 5 has $P=136$, $X=108$ and defect 311.

### Correctness and cost

Check that every candidate consists of four nonempty pieces in the window and reject congruent pairs. The solver compares all pairwise squared vertex distances in cyclic and reversed cyclic orders. Each polygon has at most six vertices. Clipping and the shoelace area formula take constant work on integers.

Every optimum belongs to a listed family, and every accepted partition is feasible. For $n\geq128$ even the crude bound $30^2+3(60\cdot30+28)=6384$ suffices for the candidates scored. The smaller orders form a fixed finite range. Integer square roots and the bounded number of binary searches cost $O(\log n)$ operations. This proves Proposition 1.

## 10. Why the residue modulo four matters

**Proposition 2.** Fix $\varepsilon>0$. For all sufficiently large $n$, if $D_4(n)\leq n^{1/2-\varepsilon}$, then $4\mid n$ and $D_4(n)=\delta(n)$. Conversely, if $4\mid n$ and $\delta(n)\leq n^{1/2-\varepsilon}$, the central construction realizes the optimum for all sufficiently large $n$.

### Two pieces on each side

Suppose the defect $D$ is $o(n)$. With a central chord, if both halves use parallel cuts, the outer trapezoids are either congruent or differ in area by at least $2n+1$.

For a transverse cut, reflect a half into $v\geq0$ and choose the cut as $u=c$. When $c\geq0$ one piece is a triangle of area at most $n^2$, too small. When $c=-b<0$ one piece is a parallelogram of area $2n(n-b)$, as in [1, Lemma 7.3]. If both halves use transverse cuts, the parallelograms have areas differing by a multiple of $2n$. Equality would make them congruent.

Thus exactly one half must use a transverse cut. Its two pieces differ by $n|n-4b|=o(n)$, forcing $n=4b$. In that case the best parallel cut gives $D=\delta(n)$. We next show why a lone cap with three pieces on the other side cannot produce a competing defect below the stated threshold, unless the same partition also has a central chord.

The same argument explains the finite lower bound in [3]. For $n\geq3$ an optimum below $n$ has each area above $n^2$. With a central chord it has defect at least $\delta(n)$. With a lone cap its deviation is at least $\delta(n)/2$ and at most $3D/4$. Hence $D_4(n)\geq\min\{n,\lceil2\delta(n)/3\rceil\}$.

### Simultaneous approximation

Let $\kappa=\sqrt{5/2}$, $K=\mathbb{Q}(\sqrt{10})$, $H=2-\kappa$ and $\tau=D/n$. A cap of area within $3D/4$ of the mean forces

$$
k=\kappa n+O(\tau),\qquad h=Hn+O(\tau).
$$

Suppose some other integer position satisfies $b=\beta n+O(\tau)$ for a real algebraic number $\beta$ outside $K$. Then $1,\kappa,\beta$ are linearly independent over the rationals. Schmidt’s simultaneous approximation theorem [6] implies that for every $\eta>0$ only finitely many positive integers $n$ satisfy

$$
\max\{\|n\kappa\|,\|n\beta\|\}<n^{-1/2-\eta}.
$$

Here $\|x\|$ denotes distance to the nearest integer. A statement for primitive vectors suffices by clearing the common factor. Each fixed primitive rational vector admits only finitely many multiples with this error bound.

Take $\eta=\varepsilon/2$ to absorb constants. For defect below the threshold, it remains to exhibit one such $\beta$ for every other configuration. Only finitely many choices will be needed.

## 11. A second independent coordinate

Normalize lengths by $n$ and areas by $n^2$. Write $\xi=D/n^2$ and $h'=h/n=H+O(\xi)$. All piece areas are $3/2+O(\xi)$. Consider a straight cut splitting one piece from the rest of $R$. If parallel to the cap, it either isolates the opposite cap, necessarily congruent at defect $o(n)$, or forms a strip with the first cap. In the latter case the new chord divides the original partition two against two, already covered by Section 10. By reflection any oblique cut may be taken as a line of constant $u$.

### Singleton on the left

The area left of $u=0$ is $1+2H+O(\xi)>3/2$. The cut therefore has the form $u=-l$, with $l>0$. The left area is $(1-l)^2+2h'(1-l)$. Completing the square gives

$$
1-l+h'=\sqrt{8-4\kappa}+O(\xi).
$$

Multiplying the left side by $n$ gives an integer. The norm of the radicand in $K$ is 24, which is not a rational square. Hence its square root lies outside $K$. Throughout, the norm means the product of an element and its quadratic conjugate.

### Singleton on the right

Write the cut as $u=w$. The limiting right areas at $w=0$ and $w=1-H$ are $3-(1-H)^2$ and $(1+H)^2-1$, on opposite sides of $3/2$. Eventually $0<w<1-h'$. The right area is $2(1+h')(1-w)-(h')^2$, subtracting a triangular corner from a parallelogram. Solving gives

$$
w=W+O(\xi),\qquad W=(4\kappa-1)/13.
$$

The remaining region has $u\leq w,v\leq h'$. If the last cut again fixes $u$, its left piece gives the preceding case. If it fixes $v=-r$, the bottom piece has area $(1-r+w)^2-w^2$ near the desired position. Thus $1-r+w$ approximates $\sqrt{3/2+W^2}$ with error $O(\xi)$. The norm of the radicand is $2049/676$, again not a rational square.

Finally, if the cut fixes $z=c$, the corner $z\leq c$ is a triangle of side $c+w+h'$. This length approximates $\sqrt{3/2}\notin K$. In both cases the length multiplied by $n$ is integral.

To check the geometry, the limiting positions are $r=1+W-\sqrt{3/2+W^2}\in(0.11,0.13)$ and $c=\sqrt{3/2}-W-H\in(0.39,0.40)$. We have $0<r<1$ and $c+W,c+H,W+H<1$, placing the endpoints strictly on the intended sides. Strict area monotonicity makes each limit unique. Taking square roots locally preserves the $O(\xi)$ error.

## 12. A lower growth exponent

### The Y also forces an independent coordinate

Return to the original length scale. The estimates of Section 9 hold with the actual defect $D$ in place of $U$ for a feasible partition. Divide $G(X)$ by $n^2$, write $y=X/n$ and replace $h/n$ by $H$ with error $O(D/n^2)$. Multiplication by $2y$ gives $f(y)=O(D/n^2)$, where

$$
f(y)=2y^3-4(3-\kappa)y^2+4(1-\kappa)y+3(3-\kappa).
$$

On $[0.74,1]$, the function $f(y)/(2y)$ has derivative at most $-2.9$ and opposite signs at its endpoints. For its unique root $\beta$ in this interval the mean value theorem gives $X=n\beta+O(D/n)$.

To see that $\beta$ is outside $K$, reduce modulo 13 by sending $\kappa$ to 10, which satisfies $2\kappa^2=5$ in that field. The monic polynomial $f/2$ becomes

$$
y^3+y^2+8y+9.
$$

Its values on $0,\ldots,12$ are $9,6,11,4,4,4,10,2,12,7,6,2,1$, none zero. A root in $K$ would be integral at the prime in question since the polynomial is monic with coefficients integral there. More explicitly, its coefficients lie in the integrally closed ring $\mathbb{Z}[\sqrt{10},1/2]$, obtained by inverting 2 in the ring of integers of $K$. A root in $K$ would belong to that ring and reduce to a root modulo 13.

This completes the finite list of independent coordinates in Section 10 and proves Proposition 2. The proof gives no explicit cutoff for the exceptional side lengths.

### What is sharp on the logarithmic scale?

**Proposition 3.** Take the lower limit separately along each fixed residue class. The exponent $1/2$ in the last three classes is attainable up to arbitrarily small losses in the exponent.

$$
\liminf_{n\to\infty,\ n\equiv r\ (\mathrm{mod}\ 4)}\frac{\log D_4(n)}{\log n}=e_r,\qquad(e_0,e_1,e_2,e_3)=(0,1/2,1/2,1/2).
$$

For $r=0$ the Pell family of [1, Corollary 5.5] gives infinitely many partitions of defect 2, and defect zero is impossible. Indeed $k+m\sqrt{10}=(19+6\sqrt{10})^i$ gives even $m$ and $n=2m$. For the other classes Proposition 2 gives the lower bound. We now construct matching upper bounds by approximating $\kappa$ and $\sqrt{3/2}$ while preserving the required grid congruences.

## 13. Prescribing the residue class

### Approximation with congruences

Let $1,\alpha,\beta$ be real algebraic numbers linearly independent over the rationals. Prescribe arbitrary fixed residues for $(n,k,l)$ modulo a fixed $m$. For every $\varepsilon>0$ and all sufficiently large $N$, integers with these residues exist in $N\leq n\leq2N$ such that

$$
|n\alpha-k|+|n\beta-l|\leq N^{-1/2+\varepsilon}.
$$

It suffices to consider $0<\varepsilon<1/4$. Set $X=N^{1-\varepsilon}$ and map all integer triples to the determinant-one lattice

$$
\Lambda_X=\{(n/X,\sqrt{X}(n\alpha-k),\sqrt{X}(n\beta-l)):(n,k,l)\in\mathbb{Z}^3\}.
$$

Take $\theta=\varepsilon/8$ and use the maximum norm. Eventually the shortest nonzero lattice vector has length at least $X^{-\theta}$. Otherwise $0<|n|\leq X$ and both errors are smaller than $X^{-1/2-\theta}$, contradicting Schmidt’s theorem. A fixed nonzero $n$ cannot work infinitely often, and a nonzero vector with $n=0$ is too long.

Minkowski’s second theorem [7] applied to the cube $[-1,1]^3$ bounds the product of the three successive minima by 1. There are three independent lattice vectors of lengths at most $X^{2\theta}$. Multiply them by $m$ and add integer combinations to the image of one triple in the desired residue classes.

Express the displacement from this image to $(3N/(2X),0,0)$ in these three vectors and round each coefficient. The error in maximum norm is at most $3mX^{2\theta}/2$. The vectors need only be independent. Returning to the original variables, the first error is $O(X^{1+2\theta})=o(N)$ and the other two are $O(X^{-1/2+2\theta})=o(N^{-1/2+\varepsilon})$. This proves the assertion.

### Turning the approximation into cuts

Take $\alpha=\kappa$ and $\beta=\sqrt{3/2}$. Together with 1 they are rationally independent. Impose $n\equiv r\ (\mathrm{mod}\ 4)$ and $4k-n\equiv0\ (\mathrm{mod}\ 13)$. Choose a compatible triple modulo 52, leaving the residue of $l$ arbitrary. Use the right cut followed by the triangular cut of Section 11 with

$$
h=2n-k,\qquad w=(4k-n)/13,\qquad c=l-h-w.
$$

Successively remove $v\geq h$, then $u\geq w$ from the remainder, then $z\leq c$. The four pieces have 4, 5, 3 and 6 sides respectively, so are pairwise noncongruent. The limiting positions lie strictly in the ranges verified in Section 11. Length errors are $O(N^{-1/2+\varepsilon})$. Areas are quadratic in lengths, so the defect is $O(N^{1/2+\varepsilon})$. This proves Proposition 3.

## 14. Counting small defects

**Proposition 4.** For every fixed $0<\alpha<1$, the number of side lengths allowing a four-piece defect at most $n^\alpha$ satisfies

$$
C_\alpha(N)=\#\{2\leq n\leq N:D_4(n)\leq n^\alpha\}\ \sim\ \frac{N^\alpha}{4\alpha\sqrt{10}}.
$$

For example, when $\alpha=1/2$ the main term is $\sqrt{N}/(2\sqrt{10})$. Central chords account for the entire main term.

### Spacing for the other cases

Take $M\leq n<2M$. If no central partition meets the threshold, Sections 10–12 provide a $\beta$ in a fixed finite set with

$$
\max\{\|n\kappa\|,\|n\beta\|\}=O(M^{\alpha-1}).
$$

The positive difference $q$ of any two such side lengths for the same $\beta$ satisfies the same bound. Schmidt’s theorem supplies a lower bound $c_\eta q^{-1/2-\eta}$ for the maximum, with the constant decreased to cover the finite exceptions. Thus the spacing is at least a constant times $M^{(1-\alpha)/(1/2+\eta)}$.

By taking $\eta$ sufficiently small, for any $\epsilon>0$ the count is $O_\epsilon(1+M^{2\alpha-1+\epsilon})$ in the block. Choose $\epsilon<1-\alpha$ and sum over dyadic blocks to obtain $o(N^\alpha)$.

### The main term from a central chord

Eventually a central chord works precisely when $n=4j$ and $\delta(n)\leq n^\alpha$. Taking square roots in $|2k^2-5n^2|\leq n^\alpha$ gives a target for $\{4\kappa j\}$ around zero on the circle. The two one-sided radii are

$$
n^{\alpha-1}/(4\kappa)+O(n^{2\alpha-3}).
$$

Thus the leading interval length is $n^{\alpha-1}/\sqrt{10}$. For a fixed interval, the hit count over any consecutive run of at most $N$ indices differs from length times run size by $O(\log N)$. Indeed, write $(19+6\sqrt{10})^i=p_i+2\sqrt{10}q_i$. The reduced fractions $p_i/q_i$ differ from $4\kappa$ by $O(q_i^{-2})$. In a run of $q_i$ terms the points differ by $O(1/q_i)$ from a rotated regular grid. Only a bounded number near the endpoints can change membership. Since $q_1=3$ and $19q_i<q_{i+1}\leq38q_i$, greedy subdivision proves the claim.

Split side lengths into geometric blocks of ratio $1+\rho$. Bound each target by the largest and smallest radii on its block. For fixed $\rho>0$ the total discrepancy is $O_\rho((\log N)^2)$, and the square-root remainders are summable. The leading upper and lower sums differ by a factor at most $(1+\rho)^{1-\alpha}$. Let $\rho$ tend to zero and sum $(4j)^{\alpha-1}/\sqrt{10}$ over $4j\leq N$ to obtain Proposition 4.

## 15. An unrestricted construction

Write $S_\triangle(n)$ for the minimum defect over all partitions with at least two pieces. Adapting the strip method of [8] to three rhombi gives the following proposed answer to Question 10.3 of [1].

$$
\limsup_{n\to\infty} S_\triangle(n)/n^{5/6}\leq9.780,\qquad S_\triangle(n)=o(n).
$$

### Choose widths across all three rhombi

Join the center to alternate vertices. Each of the three resulting rhombi has side $n$. Cut parallel to its own sides into parallelograms of integer sides $w,h$ and area $2wh$. Assume $n\geq4096$. Put $\lambda=13/8$, $C=9/5$ and $k=2\lfloor4\sqrt{n}/13\rfloor$. Write $n=km+r$, $0\leq r<k$. In rhombus $j=0,1,2$ choose the $k$ widths

$$
m\pm i,\qquad j(k/2+2)+1\leq i\leq j(k/2+2)+k/2.
$$

Increase the largest $r$ widths in each group by one. Their sum in each group is now $n$. The order within each group remains strict. The gaps between the three offset intervals absorb the correction, and negative offsets become at most zero while positive offsets stay positive. All widths are distinct globally. Since $0.58\sqrt{n}<k\leq8\sqrt{n}/13$ and $i\leq3k/2+4$, every width is between $0.60\sqrt{n}$ and $3\sqrt{n}$.

### Choose distinct heights in each strip

Let $W$ be the maximum width. Round $w/(Cn^{1/6})$ to the nearest integer, rounding halves up. Cap the result at the largest positive integer $v$ satisfying $v(2W+v+1)\leq2n$. Call the resulting number of pieces $\ell$. The width bounds ensure that both the rounded number and its cap are positive.

Divide $n-\ell(\ell-1)/2$ by $\ell$ with quotient $p$ and remainder $b$. Start with $p,\ldots,p+\ell-1$ and increase the largest $b$ entries by one. These heights are distinct and sum to $n$. The cap implies $p\geq W+1$, so the shorter side always identifies the strip and the longer side identifies the piece within it. This excludes every congruent pair.

### Estimating the defect

The cap grows at least as fast as a constant times $\sqrt{n}$, whereas the rounded number is $O(n^{1/3})$. Eventually the cap is inactive. For $z=w/\sqrt{n}$ the distance to $[\lambda-3/(2\lambda),\lambda+3/(2\lambda)]=[73/104,265/104]$ is $O(n^{-1/2})$. Using $|h-n/\ell|\leq\ell/2+1$ and rounding error at most $1/2$ gives, uniformly,

$$
2|wh-Cn^{7/6}|\leq w(\ell+2)+Cn^{7/6}/\ell\leq(z^2/C+C^2/z+o(1))n^{5/6}.
$$

The leading coefficient is convex in $z$. Twice its larger endpoint value is below 9.779221. The factor two converts a bound on deviation to one on range. The resulting constant is asymptotic.

## 16. Computational checks and open ends

### What was checked independently?

The solver clips integer polygons. A second program represents pieces by sets of elementary triangle centroids and uses set operations for partitioning. It compares shapes under all twelve lattice symmetries and translation. This program does not use the area window or the Y polynomial. For $n\geq3$ both approaches still rely on the geometric classification in [1].

| Range | Check and outcome |
| --- | --- |
| $n=2$ | Enumerated all 1,025 convex four-piece covers before imposing the congruence test. The minimum admissible defect is 4. |
| $2\leq n\leq32$ | Tested 130,541 three-piece and 35,733,543 four-piece candidates, including repeats. Minima agree. The optimal three-piece orbits also agree for $n\geq4$. |
| $128\leq n\leq512$ | Sampled 38 side lengths and 40 cap remainders. Of 3,734,191 internal Y apices, 31 met all area windows. All 31 survived the reduction. |
| $128\leq n\leq10^6$ | Nearest integers to $\kappa n$ and $\sqrt{3/2}\,n$ gave 76,912 triples satisfying the divisibility condition in Section 13. Checked side counts, individual area formulas and total area. |

### The first 9,999 tabulated side lengths

For $2\leq n\leq10000$ the complete list with four-piece defect at most 5 is

$$
(n,D_4(n))=(2,4),(3,5),(5,3),(12,2),(456,2).
$$

The table keeps one optimal four-piece partition per side length. Of these, 3,570 use a central chord, 5,137 a cap and two cuts, and 1,292 a cap and a Y. Selection order matters for ties. For $n\geq128$ in this table the largest number of candidates scored was 192, at $n=4640$.

The counts are $C_{1/2}(10000)=13$ and $C_{2/3}(10000)=56$. Of the latter, 55 admit a central construction at that threshold. The exception is $n=7327$ with defect 199.

Omitting the height cap in Section 15 at $n=4096$ produced three repeated side pairs, $(167,168)$, $(167,169)$ and $(168,169)$. With the cap, this example has 1,700 pieces with areas from 54,250 to 66,586. All widths and minimum heights were checked for every $4096\leq n\leq5099$.

### Questions left open here

Proposition 2 gives no explicit cutoff. Is there an absolute $c>0$ with $D_4(n)\geq c\sqrt{n}$ eventually for $4\nmid n$? With the number of pieces unrestricted, can the defect be bounded by a constant? Can it ever vanish?

## 17. Sources and attribution

### Relation to earlier work

The formula for the three-piece minimum is due to Roldán [1], with a public proof record [2]. The impossibility of four equal areas and an infinite family realizing defect 2 are in [1]. Project records [3] report further work on defects 1 and 2 and lower bounds for small defects. The Lean files in those records have not been rebuilt locally for this note.

The orbit count, the four-piece algorithm, the growth and counting arguments, and the adjusted strip bound are derived here. No claim of priority is made. This draft has not been formally verified.

One specific overlap is the odd-side Y divisibility argument in [4]. In the corresponding branch, in the notation of Section 9, we have $13n^2\equiv-3$, $4PX=3n^2+1$ and $2X^2\equiv8n^2+2$ modulo $L$. Hence $52PX\equiv4$ and $26X^2\equiv2$. Multiplication by $X$ and $2P$ respectively yields $L\mid4(P-X)$. In the large-side window $0<4(P-X)<L$, excluding this branch. The exact solver does not need that divisibility lemma.

### References

[1] Érika Roldán (2026). [The Sophie Taeuber-Arp Problem: Partitioning Hexagons into Non-Congruent Convex Polyiamonds](https://arxiv.org/pdf/2612.12915v1). arXiv:2612.12915v1, submitted 8 December 2026. See especially Conjecture 6.3 and Question 10.3.

[2] TrureTuring. [Roldán’s exact three-piece defect formula](https://www.trureturing.org/research/roldan-2026-taeuber-arp-conjecture-63/). Project proof record and link to the Lean source.

[3] TrureTuring. Public project discussions on [defect one](https://github.com/the-omega-institute/trureturing/issues/43989#issuecomment-7680671452), [small-defect bounds](https://github.com/the-omega-institute/trureturing/issues/44010#issuecomment-7682436221) and the [defect-two classification](https://github.com/the-omega-institute/trureturing/issues/44017#issuecomment-7682547379). Links point to specific comments in the review history.

[4] TrureTuring. [CapArithmetic.lean](https://github.com/the-omega-institute/trureturing/blob/f154618f7c1544a1f732ddfb6d0f03c776e0d5ba/D5/S3/Geometry/Polygons/Roldan/FourPiece/DefectTwo/CapArithmetic.lean), lemma odd_y_side_difference_dvd, revision f154618.

[5] Wolfram MathWorld. [Weyl’s Criterion](https://mathworld.wolfram.com/WeylsCriterion.html). Used for irrational rotations in Section 4.

[6] J.-H. Evertse. [Diophantine Approximation](https://pub.math.leidenuniv.nl/~evertsejh/dio15-1.pdf#page=6), lecture notes, Theorem 1.5. Schmidt’s simultaneous approximation theorem.

[7] Yufei Zhao. [Geometry of Numbers](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec22-25.pdf#page=21), MIT 18.225, Theorem 7.9.4. Minkowski’s second theorem.

[8] Thomas Garrison, Chris Seiler and Aliaksei Semchankau (2026). [New Upper bounds on the Mondrian Art Problem](https://arxiv.org/abs/2609.01998). arXiv:2609.01998.

The accompanying README gives commands and data definitions. The solver and both numerical verification programs use only the Python standard library.
