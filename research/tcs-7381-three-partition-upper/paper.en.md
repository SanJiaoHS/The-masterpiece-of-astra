# Random-order three-item bin packing: $15/11$ for Any Fit and $47/35$ for Best Fit

*Research note, 14 December 2026. AI-generated, not peer reviewed. [中文版](paper.zh-CN.md) · [Checks and scope](verification.md).*

## Abstract

Suppose every item has size in $(1/4,1/2]$. Under a uniform random permutation of any fixed labelled list, every nonanticipating Any Fit algorithm uses at most
$(15/11)\operatorname{OPT}+O(\sqrt{\operatorname{OPT}})$ bins in expectation. A second window yields the stronger asymptotic bound $47/35$ for Best Fit. The proof charges fitting three-item windows to the earliest completion of a triple. Whether a singleton exists just before that completion controls both the number of charges and the number of eligible windows. A cyclic counting argument translates an optimal packing into a lower bound on the probability that three independent draws fit. A variance estimate on the remaining labels then handles random order without a bounded-alphabet assumption.

## 1. Scope and statement

Unit bins receive items one at a time, irrevocably, without rearrangement. An **Any Fit** algorithm never opens a new bin if any existing bin can accept the arriving item. Its decisions can use the observed history and independent random bits, but not future permutation information. In particular, Best Fit chooses a fullest feasible bin. Let $I$ be a fixed list of $n\ge1$ labelled items, possibly with equal sizes. Let $\pi$ be a uniform label permutation and set $O=\operatorname{OPT}(I)$.

**Theorem.** If every size belongs to $(1/4,1/2]$, then for every such Any Fit rule $A$,

$$
\mathbb E[A(I^\pi)]\le \frac{15}{11}O+2\sqrt{6O}+\frac{13}{6}.
$$

Thus the asymptotic random-order ratio in this size regime is at most $15/11\approx1.36364$. The result is not an upper bound for arbitrary sizes in $(0,1]$, nor a claim about the absolute ratio at small $O$.

This regime is often called 3-Partition in the online bin-packing literature. The hypothesis is just a size restriction; we do **not** require an offline packing into full triples. See [Ayyadevara, Dabas, Khan and Sreenivas, ICALP 2022, Theorem 4](https://doi.org/10.4230/LIPIcs.ICALP.2022.12). A [September 2026 preprint by Liu et al.](https://doi.org/10.2139/ssrn.7520339) reports a Best Fit upper bound of $1.46401$ in this setting. We make no priority claim. [TCS-7381](https://prove2.me/theorems/55a0a23c-5642-5f9c-9427-18c6e87c7e95) asks for the unrestricted asymptotic Best Fit ratio to absolute error $0.01$. The present theorem is a restricted result, not a solution to that benchmark.

## 2. A pathwise charging inequality

Call a bin with one item a *singleton*. A *completion* is a step adding the third item to a bin. All pairs fit and no four items fit. At most one singleton exists: while it exists every arrival has at least one feasible bin, so Any Fit cannot open another. Write $S_t\in\{0,1\}$ for its presence **before** arrival $t$, with $S_1=0$. Each completion leaves $S$ unchanged. Each non-completion toggles $S$: without a singleton it opens a bin; with one it must make that singleton a pair. This is true even if the algorithm sometimes chooses a singleton over another feasible bin.

Let $C_0,C_1$ count completions with pre-arrival status $0,1$ respectively, and $T=C_0+C_1$. Let $N_0$ count all indices $1\le t\le n$ with $S_t=0$. Ignoring completions leaves an alternating sequence starting at zero. Since the non-completions with status zero are exactly the bin openings,

$$
A(I^\pi)=\left\lceil \frac{n-T}{2}\right\rceil,\qquad
N_0=\left\lceil \frac{n-T}{2}\right\rceil+C_0. \tag{1}
$$

A start $t\le n-2$ is **good** if $S_t=0$ and the three items at positions $t,t+1,t+2$ have total size at most one. Every good window contains a completion. Indeed, if neither of the first two steps completes a triple, they open a bin and make it a pair. At the third step no singleton exists and that pair is feasible. Every feasible bin is then a pair, so Any Fit must complete some triple.

Charge each good start to the *first* completion in its window. For a completion at $u$, a charged start is one of $u-2,u-1,u$. All steps from that start up to but excluding $u$ were non-completions, hence toggled status. A start with initial status zero can therefore charge $u$ only at offsets $0$ or $2$ if $S_u=0$, or at offset $1$ if $S_u=1$. If $G$ counts the good starts, this proves the deterministic bound

$$
G\le 2C_0+C_1=T+C_0. \tag{2}
$$

The shared $C_0$ in (1) and (2) is important. Discarding it from the start count while charging every completion twice would weaken the result.

## 3. A fitting probability from the offline triples

Let $q$ be the probability that three **independent uniform label draws with replacement** from the list have total size at most one. This is just a statistic of the fixed list. It does not replace the actual random-permutation model.

Fix one optimal packing. Let $T_*$ and $S_*$ be the numbers of its three-item and one-item bins. Then $n-2O=T_*-S_*$, so the fraction $\eta=3T_*/n$ of items in three-item bins satisfies

$$
\eta\ge y:=\max\{0,3(1-2O/n)\},\qquad 0\le y\le1.
$$

**Lemma 1.** $q\ge\eta^3/3\ge y^3/3$.

**Proof.** If there are no optimal triples the assertion is immediate. Otherwise, with probability $\eta^3$ all three independent draws belong to optimal triples. Conditional on this event and on their ordered triple-bin identities, each draw is independently uniform on one of the three positions of its specified bin. The identities can repeat. Write the three bins as three rows, each of sum at most one. The $27$ choices of one column per row split into nine orbits by simultaneously incrementing all three column indices modulo three. The three transversal sums in each orbit together sum to the total of the nine entries, at most three. At least one transversal per orbit therefore has sum at most one. $\square$

## 4. The remaining list need not be independent of the algorithm

Assume $n\ge6$; smaller instances satisfy the theorem from $A\le n$ and $O\ge1$. For $m\ge3$ let $Q_m$ be the proportion of fitting three-element subsets among the final $m$ labels in the permutation. Let $q_{\rm d}=Q_n$ be the distinct-label fitting probability for the full list. The final $m$ labels form a uniform $m$-subset. In particular $\mathbb E Q_m=q_{\rm d}$. The probability of any label collision in three independent draws is at most $3/n$, so $|q_{\rm d}-q|\le3/n$.

**Lemma 2.** $\mathbb E|Q_m-q_{\rm d}|\le\sqrt{18/m}$, regardless of the number of distinct sizes.

**Proof.** For $\mathbb E Q_m^2$, sample two independent uniform triples of distinct labels from the same random $m$-subset and test whether both fit. They overlap with probability at most $9/m$ by the union bound. Conditional on no overlap, the ordered pair is uniform over all disjoint triples of the full list, by symmetry. For $q_{\rm d}^2$ use two independent uniform triples from the full list. Their overlap probability is at most $9/n$, and the law on disjoint pairs is the same. Thus
$\operatorname{Var} Q_m=\mathbb E Q_m^2-q_{\rm d}^2\le 9/m+9/n\le18/m$.
For $m<6$, where disjoint pairs cannot be drawn, the bound is immediate from $0\le Q_m\le1$. Cauchy–Schwarz finishes the proof. $\square$

Just before step $t$, with $m=n-t+1\ge3$, the remaining label set is determined by the observed label prefix. Conditional on that prefix and the algorithm's independent coins, the next three labels are a uniform distinct triple from this set, in random order. In particular $S_t$ is known and the conditional fitting probability is $Q_m$. No independence between $S_t$ and $Q_m$ is asserted. Using $0\le1_{\{S_t=0\}}\le1$, removing the final two ineligible starts, and applying Lemma 2 gives

$$
\begin{aligned}
\mathbb E G
&=\sum_{t=1}^{n-2}\mathbb E[1_{\{S_t=0\}}Q_{n-t+1}]\\
&\ge q\,\mathbb E N_0-2-\sum_{m=3}^n(\sqrt{18/m}+3/n)\\
&\ge q\,\mathbb E N_0-e_n,\qquad e_n:=5+2\sqrt{18n}.
\end{aligned} \tag{3}
$$

## 5. Combining the bounds

From (1)–(3),

$$
\frac q2(n-\mathbb E T)
\le \mathbb E T+(1-q)\mathbb E C_0+e_n
\le (2-q)\mathbb E T+e_n.
$$

Consequently

$$
\mathbb E T\ge \frac{qn-2e_n}{4-q},\qquad
\mathbb E A(I^\pi)\le n\,\frac{2-q}{4-q}+\frac{e_n}{4-q}+\frac12. \tag{4}
$$

If $n\le2O$, (1) alone gives $A\le O$. Otherwise $O/n=(3-y)/6$. The factor $(2-q)/(4-q)$ decreases in $q$, so Lemma 1 yields

$$
\frac{n}{O}\frac{2-q}{4-q}
\le\frac{6(6-y^3)}{(3-y)(12-y^3)}
\le\frac{15}{11}.
$$

The second inequality follows by clearing positive denominators:

$$
15(3-y)(12-y^3)-66(6-y^3)
=(1-y)(144-36y-36y^2-15y^3)\ge0
$$

for $0\le y\le1$. Finally $4-q\ge3$ and $n\le3O$, so
$e_n/(4-q)+1/2\le2\sqrt{6O}+13/6$. This proves the theorem. $\square$

The restrictions on the sizes enter at both ends of the argument: any two items must fit for the singleton toggle, and a triple must be terminal for the counting identity. Neither property is automatic on the full TCS-7381 domain.

## Appendix A. A Best Fit refinement: $47/35$

The next argument uses one extra priority property: whenever a feasible two-item bin and a feasible singleton coexist, the algorithm prefers a two-item bin. This holds for BF since a pair has load strictly above $1/2$. It need not hold for every Any Fit algorithm.

**Corollary.** On the same size range $(1/4,1/2]$, Best Fit has asymptotic random-order ratio at most
$47/35\approx1.34286$.

**A second window.** Count starts $t\le n-3$ at status zero for which the arriving sizes satisfy
$x_t+x_{t+1}+\min(x_{t+2},x_{t+3})\le1$; call the count $G_4$. If the first two steps have not completed a triple, they form a pair. If the third step also has not completed one, that pair is still available and the third step has opened a singleton. The fourth item must fit the pair (otherwise the third would have fit), and the priority property forces a completion. As before, charge the earliest completion. Allowed offsets are $0,2$ with status zero and $1,3$ with status one, so $G_4\le2T$.

Write $r$ for the probability of this four-item size event under independent uniform label draws. The proof of Lemma 2 applies to ordered samples of four distinct labels, using the conditional probability averaged over their internal order. The overlap bound becomes $16/m+16/n\le32/m$ (use the trivial variance bound when $m<8$), and the collision probability for four independent draws is at most $6/n$. With three ineligible terminal positions, the analogue of (3) gives

$$
2\mathbb E T\ge \mathbb E G_4\ge r\,\mathbb E N_0-e'_n,\qquad e'_n=9+2\sqrt{32n}. \tag{5}
$$

**A variance bound for $r$.** Let $X_1,X_2,X_3$ be independent draws of sizes and $F=1_{\{X_1+X_2+X_3\le1\}}$. Conditional on the first two sizes, the probability $P$ of fitting a single third item is $\mathbb E[F\mid X_1,X_2]$. Two independent attempts then give

$$
r=\mathbb E[2P-P^2]=q+\mathbb E[\operatorname{Var}(F\mid X_1,X_2)].
$$

For completeness, reveal the three independent coordinates successively and let $M_i=\mathbb E[F\mid X_1,\ldots,X_i]$, $M_0=q$. Write $X_{-i}$ for the two coordinates other than $i$. Independence gives
$M_i-M_{i-1}=\mathbb E[F-\mathbb E(F\mid X_{-i})\mid X_1,\ldots,X_i]$.
The three differences are orthogonal by conditional mean zero. Squaring, applying conditional Jensen and using symmetry gives

$$
q(1-q)=\sum_{i=1}^3\mathbb E[(M_i-M_{i-1})^2]
\le\sum_{i=1}^3\mathbb E[\operatorname{Var}(F\mid X_{-i})]
=3(r-q).
$$

In particular $r\ge r_0:=q(4-q)/3$.

**Eliminate the start count.** Equations (1)–(3) give
$n\le3\mathbb E T+2(1-q)\mathbb E N_0+2e_n$.
Multiply by $r_0$, use $r_0\mathbb E N_0\le2\mathbb E T+e'_n$ from (5), and rearrange:

$$
[3r_0+4(1-q)]\mathbb E T\ge r_0n-2r_0e_n-2(1-q)e'_n.
$$

The bracket is $4-q^2\ge3$. Thus the estimate is uniform, including $q=0,1$:

$$
\mathbb E T\ge n\frac{q(4-q)}{3(4-q^2)}-\frac23(e_n+e'_n).
$$

The coefficient increases on $[0,1]$ (its derivative has numerator $4[(q-1)^2+3]$ over $3(4-q^2)^2$). For $n>2O$, substituting $q\ge y^3/3$ and using (1) gives

$$
\mathbb E[\operatorname{BF}(I^\pi)]
\le O\cdot\frac{2(54-6y^3-y^6)}{(3-y)(36-y^6)}
+\frac{e_n+e'_n}{3}+\frac12
\le \frac{47}{35}O+\frac{e_n+e'_n}{3}+\frac12.
$$

The last constant follows from

$$
\begin{aligned}
&47(3-y)(36-y^6)-70(54-6y^3-y^6)\\
&\qquad=(1-y)(1296-396y-396y^2+24y^3+24y^4+24y^5-47y^6)\ge0,
\end{aligned}
$$

since $1296-396-396-47>0$. The case $n\le2O$ is immediate as before, and $n\le3O$ makes the additive error sublinear in $O$. $\square$
