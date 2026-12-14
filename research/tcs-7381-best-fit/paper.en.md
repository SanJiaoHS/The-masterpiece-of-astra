# A two-threshold certificate for Best Fit in random order

*Research note, 14 December 2026. AI-generated, not peer reviewed. [中文版](paper.zh-CN.md) · [Verification notes](verification.md).*

## Abstract

We give a computer-assisted lower bound **$R_{\rm BF}\ge 1.1651$** for the asymptotic random-order ratio of Best Fit bin packing. The instances use the ordered compatibility pattern of Epstein and Levin. Their open mixed pairs can encode an arbitrary subset of levels. We keep only the two largest levels, charge a fixed loss on overflow, and lift a potential back to the exact process. A second reduction eliminates one singleton index by summing a Bellman recurrence. A certificate of $32{,}896$ signed integers then suffices for an alphabet of $513$ sizes. The proof treats a uniformly shuffled *fixed* multiset directly. This is a one-sided bound for TCS-7381, not a determination to the benchmark's requested accuracy.

## 1. Statement and context

For a finite labelled list $I$ of sizes in $(0,1]$, let $\operatorname{OPT}(I)$ be its minimum number of unit bins. Best Fit (BF) places an arriving item into a fullest feasible bin, opening a bin only if necessary. Break ties by earliest bin creation. The quantity in [TCS500, TCS-7381](https://prove2.me/theorems/55a0a23c-5642-5f9c-9427-18c6e87c7e95) is

$$
R_{\rm BF}=\lim_{M\to\infty}\sup_{\operatorname{OPT}(I)\ge M}
\frac{\mathbb E_\pi[\operatorname{BF}(I^\pi)]}{\operatorname{OPT}(I)},
$$

where $\pi$ is a uniform permutation of the labels. The benchmark asks for absolute error at most $0.01$. We do not prove a matching upper bound or supply a Lean formalization.

[Hebbar, Khan and Sreenivas](https://arxiv.org/abs/2401.04714) give a general lower bound of $1.144$ and an upper bound strictly below $1.5$. [Epstein and Levin, WADS 2025, §3, Theorem 10](https://doi.org/10.4230/LIPIcs.WADS.2025.26) give the stronger asymptotic lower bound $1.15582656$, using nine levels. Their separate $1.5$ example in §4 is for the **absolute** ratio and has bounded optimum. We reuse their compatibility family and state description, not their computed equilibrium distribution. The parts developed here are the overflow-potential lift, the compressed verification, and the explicit witnesses below. Comparison is to these cited results; no priority claim is intended.

**Theorem 1.** There are explicitly specified lists $I_n$, for all positive multiples $n$ of $76{,}800$, with $\operatorname{OPT}(I_n)=203n/600$ and

$$
\mathbb E_\pi[\operatorname{BF}(I_n^\pi)]\ \ge\
\frac{394192166667}{10^{12}}\,n-O(\sqrt n).
$$

Consequently $R_{\rm BF}\ge11651/10000$.

## 2. A fixed multiset and its exact state space

Write $k=256$, $\eta_i=3^{i-k}/240$ and, for $1\le i\le k$, set

$$
Z=\tfrac12,\qquad U_i=\tfrac{19}{60}+\eta_i,\qquad
V_i=\tfrac{11}{30}-2\eta_i.
$$

Let $z=2304/76800$, $p=97/76800$. The list has $nz$ copies of $Z$ and, for each level, $2np$ copies of $U_i$ and $np$ of $V_i$. Thus $z+3kp=1$. The bins $(Z,Z)$ and $(U_i,U_i,V_i)$ fill exactly, so volume proves
$\operatorname{OPT}=n(z/2+kp)=n(2+z)/6$.

All pairs fit; no four items fit. Three $U$'s fit. A triple with $Z$ or with at least two $V$'s does not fit. Finally,

$$
U_i+U_l+V_j\le1\quad\Longleftrightarrow\quad
\eta_i+\eta_l\le2\eta_j\quad\Longleftrightarrow\quad \max(i,l)\le j.
$$

The last equivalence uses $\eta_{j+1}=3\eta_j$. Ignore bins which can take no further size in the alphabet. A live mixed pair $(U_i,V_j)$ has $i\le j$ and accepts exactly the $U_l$ with $l\le j$. Call $j$ its threshold. Its load lies in
$(41/60-2\eta_j,41/60-\eta_j]$; hence **smaller thresholds are fuller**. Every mixed pair is fuller than every $UU$ pair, and every pair is fuller than any singleton. A live $UU$ pair is indexed by its larger level $t$; it accepts all $U$'s and exactly the $V_j$ with $j\ge t$.

Let $B$ be the set of live mixed thresholds and $h=\max(B\cup\{0\})$. Put $V_0=Z$ for notation. In addition to $B$, exactly one of these five descriptions applies:

| Symbol | Other live bins |
|:--|:--|
| $a_B$ | none |
| $b_B(j)$ | a singleton $V_j$, $0\le j\le k$ |
| $c_B(i)$ | a singleton $U_i$, $i>h$ |
| $f_B(t)$ | one $UU$ pair, $t>h$ |
| $q_B(t,j)$ | that $UU$ pair and a singleton $V_j$, $0\le j<t$ |

Here and below the same symbols denote potential values when used in formulas. For every description, an arriving $U_l$ with $l\le h$ deletes the **least** threshold in $B$ at least $l$ and leaves the other bins alone. For remaining arrivals the following table gives the whole rule. “Insert $j$” adds $j$ to $B$ and leaves description $a$.

| Current | Remaining arrivals and successors |
|:--|:--|
| $a$ | $V_j\to b(j)$; $U_i\to c(i)$; both open a bin. |
| $b(j)$ | $U_l$ with $h<l\le j$ inserts $j$; otherwise go to $a$. |
| $c(i)$ | $V_j$ with $j\ge i$ inserts $j$; $V_j$ with $j<i$ goes to $a$; $U_l\to f(\max(i,l))$. |
| $f(t)$ | $V_j$ with $j<t$ opens a bin and goes to $q(t,j)$; otherwise go to $a$. |
| $q(t,j)$ | $V_l$ with $l<t$ goes to $f(t)$; otherwise go to $b(j)$. |

No other transition opens a bin. The comparisons above prove the table by induction from $a_\varnothing$: every insertion has threshold strictly above $h$, the indices satisfy the indicated ranges after each move, and no second mixed pair at the same threshold is ever made. No competing feasible bins require any additional tie information. This argument concerns BF itself, without a truncation assumption.

## 3. Lifting a potential on two retained thresholds

Let $\mu$ put mass $z$ on $Z$, $p$ on each $V_j$ ($j\ge1$), and $2p$ on each $U_i$. It is a reference law for a **single step**, not the sampling rule for the theorem. Write $r=1$ for opening a bin and $0$ otherwise.

Consider the table on $|B|\le2$. If an insertion would produce three thresholds, erase the least one immediately and subtract $A=2/5$ from that transition's reward. Call the resulting reward $\widehat r$. For a parameter $\lambda$, we seek a potential $g$ on the retained descriptions satisfying

$$
g(s)+\lambda\le \mathbb E_{\mu}[\widehat r(s,X)+g(\widehat T(s,X))], \tag{1}
$$

where $\widehat T$ is the retained transition. We also require, for every nonempty retained $B$ and unchanged additional bins $e$,

$$
g(B\setminus\{\min B\},e)-g(B,e)\le A. \tag{2}
$$

**Lemma 2.** Under (1)–(2), the full BF process admits a bounded potential $H$ with $\mathbb E_{\mu}[r+H(s')-H(s)]\ge\lambda$ at every full state.

**Proof.** Retain the largest two thresholds, or all if fewer. Write this set as $R$ and the number omitted as $d$. Set $H(B,e)=g(R,e)-Ad$. On overflow the increase of $d$ pays exactly the truncated penalty. With omissions present, if a $U_l$ consumes an omitted threshold the retained process would consume its least threshold instead. The increase $A$ from decreasing $d$ covers the potential discrepancy by (2). If a retained threshold is consumed, the largest omitted threshold reappears as the least retained one. Again $d$ decreases by one and (2) pays for this added threshold. No other move differs: the maximum is retained and the extra bins coincide. Thus the full reward plus potential increment dominates its truncated counterpart for each arrival separately. The full state space is finite for this fixed $k$, so $H$ is bounded. $\square$

## 4. What the integer certificate checks

All symbols in this section refer to retained sets. For a family $v_B$ with any displayed extra indices fixed, put

$$
\mathcal U_B v=2p\sum_{l=1}^{h} v_{B\setminus\{\min\{j\in B:j\ge l\}\}}, \quad
m_B=2ph,\quad w_0=z,\quad w_j=p\ (j>0).
$$

This is an **unnormalized** sum. For $t>h$ let
$C_t=z+(t-1)p$, $E_{B,t}=1-m_B-C_t$.
For $j>h$ let $J_B(j)$ be $a_{B\cup\{j\}}$ if $|B|<2$, and $a_{\{h,j\}}-A$ if $|B|=2$.

Use $S=10^{12}$, $\lambda=394192166667/S$, and $\lfloor y\rfloor_S=\lfloor Sy\rfloor/S$. Set $a_\varnothing=0$. The file [certificate.txt](certificate.txt) gives $Sa_B$ for nonempty $B$: first the singletons in order, then pairs $\{x,h\}$ in increasing $h$, breaking ties by increasing $x$.

Process the sets by increasing cardinality. The remaining potential entries are **defined**, not guessed, by the following formulas. Terms with an empty summation range are zero.

**Singleton $V_j$.** Compute, for $0\le j\le k$,

$$
b_B(j)=\left\lfloor
(1-m_B)a_B-\lambda+\mathcal U_B b(j)
+2p(j-h)_+\big[J_B(j)-a_B\big]
\right\rfloor_S. \tag{3}
$$

Omit the last term entirely when $j\le h$. By the $b$ row of the table, rounding down guarantees (1).

**The $UU$ pair and its possible companion.** For $t>h$, abbreviate $C=C_t$, $E=E_{B,t}$, $P_B(t)=\sum_{j<t}w_j b_B(j)$. Compute

$$
\begin{aligned}
f_B(t)&=\left\lfloor
\frac{C-(1+C)\lambda+E(a_B+P_B(t))+\mathcal U_B(f(t)+Q^*(t))}
{1-C^2}\right\rfloor_S,\\
Q^*_B(t)&=f_B(t)+\lambda-C-Ea_B-\mathcal U_B f(t).
\end{aligned} \tag{4}
$$

Here $\mathcal U_B$ on the right uses only smaller sets and $C<1$. Define the companion potentials exactly, **without rounding**, by

$$
q_B(t,j)=-\lambda+C f_B(t)+E b_B(j)+\mathcal U_B q(t,j),\qquad j<t. \tag{5}
$$

This is equality in (1) for a $q$ state. To avoid enumerating all such states, let $Q_B(t)=\sum_{j<t}w_j q_B(t,j)$. Summing (5) gives

$$
Q_B(t)=-C\lambda+C^2 f_B(t)+E P_B(t)+\mathcal U_B Q(t).
$$

Induction on $|B|$ gives $Q_B(t)\ge Q^*_B(t)$: substitute the smaller-set lower bounds and rearrange the first inequality from rounding down in (4). In detail,
$(1-C^2)f_B(t)\le C-(1+C)\lambda+E(a_B+P_B(t))+\mathcal U_B(f(t)+Q^*(t))$.
This is precisely what is needed for $Q^*_B(t)$ not to exceed the lower estimate for $Q_B(t)$. The definition of $Q^*$ now yields $f_B(t)+\lambda\le C+Ea_B+\mathcal U_B f(t)+Q_B(t)$, i.e. (1) for $f$.

**Singleton $U_i$.** For $i>h$ compute

$$
c_B(i)=\left\lfloor-\lambda+C_i a_B
+2p(i-h)f_B(i)+2p\sum_{l>i} f_B(l)
+p\sum_{j\ge i} J_B(j)+\mathcal U_B c(i)\right\rfloor_S. \tag{6}
$$

This gives (1) by the $c$ row of the table.

**Supplied states and gradients.** The remaining Bellman checks are

$$
a_B+\lambda\le 1-m_B+\sum_{j=0}^k w_j b_B(j)
+2p\sum_{i>h}c_B(i)+\mathcal U_B a. \tag{7}
$$

Check (2) directly for $a,b,c,f$. For $q$, also check

$$
b_\varnothing(j)-q_\varnothing(t,j)
=\lambda+C_t\big(b_\varnothing(j)-f_\varnothing(t)\big)\le A,\qquad j<t. \tag{8}
$$

To see sufficiency, couple a $q_B(t,j)$ state and the same state with the minimum threshold removed using the same arrival. Neither opens a bin or inserts a threshold. Non-threshold moves in both give a previously checked $b$ or $f$ difference. When $|B|=2$ and the arrival consumes a threshold, the two resulting $q$ states still differ by deleting the minimum, now from a singleton set: if the arriving level is at most the original minimum, the smaller process removes its only threshold; otherwise both remove the larger threshold. For $|B|=1$ such an arrival consumes the $UU$ pair in the empty-set process instead, giving exactly (8). Thus (5) and induction give (2) for every $q$.

**Machine check.** [verify.cpp](verify.cpp) uses integer arithmetic with common probability denominator $D=76{,}800$. It stores $S$ times each directly computed potential and $DS(f+Q^*)$ for the aggregate. Prefix and suffix sums give $O(k^3)$ time and $O(k^2)$ working storage; pair rows can be discarded after checking. A successful run gives

| Quantity | Exact value |
|:--|--:|
| Retained sets | 32,897 |
| Direct states $a,b,c,f$ | 14,080,258 |
| Implicit $q$ states covered by the proof | 538,293,696 |
| Minimum slack in (7), multiplied by $DS$ | 574,009,738,171 |
| Maximum directly tested left side in (2), (8), multiplied by $DS$ | 30,632,615,535,897,600 |
| $ADS$ | 30,720,000,000,000,000 |

These checks prove the hypotheses of Lemma 2. The floating-point search is not used as evidence; verification needs no assumption of stationarity or mixing.

## 5. From one-step inequalities to random permutations

Let $s_t$ be the state after $t$ items and $\mu_t$ the conditional law of the next size given the observed prefix of a uniform label permutation. It is the vector of remaining frequencies, generally **not** $\mu$. For a size of mass $p_j'$ the remaining count is hypergeometric, so for $t<n$,

$$
\mathbb E[\mu_t(j)]=p_j',\qquad
\operatorname{Var}(\mu_t(j))=\frac{t\,p_j'(1-p_j')}{(n-1)(n-t)}.
$$

Cauchy–Schwarz gives $\mathbb E\|\mu_t-\mu\|_1\le\sqrt{(2k+1)/(n-t)}$. Put $K_0=1+2\|H\|_\infty$. Conditional on the prefix, replacing $\mu$ by $\mu_t$ in Lemma 2 reduces the drift by at most $K_0\|\mu_t-\mu\|_1$, regardless of how the current state depends on that prefix. Sum over $0\le t<n$, take expectations and telescope:

$$
\mathbb E_\pi[\operatorname{BF}(I_n^\pi)]
\ge n\lambda-2K_0\sqrt{(2k+1)n}-2\|H\|_\infty .
$$

Since $k$ is fixed, dividing by the known optimum and taking the tail supremum gives $R_{\rm BF}\ge6\lambda/(2+z)\ge1.1651$. This proves Theorem 1. $\square$

The argument does not imply that every sufficiently large multiset is difficult: it exhibits one sequence whose optimum grows without bound. Nor does it identify the exact ratio of this sequence; the truncated penalties are deliberately conservative.
