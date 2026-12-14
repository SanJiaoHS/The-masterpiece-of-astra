# 两段连续整数中，后一段独有的素因子

*关于 [Erdős 第 677 题](https://www.erdosproblems.com/677) 的研究札记 · 2026 年 12 月 14 日 · [English](paper.en.md)*

> 本文由 AI 生成，未经同行评审。[核查记录](REVIEW.md) 说明了文献检索范围；本文不主张首创性。

## 摘要

两段互不相交的连续正整数各有 $k$ 项。有多少素数能整除后一段中的某一项，却不能整除前一段中的任何一项？设后一段从 $m+1$ 开始。对任意固定的 $0<c<1/(2\log 2)$，在 $m\le k^{c\log\log k}$ 范围内，我们证明这类素数的个数一致地至少为 $(1-o(1))k/\log k$，且这一主项不能改进。若再有 $m/k\to\infty$，则该个数与 $k/\log k$ 的比值趋于无穷。因此当 $k$ 充分大时，两段的最小公倍数在此范围内不可能相等。证明的关键是选取一个傅里叶模式来区分两段的整除指标，并估计相位含素数倒数的指数和。我们还给出一个独立的有限不等式，限制假设两段最小公倍数相等时，跨段两项可能出现的有理比值。

**结论的边界。** 这是第 677 题的部分结果，未解决原问题。本文不给出 $k$ 的具体起始阈值，也不排除任意大的 $m$。渐近结论来自解析证明，不依赖有限计算外推。

## 1. 结果与背景

本文的对数均为自然对数。记

$$
P_k(s)=\prod_{j=1}^k(s+j),\qquad M_k(s)=\operatorname{lcm}_{1\le j\le k}(s+j).
$$

设 $n,m,k$ 为整数，满足 $k\ge1$、$n\ge0$、$m\ge n+k$。定义

$$
R_k(n,m)=\#\{p>k:\ p\text{ 为素数},\ p\mid P_k(m),\ p\nmid P_k(n)\}.
$$

每个不超过 $k$ 的素数在任意 $k$ 个连续整数中都有倍数，所以这里数到的是后一段**所有**新增的素因子。Erdős 问 $M_k(n)=M_k(m)$ 能否成立。一旦相等，就必有 $R_k(n,m)=0$。事实上，只要 $P_k(m)$ 的每个素因子都是 $P_k(n)$ 的素因子，便有此结论。

**定理 1.** 固定 $0<c<1/(2\log 2)$。当 $k\to\infty$ 时，

$$
\min_{0\le n,\ n+k\le m\le k^{c\log\log k}} R_k(n,m)
\sim\frac{k}{\log k}.
\tag{1}
$$

在这一范围内，沿任意满足 $m/k\to\infty$ 的序列，均有

$$
\frac{R_k(n,m)\log k}{k}\longrightarrow\infty .
\tag{2}
$$

取 $n=0,\ m=k$，就有 $R_k(0,k)=\pi(2k)-\pi(k)$，这给出了 (1) 的上界。对于任何满足 $k\to\infty$ 的假想反例序列，(1) 给出

$$
\liminf\frac{\log m}{\log k\,\log\log k}\ge\frac1{2\log 2}.
\tag{3}
$$

特别地，无论固定的 $A$ 有多大，当 $k$ 充分大时，$m\le k^A$ 范围内都没有反例。

Balasubramanian、Shorey 和 Waldschmidt [1，第 5 节] 研究了两段等长、不相交的连续整数在乘积素因子集合相同时的位置界。Danesh 和 Bianchetti [2，定理 23] 给出了最小公倍数相等时两段的间距和位置下界。本文研究一个有方向性的问题：后一段乘积中有多少个素因子不在前一段乘积中出现？我们让 $k$ 变化，不要求两段最小公倍数的素数幂完全相同。这与对某个固定的小 $k$ 求出全部解是不同的问题。

## 2. 从素数倒数指数和到新增素因子

记 $e(t)=\exp(2\pi i t)$。先陈述所需的解析引理，证明见第 3 节。

**引理 2（倒数相位）.** 固定 $0<a<b$ 和 $0<c<1/(2\log 2)$。设 $X\to\infty$，实数 $z$ 满足 $|z|/X\to\infty$ 且 $|z|\le X^{c\log\log X}$。则

$$
\frac{\log X}{X}\sum_{aX<p\le bX} e(z/p)\longrightarrow 0 ,
\tag{4}
$$

其中只对素数求和。若 $|z|$ 的上界多出一个固定常数因子，可以稍微增大 $c$ 将其吸收，同时仍保持 $c<1/(2\log 2)$。

固定 $1<a<b$，采用下列未归一化的平均：

$$
\mathcal A_k(F)=\frac{\log k}{k}\sum_{ak<p\le bk} F(p).
$$

由素数定理，它的总质量趋于 $b-a$。置 $u=p/k$。对 $s=n,m$，定义

$$
Z_s(p)=\mathbf 1_{\{p\mid P_k(s)\}}
=\mathbf 1_{[1-1/u,\,1)}(\{s/p\}).
\tag{5}
$$

花括号表示小数部分。大于 $s$ 的第一个 $p$ 的倍数与 $s$ 的距离为 $p(1-\{s/p\})$；此距离不超过 $k$ 恰好等价于整除指标为 1。特别地，小数部分为零时不计入。

在定理 1 的范围内，若 $s/k\to\infty$，则在 $\mathcal A_k$ 下，数对 $(u,\{s/p\})$ 的分布弱收敛于 $[a,b]\times(\mathbb R/\mathbb Z)$ 上的 $du\,dt$，总质量为 $b-a$。对于零频率，这就是素数定理。对于每个非零傅里叶模式 $h$，在各子区间上取 $z=hs$ 应用 (4)，再用阶梯函数逼近 $u$ 的连续函数，即得所需结论。形如 $u$ 的连续函数乘以 $t$ 的傅里叶模式的有限和，在该乘积空间的连续函数中一致稠密。(5) 中弧段的边界面积为零，因此可用连续函数从上下两侧逼近，得到

$$
\mathcal A_k(Z_s)\ \longrightarrow\ \int_a^b \frac{du}{u}=\log(b/a).
\tag{6}
$$

**定理 1 的证明。** 设 $m/k\to\infty$。为证 (2)，反设其左端沿某个子序列有界。进一步取子序列，使得 $n/k$ 和 $(m-n)/k$ 各自要么有界，要么趋于无穷。

*情形一：$n/k$ 有界。* 选取足够大的固定 $a$，使 $ak>n+k$。此时 $p>ak$ 不可能整除 $P_k(n)$。对 $s=m$ 应用 (6)，可知对每个固定的 $b>a$，(2) 左端的下极限都至少为 $\log(b/a)$。

*情形二：$(m-n)/k$ 有界。* 选取固定的 $a$ 使 $ak>m-n+k-1$。任何 $p>ak$ 都不可能同时整除两段中的某一项，否则两项的正差是 $p$ 的倍数，却又小于 $p$。由 (6) 得到同一下界。

*情形三：$n/k$ 和 $(m-n)/k$ 均趋于无穷。* 只需一个检验函数：

$$
W(p)=e((n+k/2)/p).
$$

取 $s=n$，利用上述边缘分布极限可得

$$
\mathcal A_k(WZ_n)\ \longrightarrow\
\int_a^b\int_{1-1/u}^1 e(t+1/(2u))\,dt\,du
=\int_a^b\frac{\sin(\pi/u)}{\pi}\,du.
\tag{7}
$$

另一方面，$\mathcal A_k(WZ_m)\to0$。先将 $Z_m$ 换成 $(u,\{m/p\})$ 的连续函数。它的每个傅里叶模式 $h$ 乘以 $W$ 后，频率为 $z=n+k/2+hm$。当 $h\ge0$ 时有 $z\ge n$；当 $h\le-1$ 时有 $|z|\ge m-n-k/2$。因此 (4) 对每个固定 $h$ 都适用，包括 $0$ 和 $-1$。如上作一致逼近，便得连续函数情形的抵消。由于 $|W|=1$，换回 $Z_m$ 时的误差不超过不带权的逼近误差；由 $s=m$ 的边缘分布极限，这一误差可任意小。**这里并未假设两个相位联合独立。**

两个零一指标满足

$$
2 Z_m(1-Z_n)=|Z_m-Z_n|+Z_m-Z_n .
$$

由 (6)，最后两个带正负号的项在平均后极限相消。又有 $\mathcal A_k(|Z_m-Z_n|)\ge|\mathcal A_k(W(Z_n-Z_m))|$，于是

$$
\liminf\frac{R_k(n,m)\log k}{k}
\ge \frac12\int_a^b\frac{\sin(\pi/u)}{\pi}\,du .
\tag{8}
$$

三个情形中的下界都随 $b\to\infty$ 而无界，因为 (8) 积分号内的函数与 $1/u$ 等价。取极限的顺序是：先固定 $a,b$，再令 $k$ 趋于无穷，最后让 $b$ 任意大。于是与所取子序列有界矛盾，(2) 得证。

最后，若 $m/k$ 沿某个子序列有界，则因 $n+k\le m$，区间 $(m,m+k]$ 内的每个素数都是新增素因子。对固定的 $C$，由素数定理，$\pi(m+k)-\pi(m)\sim k/\log k$ 在 $k\le m\le Ck$ 上一致成立。若 (1) 的下界被突破一个固定比例，就能取出 $m/k$ 有界或趋于无穷的子序列；这两种情形均已排除。(1) 得证。$\square$

## 3. 引理 2 的证明

记 $L=\log X$、$F=|z|/X$。下文隐含常数可依赖 $a,b,c$，但在指定范围内与 $z$ 无关。使用带余项的经典素数定理 [3]：

$$
\sum_{j\le x}\Lambda(j)=x+O_A(x/(\log x)^A)
\qquad\text{对任意固定的 }A>0,
$$

其中 $\Lambda$ 为冯·曼戈尔特函数。若 $F\le L^{10000}$，在 $(aX,bX]$ 上作分部求和得

$$
\sum_{aX<j\le bX}\Lambda(j)e(z/j)
=\int_{aX}^{bX}e(z/v)\,dv+O_A\big(X(1+F)L^{-A}\big).
$$

一次分部积分即知该积分为 $O_{a,b}(X/F)$，故取 $A=10003$ 就得到此范围内所需的 $o(X)$ 估计。这一步覆盖了 $F$ 趋于无穷但增长任意缓慢的情形。

### 3.1. 单变量估计

设 $F>L^{10000}$。取 $N\gg X^{1/2}$，令 $J\subseteq(N,2N]$ 为任意区间，$G=|v|/N$ 满足

$$
F^{1/2}\ll G\ll F .
$$

则一致地有

$$
\left|\sum_{j\in J\cap\mathbb Z}e(v/j)\right|\ll N L^{-40}.
\tag{9}
$$

上述尺度比较允许固定的正常数因子。这里详述证明，因为如果导数估计的常数随阶数变化而不受控制，就不足以得到所述范围。

对整数 $d\ge3$，记 $D=2^d$。在 $(N,2N]$ 上，$v/t$ 的 $d$ 阶导数符号不变，其绝对值介于

$$
\lambda=2^{-d-1}d!\,G N^{-d}
\quad\text{与}\quad B=d!\,G N^{-d}
$$

之间。必要时对指数和取共轭。由 Arias de Reyna 的显式导数估计 [4，式 (2)]，(9) 左端除以 $N$ 后不超过

$$
O\left(\frac{d+1}{N}+
\left(\frac{2^{d+1}}N\right)^{2/D}
+\left(\frac{2^{d+1}d!\,G}{N^d}\right)^{1/(D-2)}
+\left(\frac{2^{d+1}}{d!\,G}\right)^{2/D}\right).
\tag{10}
$$

此处的隐含常数为绝对常数。具体地说，当区间长度 $Y$ 满足 $\lfloor Y\rfloor>d$ 时，文献给出的上界为 $11Y$ 乘以下列三者的最大值：$(B/(\lambda Y))^{2/D}$、$(B^2/\lambda)^{1/(D-2)}$、$(\lambda Y^d)^{-2/D}$。因 $2d\le D$，乘上 $Y$ 后，$Y$ 的所有幂次均非负，故可用 $N$ 替换 $Y$。更短的区间及端点调整至多贡献 $O(d+1)$。

当 $F\le X$ 时，取 $d=6$。此时 $G\gg L^{5000}$ 且 $G\ll X$，因此最后一项为 $O(L^{-5000/32})$，其他各项均以 $X$ 的固定负幂衰减。当 $F>X$ 时，取

$$
d=\lceil 2c\log\log X\rceil+4,\qquad D\ll L^{2c\log 2}.
$$

此时 $G\gg X^{1/2}$、$G\ll X^{c\log\log X}$、$2^{d+1}d!=X^{o(1)}$，且 $N^d\ge X^{c\log\log X+2-o(1)}$。所以对充分大的 $X$，(10) 中三个幂式的底数都不超过 $X^{-1/3}$。它们的贡献为 $O(\exp(-C L^{1-2c\log 2}))$，其中 $C>0$。因 $2c\log 2<1$，此量为 $O(L^{-40})$，从而 (9) 得证。

### 3.2. 转到素数求和

记 $U=X^{1/4}$，用下标 $\le U,>U$ 表示将算术函数限制在相应范围。令 $\mu$ 为莫比乌斯函数，$\mathbf1(j)=1$，$\ell(j)=\log j$，$*$ 表示狄利克雷卷积。Vaughan 恒等式可写为

$$
\Lambda=\mu_{\le U}*\ell-\mu_{\le U}*\Lambda_{\le U}*\mathbf1
+\Lambda_{\le U}+\mu_{>U}*\Lambda_{>U}*\mathbf1.
\tag{11}
$$

由 $\ell=\Lambda*\mathbf1$ 及 $\mu*\mathbf1=\mathbf1_{\{1\}}$ 展开即可验证。当 $X$ 充分大时，第 3 项在所取区间上恒为零。

在 (11) 的前两项中，外层变量 $r$ 至多为 $U^2=X^{1/2}$。第 1 项外层系数的模至多为 $1$；第 2 项的至多为 $\sum_{j\mid r}\Lambda(j)=\log r$。内层变量 $j$ 位于 $(aX/r,bX/r]$，相位为 $z/(rj)$，并可能带有权重 $\log j$。将此区间分成有界个尺度为 $N\asymp X/r$ 的二进区间。此时 $G\asymp F$，故由 (9)、对对数权重分部求和及 $\sum_{r\le U^2}1/r=O(L)$，可得总贡献为 $O(XL^{-38})$。

对 (11) 的最后一项，合并变量，得到 $r>U$ 与 $s>U$，对应系数分别为 $\mu(r)$ 和 $\sum_{j\mid s,\,j>U}\Lambda(j)$，均为 $O(L)$。将求和范围分成 $O(L^2)$ 个二进矩形，必要时交换变量，使其尺度 $M,S$ 满足 $M\ge S$、$MS\asymp X$、$M\gg X^{1/2}$、$S\gg X^{1/4}$。以 $r\sim M$ 表示 $M<r\le2M$，对 $s$ 同理。一个矩形的贡献为

$$
T=\sum_{\substack{r\sim M,\ s\sim S\\ aX<rs\le bX}}
\alpha_r\beta_s e(z/(rs)).
$$

端点限制可吸收到系数中。对 $r$ 使用柯西–施瓦茨不等式，再展开平方得

$$
|T|^2\ll M L^4\sum_{s,t\sim S}
\left|\sum_{r\in J(s,t)\cap\mathbb Z}
 e\big(z(1/s-1/t)/r\big)\right|,
$$

其中 $J(s,t)$ 是 $(M,2M]$ 与两个乘积约束区间的交集。满足 $|s-t|\le S F^{-1/2}$ 的数对至多有 $O(S^2 F^{-1/2}+S)$ 个，对其使用平凡上界 $O(M)$。对其他数对，

$$
\frac{|z(1/s-1/t)|}{M}\asymp F\frac{|s-t|}{S},
$$

故可用 (9)。于是

$$
|T|^2\ll X^2 L^4(F^{-1/2}+S^{-1}+L^{-40})\ll X^2 L^{-36}.
$$

对矩形求和得到 $o(X)$。结合小 $F$ 情形，即得 $\Lambda$ 加权和的抵消。指数至少为 2 的素数幂总贡献至多为 $O_b(\sqrt X L^2)$。余下的素数项中，将 $\log p$ 替换为 $\log X$ 所产生的误差由素数定理知为 $O_{a,b}(X/L)$。这就证明了 (4)。$\square$

## 4. 跨段两项比值的有限限制

下面的结论利用了**素数幂**，只要求 $M_k(m)\mid M_k(n)$。对整数 $r\ge1$，定义 $L_0(r)=\operatorname{lcm}(1,\ldots,r)$，并记 $\psi(r)=\log L_0(r)$。

**命题 3.** 设 $k\ge2$，且 $M_k(m)\mid M_k(n)$。任取前段的一项 $x$ 和后段的一项 $y$。将 $y/x=b/a$ 写成既约分数，所以 $1\le a<b$。令 $H=a+b$、$q=\lfloor k/b\rfloor$、$s=k-\lceil k/b\rceil$。则

$$
(m/k)^s\ \le\ \frac{m^s q!}{(k-1)!}
\ \le\ L_0(H(k-1)).
\tag{12}
$$

**证明。** 令 $S$ 为后段中所有不是 $b$ 的倍数的项组成的集合，则 $|S|\ge s$。若素数幂 $P$ 整除某个 $y+j\in S$，由最小公倍数的整除假设可知 $P$ 也整除前段中的某项 $x+i$。故 $P$ 整除

$$
a(y+j)-b(x+i)=aj-bi .
$$

因 $b\nmid y+j$ 且 $(a,b)=1$，此整数非零。其绝对值至多是 $H(k-1)$，故 $\operatorname{lcm}(S)\mid L_0(H(k-1))$。

对每个素数幂 $P=p^e$，记 $S$ 中 $P$ 的倍数个数为 $c_P$。整个后段内 $P$ 的倍数至多有 $1+\lfloor(k-1)/P\rfloor$ 个，其中至少有 $\lfloor k/(bP)\rfloor$ 个是 $bP$ 的倍数，已被剔除。因此

$$
\max(c_P-1,0)
\le\left\lfloor\frac{k-1}{P}\right\rfloor-\left\lfloor\frac{q}{P}\right\rfloor .
$$

右端非负，且这里并不要求 $b$ 和 $P$ 互素。对每个素数 $p$，将上式对所有 $e\ge1$ 求和，便知 $\prod_{z\in S}z/\operatorname{lcm}(S)$ 整除 $(k-1)!/q!$。每个 $z$ 都大于 $m$，这证明了 (12) 中的第二个不等式。第一个不等式则来自 $(k-1)!/q!\le k^{k-1-q}\le k^s$。$\square$

**推论 4.** 沿任意满足 $M_k(m)\mid M_k(n)$、$k\to\infty$ 的序列，对两段中任取的两项均一致地有

$$
H\ge(1-o(1))\log(m/k)
\ge\left(\frac1{2\log 2}-o(1)\right)\log k\,\log\log k .
\tag{13}
$$

这是因为上述整除关系蕴含 $R_k(n,m)=0$，从而 (3) 成立。对 (12) 取对数，并用 $\psi(r)\sim r$，得 $s\log(m/k)\le(1+o(1))H(k-1)$。由于 $s\ge\lfloor k/2\rfloor$，先知 $H\to\infty$，继而 $b>H/2\to\infty$，于是 $s/k\to1$。(13) 得证。特别地，在这样的序列中，任何固定有理数都不可能无限次成为两段中某两项的比值。

## 参考文献

1. R. Balasubramanian, T. N. Shorey and M. Waldschmidt, [On the maximal length of two sequences of consecutive integers with the same prime divisors](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ActaMathHungar54-1989.pdf), *Acta Math. Hungar.* **54** (1989), 225–236。特别是第 5 节，讨论乘积素因子集合相同，而非逐项相同。
2. P. Danesh and R. Bianchetti, [Prime-Power Transport and a Three-Site Reduction](https://doi.org/10.14445/22315373/IJMTT-V72I9P101), *Int. J. Math. Trends Technol.* **72** (9) (2026), 1–33。
3. D. R. Johnston and A. Yang, [Some explicit estimates for the error term in the prime number theorem](https://arxiv.org/abs/2204.01980)，2022 年预印本。这里只需第 3 节所述较弱的经典余项。
4. J. Arias de Reyna, [Explicit van der Corput's $d$-th derivative estimate](https://arxiv.org/pdf/2407.02094)，2024 年，第 1 页，式 (2)。本文对三个常数统一采用上界 $11$。
