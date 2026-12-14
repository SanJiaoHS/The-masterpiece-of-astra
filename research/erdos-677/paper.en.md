# New prime divisors in a later block of consecutive integers

*Research note on [Erdős Problem 677](https://www.erdosproblems.com/677) · 14 December 2026 · [中文](paper.zh-CN.md)*

> AI-generated research note, not peer reviewed. A bounded literature search is summarized in [the review notes](REVIEW.md); no claim of priority is made.

## Abstract

Let two disjoint blocks each consist of $k$ consecutive positive integers. How many primes divide a term in the later block but none in the earlier one? If the later block starts at $m+1$ with $m\le k^{c\log\log k}$, where $0<c<1/(2\log 2)$ is fixed, we obtain the asymptotically sharp uniform lower bound $(1-o(1))k/\log k$. If also $m/k\to\infty$, the ratio to $k/\log k$ tends to infinity. In particular, the two least common multiples cannot be equal in this range for sufficiently large $k$. The argument tests the divisibility indicators against one Fourier mode and uses cancellation in reciprocal exponential sums over primes. A separate finite inequality restricts rational ratios between terms in any putative collision.

**Scope.** This is a partial result, not a resolution of Problem 677. We give neither a numerical threshold for $k$ nor an exclusion for unrestricted $m$. The proof is analytic; no finite computation is used to infer an asymptotic statement.

## 1. Result and context

All logarithms are natural. Put

$$
P_k(s)=\prod_{j=1}^k(s+j),\qquad M_k(s)=\operatorname{lcm}_{1\le j\le k}(s+j).
$$

Throughout, $n,m,k$ are integers, $k\ge1$, $n\ge0$, and $m\ge n+k$. Write

$$
R_k(n,m)=\#\{p>k:\ p\text{ prime},\ p\mid P_k(m),\ p\nmid P_k(n)\}.
$$

A prime $p\le k$ divides a term of every block, so this counts **all** new prime divisors. Erdős asked whether $M_k(n)=M_k(m)$ is ever possible. Such an equality forces $R_k(n,m)=0$, as does the weaker condition that every prime dividing $P_k(m)$ divides $P_k(n)$.

**Theorem 1.** For each fixed $0<c<1/(2\log 2)$, as $k\to\infty$,

$$
\min_{0\le n,\ n+k\le m\le k^{c\log\log k}} R_k(n,m)
\sim\frac{k}{\log k}.
\tag{1}
$$

Along every sequence in this range with $m/k\to\infty$,

$$
\frac{R_k(n,m)\log k}{k}\longrightarrow\infty .
\tag{2}
$$

The pair $n=0,\ m=k$ gives $R_k(0,k)=\pi(2k)-\pi(k)$, proving the upper bound in (1). For a sequence of hypothetical collisions with $k\to\infty$, (1) gives

$$
\liminf\frac{\log m}{\log k\,\log\log k}\ge\frac1{2\log 2}.
\tag{3}
$$

In particular every fixed polynomial range $m\le k^A$ is excluded eventually.

Balasubramanian, Shorey and Waldschmidt [1, §5] bounded the positions of disjoint equal-length blocks whose products have identical prime support. Danesh and Bianchetti [2, Theorem 23] give bounds on the gap and the positions under equality of LCMs. Our question here is directional: how many prime divisors of the later product are missing from the earlier one? We vary $k$ and do not need the prime powers of the two LCMs to agree. This is different from determining solutions for a given small $k$.

## 2. From a reciprocal sum to new primes

Put $e(t)=\exp(2\pi i t)$. We first state the analytic input; §3 proves it.

**Lemma 2 (reciprocal phases).** Fix $0<a<b$, $0<c<1/(2\log 2)$. Let $X\to\infty$ and let $z$ be real with $|z|/X\to\infty$ and $|z|\le X^{c\log\log X}$. Then

$$
\frac{\log X}{X}\sum_{aX<p\le bX} e(z/p)\longrightarrow 0 ,
\tag{4}
$$

where the sum is over primes. A fixed multiplicative constant in the upper bound for $|z|$ can be absorbed by increasing $c$ slightly, still below $1/(2\log 2)$.

Fix $1<a<b$ and use the unnormalized average

$$
\mathcal A_k(F)=\frac{\log k}{k}\sum_{ak<p\le bk} F(p).
$$

Its mass tends to $b-a$ by the prime number theorem. Set $u=p/k$. For $s=n,m$ define

$$
Z_s(p)=\mathbf 1_{\{p\mid P_k(s)\}}
=\mathbf 1_{[1-1/u,\,1)}(\{s/p\}).
\tag{5}
$$

Here braces denote fractional part. Indeed, the next *strictly larger* multiple of $p$ is $p(1-\{s/p\})$ above $s$, and this distance must be at most $k$. In particular a fractional part of zero does not count.

If $s/k\to\infty$ in the range of Theorem 1, then under $\mathcal A_k$ the pairs $(u,\{s/p\})$ converge in distribution, with total mass $b-a$, to $du\,dt$ on $[a,b]\times(\mathbb R/\mathbb Z)$. For the zero Fourier mode this is the prime number theorem; for each nonzero mode $h$ it follows from (4) with $z=hs$ on every subinterval, followed by step approximation in $u$. Finite sums of continuous functions of $u$ times Fourier modes in $t$ are uniformly dense in the continuous functions on this product. The boundary of the arc in (5) has area zero, so continuous upper and lower approximations give

$$
\mathcal A_k(Z_s)\ \longrightarrow\ \int_a^b \frac{du}{u}=\log(b/a).
\tag{6}
$$

**Proof of Theorem 1.** Suppose $m/k\to\infty$. To prove (2), assume instead that the left side stays bounded on a subsequence. Pass to a further subsequence on which each of $n/k$ and $(m-n)/k$ either stays bounded or tends to infinity.

*If $n/k$ stays bounded*, choose fixed $a$ so large that $ak>n+k$. Then $p>ak$ cannot divide $P_k(n)$. By (6) with $s=m$, the lower limit in (2) is at least $\log(b/a)$ for every fixed $b>a$.

*If $(m-n)/k$ stays bounded*, choose fixed $a$ with $ak>m-n+k-1$. No prime $p>ak$ can divide terms in both blocks: its positive multiple given by their difference would be too small. Again (6) gives the same lower bound.

*Suppose now that $n/k$ and $(m-n)/k$ both tend to infinity.* We use only one test function,

$$
W(p)=e((n+k/2)/p).
$$

The marginal limit for $s=n$ gives

$$
\mathcal A_k(WZ_n)\ \longrightarrow\
\int_a^b\int_{1-1/u}^1 e(t+1/(2u))\,dt\,du
=\int_a^b\frac{\sin(\pi/u)}{\pi}\,du.
\tag{7}
$$

On the other hand, $\mathcal A_k(WZ_m)\to0$. To see this, first replace $Z_m$ by a continuous function of $(u,\{m/p\})$. Each Fourier mode $h$ after multiplication by $W$ has frequency $z=n+k/2+hm$. For $h\ge0$ we have $z\ge n$; for $h\le-1$ we have $|z|\ge m-n-k/2$. Thus (4) applies for every fixed $h$, including $0,-1$. Uniform approximation as above proves cancellation for the continuous function. The error in returning to $Z_m$ is bounded by the unweighted approximation error since $|W|=1$; the marginal limit for $s=m$ makes this arbitrarily small. **Joint independence of the two phases is not assumed.**

For binary indicators,

$$
2 Z_m(1-Z_n)=|Z_m-Z_n|+Z_m-Z_n .
$$

The last two signed terms cancel in the limit by (6), and $\mathcal A_k(|Z_m-Z_n|)\ge|\mathcal A_k(W(Z_n-Z_m))|$. Hence

$$
\liminf\frac{R_k(n,m)\log k}{k}
\ge \frac12\int_a^b\frac{\sin(\pi/u)}{\pi}\,du .
\tag{8}
$$

In each case the bound is unbounded as $b\to\infty$: in (8) the integrand before the factor $1/2$ is asymptotic to $1/u$. We first fix $a,b$, then let $k$ tend to infinity, and only then take $b$ arbitrarily large. This contradicts the bounded subsequence and proves (2).

Finally, on any subsequence with $m/k$ bounded, *every* prime in $(m,m+k]$ is new, since $n+k\le m$. The prime number theorem gives $\pi(m+k)-\pi(m)\sim k/\log k$ uniformly for $k\le m\le Ck$ with fixed $C$. Any violation of the lower bound in (1) by a fixed positive fraction has a subsequence with $m/k$ bounded or tending to infinity. Both possibilities have just been ruled out. This proves (1). $\square$

## 3. Proof of Lemma 2

Write $L=\log X$ and $F=|z|/X$. Bounds may depend on $a,b,c$ but not on $z$ in the indicated ranges. We use the classical prime number theorem with a remainder [3]:

$$
\sum_{j\le x}\Lambda(j)=x+O_A(x/(\log x)^A)
\qquad\text{for every fixed }A>0,
$$

where $\Lambda$ is the von Mangoldt function. If $F\le L^{10000}$, partial summation on $(aX,bX]$ gives

$$
\sum_{aX<j\le bX}\Lambda(j)e(z/j)
=\int_{aX}^{bX}e(z/v)\,dv+O_A\big(X(1+F)L^{-A}\big).
$$

The integral is $O_{a,b}(X/F)$ by one integration by parts, so taking $A=10003$ proves the required $o(X)$ estimate in this range. It is important to cover even arbitrarily slow divergence of $F$.

### 3.1. A one-variable estimate

Suppose $F>L^{10000}$. Let $N\gg X^{1/2}$, let $J\subseteq(N,2N]$ be any interval, and write $G=|v|/N$ with

$$
F^{1/2}\ll G\ll F .
$$

Then uniformly,

$$
\left|\sum_{j\in J\cap\mathbb Z}e(v/j)\right|\ll N L^{-40}.
\tag{9}
$$

Here and below fixed positive constants in the scale comparisons are allowed. We give details because a derivative estimate with an uncontrolled dependence on its order would not suffice for the stated range.

For an integer $d\ge3$, put $D=2^d$. On $(N,2N]$ the $d$-th derivative of $v/t$ has constant sign and absolute value between

$$
\lambda=2^{-d-1}d!\,G N^{-d}
\quad\text{and}\quad B=d!\,G N^{-d}.
$$

Conjugate the exponential sum if needed. The explicit derivative estimate of Arias de Reyna [4, (2)] gives the following upper bound for the sum in (9) divided by $N$:

$$
O\left(\frac{d+1}{N}+
\left(\frac{2^{d+1}}N\right)^{2/D}
+\left(\frac{2^{d+1}d!\,G}{N^d}\right)^{1/(D-2)}
+\left(\frac{2^{d+1}}{d!\,G}\right)^{2/D}\right).
\tag{10}
$$

The implied constant here is absolute. Indeed the source bounds the sum for an interval of length $Y$ by at most $11Y$ times the maximum of $(B/(\lambda Y))^{2/D}$, $(B^2/\lambda)^{1/(D-2)}$, $(\lambda Y^d)^{-2/D}$ when $\lfloor Y\rfloor>d$. After multiplication by $Y$ all powers of $Y$ are nonnegative since $2d\le D$. We may replace $Y$ by $N$; shorter intervals and endpoint changes cost $O(d+1)$.

For $F\le X$ take $d=6$. Then $G\gg L^{5000}$ and $G\ll X$, so the last term is $O(L^{-5000/32})$ and the other terms save fixed powers of $X$. For $F>X$ take

$$
d=\lceil 2c\log\log X\rceil+4,\qquad D\ll L^{2c\log 2}.
$$

Now $G\gg X^{1/2}$, $G\ll X^{c\log\log X}$, $2^{d+1}d!=X^{o(1)}$, and $N^d\ge X^{c\log\log X+2-o(1)}$. Each base of the three powered terms in (10) is at most $X^{-1/3}$ for large $X$. Their contributions are $O(\exp(-C L^{1-2c\log 2}))$ for some $C>0$. This is $O(L^{-40})$ since $2c\log 2<1$, proving (9).

### 3.2. Passing to primes

Write $U=X^{1/4}$ and use subscripts $\le U,>U$ to restrict arithmetic functions to those arguments. With $\mu$ the Möbius function, $\mathbf1(j)=1$, $\ell(j)=\log j$ and $*$ Dirichlet convolution, Vaughan's identity takes the form

$$
\Lambda=\mu_{\le U}*\ell-\mu_{\le U}*\Lambda_{\le U}*\mathbf1
+\Lambda_{\le U}+\mu_{>U}*\Lambda_{>U}*\mathbf1.
\tag{11}
$$

This follows by expanding $\ell=\Lambda*\mathbf1$ and using $\mu*\mathbf1=\mathbf1_{\{1\}}$. The third term vanishes on our interval for large $X$.

In the first two terms of (11) the outer variable $r$ is at most $U^2=X^{1/2}$. Its coefficient has modulus at most $1$ in the first term and at most $\sum_{j\mid r}\Lambda(j)=\log r$ in the second. The inner variable runs through $(aX/r,bX/r]$ with phase $z/(rj)$ and possibly weight $\log j$. Split this interval into a bounded number of dyadic pieces of scale $N\asymp X/r$. Here $G\asymp F$, so (9), partial summation for the log weight, and $\sum_{r\le U^2}1/r=O(L)$ give a total $O(XL^{-38})$.

For the last term of (11), group the variables as $r>U$ and $s>U$ with coefficients $\mu(r)$ and $\sum_{j\mid s,\,j>U}\Lambda(j)$ respectively. Both are $O(L)$. Split into $O(L^2)$ boxes and interchange the variables if necessary so that their scales $M,S$ satisfy $M\ge S$, $MS\asymp X$, $M\gg X^{1/2}$, $S\gg X^{1/4}$. Write $r\sim M$ for $M<r\le2M$, with analogous notation for $s$. A box contributes

$$
T=\sum_{\substack{r\sim M,\ s\sim S\\ aX<rs\le bX}}
\alpha_r\beta_s e(z/(rs)).
$$

Endpoint restrictions can be included in the coefficients. Cauchy–Schwarz in $r$, followed by expansion, yields

$$
|T|^2\ll M L^4\sum_{s,t\sim S}
\left|\sum_{r\in J(s,t)\cap\mathbb Z}
 e\big(z(1/s-1/t)/r\big)\right|,
$$

where $J(s,t)$ is the intersection of $(M,2M]$ with the two product constraints. At most $O(S^2 F^{-1/2}+S)$ pairs have $|s-t|\le S F^{-1/2}$; use the trivial bound $O(M)$ on them. For all other pairs,

$$
\frac{|z(1/s-1/t)|}{M}\asymp F\frac{|s-t|}{S},
$$

so (9) applies. Consequently

$$
|T|^2\ll X^2 L^4(F^{-1/2}+S^{-1}+L^{-40})\ll X^2 L^{-36}.
$$

Summing over the boxes gives $o(X)$. Together with the small-$F$ case this proves cancellation for the $\Lambda$-weighted sum. Prime powers of exponent at least two contribute $O_b(\sqrt X L^2)$ trivially. On the remaining primes replacing $\log p$ by $\log X$ costs $O_{a,b}(X/L)$ by the prime number theorem. This proves (4). $\square$

## 4. A finite obstruction for ratios between terms

The next observation exploits prime **powers**; it needs only $M_k(m)\mid M_k(n)$. Define $L_0(r)=\operatorname{lcm}(1,\ldots,r)$ for integers $r\ge1$ and $\psi(r)=\log L_0(r)$.

**Proposition 3.** Let $k\ge2$. Suppose $M_k(m)\mid M_k(n)$. Pick any terms $x$ in the earlier block and $y$ in the later one. Write $y/x=b/a$ in lowest terms; thus $1\le a<b$. Put $H=a+b$, $q=\lfloor k/b\rfloor$ and $s=k-\lceil k/b\rceil$. Then

$$
(m/k)^s\ \le\ \frac{m^s q!}{(k-1)!}
\ \le\ L_0(H(k-1)).
\tag{12}
$$

**Proof.** Let $S$ consist of the later terms not divisible by $b$. Then $|S|\ge s$. If a prime power $P$ divides $y+j\in S$, the LCM divisibility hypothesis ensures that $P$ divides an earlier term $x+i$. Thus $P$ divides

$$
a(y+j)-b(x+i)=aj-bi .
$$

This integer is nonzero since $b\nmid y+j$ and $(a,b)=1$. Its absolute value is at most $H(k-1)$. Consequently $\operatorname{lcm}(S)\mid L_0(H(k-1))$.

For each prime power $P=p^e$, let $c_P$ count multiples of $P$ in $S$. At most $1+\lfloor(k-1)/P\rfloor$ terms of the full later block are multiples of $P$, and at least $\lfloor k/(bP)\rfloor$ are multiples of $bP$ and were discarded. Hence

$$
\max(c_P-1,0)
\le\left\lfloor\frac{k-1}{P}\right\rfloor-\left\lfloor\frac{q}{P}\right\rfloor .
$$

The right side is nonnegative; no coprimality of $b$ and $P$ is required. Summing over $e\ge1$ for each prime $p$ shows that $\prod_{z\in S}z/\operatorname{lcm}(S)$ divides $(k-1)!/q!$. Each $z$ exceeds $m$, proving the second inequality in (12). The first follows since $(k-1)!/q!\le k^{k-1-q}\le k^s$. $\square$

**Corollary 4.** Along any sequence with $M_k(m)\mid M_k(n)$ and $k\to\infty$, uniformly over the choice of the two terms,

$$
H\ge(1-o(1))\log(m/k)
\ge\left(\frac1{2\log 2}-o(1)\right)\log k\,\log\log k .
\tag{13}
$$

Indeed divisibility gives $R_k(n,m)=0$, so (3) holds. Taking logarithms in (12) and using $\psi(r)\sim r$ gives $s\log(m/k)\le(1+o(1))H(k-1)$. Since $s\ge\lfloor k/2\rfloor$, first $H\to\infty$, hence $b>H/2\to\infty$; it follows that $s/k\to1$. This proves (13). In particular, no fixed rational ratio can recur between terms of such blocks along a sequence with $k\to\infty$.

## References

1. R. Balasubramanian, T. N. Shorey and M. Waldschmidt, [On the maximal length of two sequences of consecutive integers with the same prime divisors](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ActaMathHungar54-1989.pdf), *Acta Math. Hungar.* **54** (1989), 225–236, especially §5 (product support rather than termwise equality).
2. P. Danesh and R. Bianchetti, [Prime-Power Transport and a Three-Site Reduction](https://doi.org/10.14445/22315373/IJMTT-V72I9P101), *Int. J. Math. Trends Technol.* **72** (9) (2026), 1–33.
3. D. R. Johnston and A. Yang, [Some explicit estimates for the error term in the prime number theorem](https://arxiv.org/abs/2204.01980), 2022 preprint; the classical weaker remainder stated in §3 suffices.
4. J. Arias de Reyna, [Explicit van der Corput's $d$-th derivative estimate](https://arxiv.org/pdf/2407.02094), 2024, p. 1, formula (2). We use the uniform bound $11$ for the three constants.
