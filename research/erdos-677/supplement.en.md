# A larger range for new prime divisors in disjoint blocks

*Addendum to [New prime divisors in a later block of consecutive integers](paper.en.md) · 14 December 2026 · [中文](supplement.zh-CN.md)*

> AI-generated, not peer reviewed. This strengthens a partial result on [Erdős Problem 677](https://www.erdosproblems.com/677). It does not settle the full problem. No priority claim is made.

## 1. Statement

Use the notation of the main note. Thus $R_k(n,m)$ counts primes dividing a term of $(m,m+k]$ but no term of $(n,n+k]$, where $0\le n$ and $n+k\le m$. For $x>e$ set

$$
D(x)=\frac{(\log x)^{3/2}}{\sqrt{\log\log x}}.
$$

**Theorem A.** There is an absolute constant $c_0>0$ such that

$$
\min_{0\le n,\ n+k\le m\le\exp(c_0 D(k))} R_k(n,m)
\sim\frac{k}{\log k}\qquad(k\to\infty).
\tag{A1}
$$

In this range $R_k(n,m)\log k/k\to\infty$ whenever $m/k\to\infty$. Consequently, if every prime divisor of the later product divides the earlier product, then for sufficiently large $k$ one must have

$$
\log m>c_0 D(k).
\tag{A2}
$$

This applies in particular to equality of the two LCMs. More generally, under LCM divisibility $M_k(m)\mid M_k(n)$, Proposition 3 of the main note further gives $H\ge(1-o(1))\log(m/k)\ge(c_0-o(1))D(k)$ for the sum $H$ of the reduced numerator and denominator of **every** later-to-earlier term ratio. Here $\log k=o(D(k))$.

The position bound improves on the range of the main note since $D(k)/(\log k\,\log\log k)\to\infty$. It is still asymptotic: we do not specify a numerical $c_0$ or a first admissible $k$.

## 2. Proof using a published reciprocal-sum bound

The argument in §2 of the main note is unchanged if its Lemma 2 holds instead for

$$
|z|/X\to\infty,\qquad |z|\le\exp(CD(X))
\tag{A3}
$$

with an absolute $C>0$. Indeed, take $c_0=C/2$ in (A1). All the finitely many fixed Fourier modes used in any one approximation then meet the upper bound in (A3) for large $X=k$, even after a fixed multiplicative factor.

We verify (A3) by modifying only the high-frequency part of §3.1 of the main note. Write $L=\log X$ and $F=|z|/X$. For $F\le X$, all low-frequency arguments there, including the fixed sixth-derivative estimate, apply verbatim. Suppose $F>X$. We need the estimate (9) there only on dyadic scales $N$ with

$$
X^{1/2}\ll N\ll X,\qquad
F^{1/2}\ll |v|/N\ll F .
\tag{A4}
$$

The upper bound for $N$ follows in Type I from $N\asymp X/r$ with $r\ge1$, and in Type II from $MS\asymp X$ with $S\gg X^{1/4}$. We may use powers of two for $N$.

Pétermann [A, Lemma C1, pp. 209–210], with that lemma's parameters $k=1$ and $\varepsilon=1/3$, gives an absolute $\gamma>0$ such that for all sufficiently large $N$, $|v|\ge N^{4/3}$ and any subinterval $J$ of $(N,2N]$,

$$
\left|\sum_{j\in J\cap\mathbb Z}e(v/j)\right|
\ll N\exp\left(-\gamma\frac{(\log N)^3}{(\log |v|)^2}\right).
\tag{A5}
$$

Take a difference of two initial sums and conjugate for negative $v$. The lower bound on $|v|$ follows from (A4) since $|v|/N\gg X^{1/2}\gg N^{1/2}$. For each fixed choice of scale factors in (A4), eventually $\log N\ge L/3$ and $\log|v|\le 2C D(X)$, as $|v|\ll XF=|z|$. Thus

$$
\gamma\frac{(\log N)^3}{(\log|v|)^2}
\ge\frac{\gamma}{108C^2}\log L .
$$

Fix $C>0$ so small that $\gamma/(108C^2)>40$. This proves (9) of the main note in precisely the needed range. Its §3.2 now transfers the estimate to primes, and its §2 proves (A1) and the divergence assertion. The consequences follow as in the main note. $\square$

### Checking the input in (A5)

For completeness, (A5) also follows directly from Karatsuba's derivative criterion [B, Theorem 1, p. 244; A, Lemma C]. Here are parameters to check the uniformity in $v$. Put $w=\log|v|/\log N-1\ge1/3$, $d=\lceil64w\rceil$, and $f(t)=v/t$. Use the interval $[N,2N]$ with both integer parameters of that criterion equal to $N$. For every $j\ge1$,

$$
2^{-j-1}N^{w-j}\le |f^{(j)}(t)|/j!\le N^{w-j}.
$$

At $j=d+1$ the upper bound is at most $N^{-63j/64}$. For all integers $6w\le j\le12w$, one has $2\le j\le d$ and $1/12\le w/j\le1/6$. For $N\ge2^{72}$ this gives

$$
N^{-15j/16}\le |f^{(j)}(t)|/j!\le N^{-3j/4},
$$

because $(j+1)\log 2/\log N\le j/48$. There are at least $6w-1\ge3w\ge d/24$ such orders. Thus the criterion applies with $(c_0,c_1,c_2,c_3,c_4)=(1/24,63/64,15/16,3/4,1/64)$ in its own notation; in particular $c_2+c_4<c_1$. It bounds each initial sum by $O(N^{1-\eta/d^2})$ for an absolute $\eta>0$. Since $d\le67w\le67\log|v|/\log N$, this implies (A5), allowing an endpoint change of at most one term.

## 3. Cross-check via a prime-sum estimate

There is also a direct route using Suzuki [C, Lemma 7, p. 14]. The reference is a preprint, not needed for the proof in §2. The two routes use related Vinogradov-type estimates, so this is a check of the reduction, not an independent validation of the underlying method.

For $A=10$ the lemma gives a fixed $B\ge1$ such that for real $P,P',Q\ge4$ with $P<P'\le2P$ and $\log P\ge B(\log Q)^{2/3}(\log\log Q)^{1/3}$,

$$
\left|\sum_{P<p\le P'}e(Q/p)\right|
\ll \left(P(\log Q)^{-10}+P^{3/2}Q^{-1/2}\right)(\log Q)^5 .
\tag{A6}
$$

Take $Q=|z|$, again using conjugation if necessary. For $F\le L^{40}$ use partial summation and the prime number theorem as in the main note. Otherwise split $(aX,bX]$ into a bounded number of intervals as in (A6), with $P\asymp X$. Under (A3),

$$
B(\log Q)^{2/3}(\log\log Q)^{1/3}
\le \big(B(3/2)^{1/3} C^{2/3}+o(1)\big)L .
$$

Shrink $C$ if necessary to make the constant less than $1/2$. Thus the lemma applies, since $\log P=L+O(1)$. Using $L\le\log Q\ll L^{3/2}$ and $F>L^{40}$, after multiplication by $L/X$ the right-hand side of (A6) is

$$
O\big(L^{-4}+L^{17/2} F^{-1/2}\big)=o(1).
$$

This recovers the reciprocal prime-sum estimate in (A3) for a possibly smaller positive absolute constant.

## Sources

- **[A]** Y.-F. S. Pétermann, [On an estimate of Walfisz and Saltykov for an error term related to the Euler function](https://www.numdam.org/article/JTNB_1998__10_1_203_0.pdf#page=8), *Journal de Théorie des Nombres de Bordeaux* **10** (1998), 203–236, Lemmas C and C1.
- **[B]** A. A. Karatsuba, [Estimates for trigonometric sums by Vinogradov's method and some applications](https://www.mathnet.ru/eng/tm3044), *Trudy Mat. Inst. Steklov.* **112** (1971), 241–255, Theorem 1, [original Russian, p. 244](https://www.mathnet.ru/links/d94ecbb89d655f3652d1eaf3a102e67d/tm3044.pdf#page=4). English translation, *Proc. Steklov Inst. Math.* **112**, 251–265.
- **[C]** Y. Suzuki, [On error term estimates à la Walfisz for mean values of arithmetic functions](https://arxiv.org/pdf/1811.02556v2#page=14), arXiv:1811.02556v2 (2018), Lemma 7, condition (26).
