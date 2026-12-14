# Verification and scope · 复核与适用范围

[English argument](paper.en.md) · [中文证明](paper.zh-CN.md)

## 1. Reproduce / 复现

The proof depends on the mathematics in the note and the **integer checks** performed by `verify.cpp` on `certificate.txt`. No internet, model, random generator, numerical optimizer, or separate data file is needed. Run from this directory with a C++17 GCC or Clang target supporting signed `__int128`. The verifier takes one argument and exits nonzero on failure.

证明依赖正文数学推导和 `verify.cpp` 对 `certificate.txt` 的**整数验证**。无需联网、模型、随机数、数值优化器或其他数据文件。用支持有符号 `__int128` 的 GCC 或 Clang，在本目录执行：

```sh
sha256sum certificate.txt
g++ -std=c++17 -O2 -Wall -Wextra verify.cpp -o verify
./verify certificate.txt
```

Expected SHA-256 and result / 预期哈希与输出：

```text
23dc1d7af1d4691818e3dd43b45147d5e3133ca78d78eef0197d215ef96e508d  certificate.txt
PASS K=256, target=11651/10000
lambda=394192166667/1000000000000, masks=32897, directly computed states=14080258, implicit states=538293696
minimum a-state slack=574009738171/76800000000000000
largest tested gradient=30632615535897600/76800000000000000 <= 30720000000000000/76800000000000000
```

The certificate is plain ASCII, one integer per line, LF endings. It supplies $k+\binom k2=32{,}896$ potential values, **not** probabilities. As negative controls, replacing the first entry by $10^{12}$, dropping the last entry, and appending an extra integer all separately caused rejection (exit 1). These controls test the implementation, not the mathematical sufficiency of the inequalities.

证书为 ASCII 纯文本，每行一个整数，以 LF 换行。它给出的是 $32{,}896$ 个势函数值，**不是**概率。分别把首项改为 $10^{12}$、删去最后一项或追加一个整数，验证器均拒绝（退出码 1）。这些反例用于检查程序，不能替代正文关于不等式充分性的证明。

## 2. Arithmetic and indexing / 运算与索引

In the following formulas $D=76800$, $S=10^{12}$. A bar denotes multiplication of a potential by $S$, and a prime denotes multiplication of a probability by $D$. Form the integer numerator of $\mathcal U_B$ as follows. If $B=\{x,h\}$ with $x<h$, then
$D\mathcal U_B v=2\cdot97\,x\,v_{\{h\}}+2\cdot97(h-x)v_{\{x\}}$.
If $B=\{h\}$ only the first term remains, with weight $2\cdot97\,h$ and successor $\varnothing$. For $\varnothing$ both coefficients are zero. The labels `first` and `second` in the code refer to these two successor rows. Pair rows do not depend on other pair rows except through the supplied $a$ entries.

以下设 $D=76800$、$S=10^{12}$。上横线表示势函数乘以 $S$，撇号表示概率乘以 $D$。上式把 $\mathcal U_B$ 中的到达层级按其所消耗的阈值分为两段。单元素集合时，只有第一项，权重为 $2\cdot97\,h$，后继为空集；空集时两项权重均为零。程序中的 `first` 和 `second` 指这两种后继行。除预先给出的 $a$ 项外，二元集合对应的行不依赖其他二元集合的行。

For clarity, put $R_B=DS(f_B+Q_B^*)$, $P'_{\!S}=\sum_{j<t}w'_j\bar b_B(j)$ and $\mathcal U'_B=D\mathcal U_B$. The subscript $t$ of $f,R,C,E$ is suppressed. Equation (4) in the note becomes the following pair of **integer** operations. This is the only step with squared probability denominators.

令 $R_B=DS(f_B+Q_B^*)$、$P'_{\!S}=\sum_{j<t}w'_j\bar b_B(j)$、$\mathcal U'_B=D\mathcal U_B$，省略 $f,R,C,E$ 的下标 $t$。正文 (4) 等价于下列**整数**运算；这是唯一需要概率分母平方的地方。

$$
\begin{aligned}
\bar f_B&=\left\lfloor\frac{DC'S-D(D+C')\bar\lambda+
E'(D\bar a_B+P'_{\!S})+\mathcal U'_B R}{D^2-(C')^2}\right\rfloor,\\
R_B&=2D\bar f_B+D\bar\lambda-C'S-E'\bar a_B-\mathcal U'_B\bar f.
\end{aligned}
$$

All floors use mathematical floor, including for negative inputs (C++ truncation is corrected when the signed remainder is negative). Equations (3) and (6) need only division by $D$; (7), (8), and the direct gradients are integer comparisons after multiplication by $DS$. The rate $\lambda$ is rounded **up** to the $S^{-1}$ grid so that the reported decimal bound follows in the safe direction.

所有取整均向负无穷方向进行，包括负数（若 C++ 带符号余数为负，商再减一）。(3)、(6) 只需除以 $D$；(7)、(8) 及直接差分都乘以 $DS$ 后比较整数。$\lambda$ 按 $S^{-1}$ 网格**向上**取整，以保证所得小数下界方向正确。

**Range audit.** Every input and each directly computed $\bar a,\bar b,\bar c,\bar f$ is checked to have magnitude at most $2S$. Therefore $|\bar J|\le3S$. The displayed second identity gives $|R|\le(4+1+1+2+2)DS=10DS$. Prefix sums of $\bar b$ and weighted sums of $\bar c,\bar f$ have magnitude at most $2DS$, and the weighted insertion suffix has magnitude at most $3DS$. The numerator for $\bar f$ is bounded termwise by $(1+2+4+10)D^2S$. The numerators for $\bar b$ and $\bar c$ are bounded by $10DS$ and $12DS$, respectively. Thus even the deliberately loose bound $100D^2S<6\cdot10^{23}<2^{127}-1$ covers every arithmetic intermediate, including values formed before range checks, by induction over the rows. The input parser first reads a signed 64-bit integer and rejects failed parses before using that value. The state counters fit signed 64-bit integers. Array indices range from $0$ to $256$.

**范围核查。** 输入值及直接算出的 $\bar a,\bar b,\bar c,\bar f$ 均检查绝对值不超过 $2S$，所以 $|\bar J|\le3S$。上方第二式给出 $|R|\le10DS$。$\bar b$ 的加权前缀、$\bar c,\bar f$ 的加权和绝对值至多为 $2DS$；插入项的加权后缀至多为 $3DS$。求 $\bar f$ 时分子各项绝对值之和至多为 $17D^2S$；求 $\bar b,\bar c$ 时分别至多为 $10DS$ 和 $12DS$。因此按行归纳，即使尚未执行本行范围检查，所有算术中间量也都在宽松界 $100D^2S<6\cdot10^{23}<2^{127}-1$ 内。输入先读取为有符号 64 位整数，读取失败时立即拒绝。状态计数用有符号 64 位整数足够；数组下标范围为 $0$ 至 $256$。

## 3. Separate Python audit / 独立 Python 复算

```sh
python3 audit.py --all
```

Only Python's standard library is required. This additional check uses arbitrary-precision integers and no compiled component. Omitting `--all` skips the complete $k=256$ compressed pass. The full output for the supplied files is:

只需 Python 标准库。该额外检查使用任意精度整数，不调用编译后的程序。省略 `--all` 时会跳过 $k=256$ 的完整压缩验证。所附文件的完整输出如下：

```text
Compressed PASS: k=6, min slack numerator=2007008084, max gradient numerator=699995114923446, common denominator=1800000000000000
Literal PASS: k=6, states=959, capacity transitions=982787, explicit q sums=63
Compressed PASS: k=256, min slack numerator=574009738171, max gradient numerator=30632615535897600, common denominator=76800000000000000
Literal PASS: k=256, states=314, capacity transitions=450414, explicit q sums=39
```

The literal test scales every bin capacity and size by $240\cdot3^{k-1}$, then chooses a fullest feasible bin by comparing integer loads. At $k=6$ it enumerates every threshold subset and every allowable extra-bin description, including all choices of forgotten smaller indices inside live pairs. It does not enumerate all orderings of the bins; the proof excludes choice-changing ties. The smaller instance uses its own witness and rate, not the main bound. At $k=256$ the literal tests cover **selected** boundaries, including the full 256-threshold set. For each tested abstract state the code checks the original lifted conditional inequality and, for tested $f$ states, explicitly sums (5) and compares it with $Q^*$. These literal tests are regression checks. Coverage of the full-size process comes from the proof of the transition table, Lemma 2, equations (3)–(8), and the complete compressed verification, **not** extrapolation from these samples.

逐箱检查把箱容量和物品尺寸放大 $240\cdot3^{k-1}$ 倍，直接比较整数体积来选择最满的可用箱。$k=6$ 时枚举全部阈值子集、允许的额外箱状态及每个活动二元箱中被省略的较小层级。无须枚举箱子排列，正文已排除会影响选择的并列。小实例用独立的证书和收益率，并不验证主定理中的数值。$k=256$ 时逐箱检查只覆盖**选定**边界情形，包括同时存在全部 256 个阈值。还逐个检查所选状态提升后的真实过程单步不等式，对所选 $f$ 状态显式求和 (5) 并与 $Q^*$ 比较。这些是回归测试。完整大实例的覆盖来自转移表证明、引理 2、(3)–(8) 和完整的压缩验证，**不是**对样本的外推。

## 4. Optional witness discovery / 可选的证书搜索

```sh
g++ -O3 -std=c++17 -shared -fPIC search.cpp -o search.so
OPENBLAS_NUM_THREADS=1 python3 search.py 256 0.03 0.4 alternative.txt
./verify alternative.txt
```

The optional Linux search uses NumPy and SciPy. It replaces the floors by unrounded affine relations, treats $\lambda$ and the nonempty $a_B$ as unknowns, sets (7) to equality, and applies matrix-free GMRES. It then rounds the $a_B$ values to the grid. The checked certificate need not be reproduced bit for bit by a different solver or platform. Only an integer pass matters. Tested with GCC 14.2, Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

上述可选 Linux 搜索依赖 NumPy 和 SciPy。先去掉取整，利用仿射关系，把 $\lambda$ 和非空集合的 $a_B$ 当作未知量，将 (7) 取等号，用不显式构造矩阵的 GMRES 求解，最后将 $a_B$ 舍入到网格上。不同求解器或平台未必生成字节完全相同的证书。是否成立只看整数检查。测试环境：GCC 14.2、Python 3.12.16、NumPy 2.3.5、SciPy 1.17.0。

## 5. Scope of literature check / 文献核查范围

The [TCS500 assessment file](https://vaclavrozhon.github.io/TCS500/solution-assessments.json) listed TCS-7381 as likely open at its 23 November 2026 review. Its lower-bound discussion misses [WADS 2025, Theorem 10](https://doi.org/10.4230/LIPIcs.WADS.2025.26), which is the numerical comparison used here. Searches for subsequent Best Fit random-order lower bounds, including the [OpenAI math overview](https://github.com/openai/math/blob/main/overview.tex) and [history](https://github.com/openai/math/blob/main/history.md), did not establish a different benchmark resolution. An additive-hardness result for offline bin packing is not a random-order Best Fit result. Search coverage is imperfect; no claim of being the latest or first result follows. The remaining target is two-sided determination, not merely an improved lower bound.

[TCS500 评估记录](https://vaclavrozhon.github.io/TCS500/solution-assessments.json) 于 2026 年 11 月 23 日将 TCS-7381 列为很可能仍开放，但其下界说明漏掉了 [WADS 2025 的定理 10](https://doi.org/10.4230/LIPIcs.WADS.2025.26)，本文比较的是该定理的数值。后续检索包括上述 OpenAI 数学成果总览与历史，未核实到原题已获解决。离线装箱的加性近似困难性与随机顺序 Best Fit 是不同问题。检索不保证穷尽，不能据此声称最新或首创。原题仍要求双侧确定常数，不能只给下界。
