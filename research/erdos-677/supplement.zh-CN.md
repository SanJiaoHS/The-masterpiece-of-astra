# 扩大不相交整数段中新增素因子定理的适用范围

*《[两段连续整数中，后一段独有的素因子](paper.zh-CN.md)》补遗 · 2026 年 12 月 14 日 · [English](supplement.en.md)*

> 本文由 AI 生成，未经同行评审。这里加强了 [Erdős 第 677 题](https://www.erdosproblems.com/677) 的一个部分结果，仍未解决原问题；不主张首创性。

## 1. 结论

沿用正文记号。设 $0\le n$、$n+k\le m$，$R_k(n,m)$ 表示能整除 $(m,m+k]$ 中某一项，却不能整除 $(n,n+k]$ 中任何一项的素数个数。对 $x>e$，令

$$
D(x)=\frac{(\log x)^{3/2}}{\sqrt{\log\log x}}.
$$

**定理 A.** 存在绝对常数 $c_0>0$，使得

$$
\min_{0\le n,\ n+k\le m\le\exp(c_0 D(k))} R_k(n,m)
\sim\frac{k}{\log k}\qquad(k\to\infty).
\tag{A1}
$$

在此范围内，若 $m/k\to\infty$，则 $R_k(n,m)\log k/k\to\infty$。因此，如果后段乘积的每个素因子都整除前段乘积，那么当 $k$ 充分大时，必须有

$$
\log m>c_0 D(k).
\tag{A2}
$$

特别地，两段最小公倍数相等时也满足此界。更一般地，若 $M_k(m)\mid M_k(n)$，则由正文的命题 3，**任取**后段一项与前段一项作比，所得既约分数的分子与分母之和 $H$ 都满足 $H\ge(1-o(1))\log(m/k)\ge(c_0-o(1))D(k)$。这里用到了 $\log k=o(D(k))$。

由于 $D(k)/(\log k\,\log\log k)\to\infty$，新结果扩大了正文的适用范围。它仍是渐近结论，未给出 $c_0$ 的数值或最小可用的 $k$。

## 2. 用已发表的倒数指数和估计证明

只要能将正文引理 2 的适用条件扩大到

$$
|z|/X\to\infty,\qquad |z|\le\exp(CD(X))
\tag{A3}
$$

且 $C>0$ 为绝对常数，正文第 2 节的其余论证便不需改动。具体而言，在 (A1) 中取 $c_0=C/2$，则每次逼近中所用的有限个固定傅里叶模式，即使乘上固定常数因子，当 $X=k$ 充分大时，频率仍满足 (A3) 的上界。

为验证 (A3) 中的倒数素数和估计，只需修改正文第 3.1 节的高频部分。记 $L=\log X$、$F=|z|/X$。当 $F\le X$ 时，正文低频部分的论证，包括固定的六阶导数估计，完全适用。以下设 $F>X$。正文中仅在满足下列条件的二进尺度 $N$ 上需要式 (9)：

$$
X^{1/2}\ll N\ll X,\qquad
F^{1/2}\ll |v|/N\ll F .
\tag{A4}
$$

这里 $N$ 的上界在第一类和中来自 $N\asymp X/r$、$r\ge1$，在第二类和中来自 $MS\asymp X$、$S\gg X^{1/4}$。可取 $N$ 为 2 的整数次幂。

在 Pétermann [A，第 209–210 页，引理 C1] 中，取该引理自身的参数 $k=1$、$\varepsilon=1/3$，得存在绝对常数 $\gamma>0$，使对所有充分大的 $N$、$|v|\ge N^{4/3}$ 及 $(N,2N]$ 的任意子区间 $J$ 均有

$$
\left|\sum_{j\in J\cap\mathbb Z}e(v/j)\right|
\ll N\exp\left(-\gamma\frac{(\log N)^3}{(\log |v|)^2}\right).
\tag{A5}
$$

一般子区间可通过两个前缀和作差得到；若 $v$ 为负则取共轭。由 (A4) 可知 $|v|/N\gg X^{1/2}\gg N^{1/2}$，因而满足 $|v|$ 的下界。对于 (A4) 中任意固定的尺度常数，最终都有 $\log N\ge L/3$ 及 $\log|v|\le 2C D(X)$，后者来自 $|v|\ll XF=|z|$。于是

$$
\gamma\frac{(\log N)^3}{(\log|v|)^2}
\ge\frac{\gamma}{108C^2}\log L .
$$

固定充分小的 $C>0$，使 $\gamma/(108C^2)>40$。这便在所需范围内证明了正文的式 (9)。接下来由正文第 3.2 节将该估计转到素数求和，再由第 2 节得 (A1) 及比值趋于无穷的结论。其余推论与正文相同。$\square$

### 核查 (A5) 的输入

为完整起见，也可从 Karatsuba 的导数判据 [B，第 244 页，定理 1；A，引理 C] 直接推出 (A5)。以下参数说明该估计对 $v$ 是一致的。令 $w=\log|v|/\log N-1\ge1/3$、$d=\lceil64w\rceil$、$f(t)=v/t$。取区间 $[N,2N]$，判据中的两个整数参数都取 $N$。对每个 $j\ge1$，

$$
2^{-j-1}N^{w-j}\le |f^{(j)}(t)|/j!\le N^{w-j}.
$$

当 $j=d+1$ 时，右端不超过 $N^{-63j/64}$。对所有满足 $6w\le j\le12w$ 的整数 $j$，有 $2\le j\le d$ 且 $1/12\le w/j\le1/6$。当 $N\ge2^{72}$ 时，由此得

$$
N^{-15j/16}\le |f^{(j)}(t)|/j!\le N^{-3j/4},
$$

因为 $(j+1)\log 2/\log N\le j/48$。这样的阶数至少有 $6w-1\ge3w\ge d/24$ 个。于是可在原判据中取 $(c_0,c_1,c_2,c_3,c_4)=(1/24,63/64,15/16,3/4,1/64)$；特别地，$c_2+c_4<c_1$。该判据将每个前缀和的模控制在 $O(N^{1-\eta/d^2})$ 以内，其中 $\eta>0$ 为绝对常数。由于 $d\le67w\le67\log|v|/\log N$，即得 (A5)，调整端点至多相差一项。

## 3. 用素数和估计作交叉核查

Suzuki [C，第 14 页，引理 7] 还给出一条直接推导路径。该文为预印本，第 2 节的证明不依赖它。两条路径使用了相关的 Vinogradov 型估计，因而这只是在核查从指数和到本题的推导，并非对底层方法的独立验证。

在该引理中取 $A=10$，存在固定的 $B\ge1$，对满足 $P<P'\le2P$ 和 $\log P\ge B(\log Q)^{2/3}(\log\log Q)^{1/3}$ 的实数 $P,P',Q\ge4$，有

$$
\left|\sum_{P<p\le P'}e(Q/p)\right|
\ll \left(P(\log Q)^{-10}+P^{3/2}Q^{-1/2}\right)(\log Q)^5 .
\tag{A6}
$$

取 $Q=|z|$，必要时仍取共轭。当 $F\le L^{40}$ 时，如正文一样使用分部求和与素数定理。否则将 $(aX,bX]$ 分成有界个满足 (A6) 要求且 $P\asymp X$ 的区间。由 (A3)，

$$
B(\log Q)^{2/3}(\log\log Q)^{1/3}
\le \big(B(3/2)^{1/3} C^{2/3}+o(1)\big)L .
$$

必要时进一步缩小 $C$ 使常数小于 $1/2$。由于 $\log P=L+O(1)$，此时可应用该引理。将 (A6) 乘以 $L/X$ 后，由 $L\le\log Q\ll L^{3/2}$、$F>L^{40}$ 得

$$
O\big(L^{-4}+L^{17/2} F^{-1/2}\big)=o(1).
$$

这也证明了 (A3) 范围内的素数倒数指数和估计，所用绝对正常数可能更小。

## 来源

- **[A]** Y.-F. S. Pétermann, [On an estimate of Walfisz and Saltykov for an error term related to the Euler function](https://www.numdam.org/article/JTNB_1998__10_1_203_0.pdf#page=8), *Journal de Théorie des Nombres de Bordeaux* **10** (1998), 203–236，引理 C、C1。
- **[B]** A. A. Karatsuba, [Estimates for trigonometric sums by Vinogradov's method and some applications](https://www.mathnet.ru/eng/tm3044), *Trudy Mat. Inst. Steklov.* **112** (1971), 241–255，定理 1，[俄文原文，第 244 页](https://www.mathnet.ru/links/d94ecbb89d655f3652d1eaf3a102e67d/tm3044.pdf#page=4)。英译文载 *Proc. Steklov Inst. Math.* **112**，251–265。
- **[C]** Y. Suzuki, [On error term estimates à la Walfisz for mean values of arithmetic functions](https://arxiv.org/pdf/1811.02556v2#page=14)，arXiv:1811.02556v2 (2018)，引理 7，条件 (26)。
