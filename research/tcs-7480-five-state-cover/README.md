# TCS-7480 · Five states / 五状态

**AI-generated research draft, 14 December 2026. Not peer reviewed or Lean-checked.**
**AI 生成的研究草稿，2026 年 12 月 14 日。未经同行评审，未做 Lean 形式化。**

- [中文论文](paper-zh.md) · [English paper](paper-en.md)
- [精确整数证明程序 / Exact integer verifier](verify.cpp) · [输出 / Output](verification.txt)
- [独立交叉核验 / Independent checks](crosscheck.py) · [输出 / Output](crosscheck.txt)

## 证明到哪里了？

这里给出一份计算机辅助证明：**五状态**、有限、不可约、可逆、离散时间，从平稳分布出发，起点在第 0 步已访问。允许任意非负边权、缺边和不均匀的自环，只要求正权边连通。平均覆盖时间至少为 $25/3$，等号仅在无自环 $K_5$ 简单随机游走成立。无自环时还给出偏离均匀转移概率的定量下界。

一般状态数的 Aldous–Fill 猜想**仍未由本文解决**。第 2 节对任意 $n\ge3$ 适用，但只估计首次见到第三个不同状态的时刻。关键消元和多项式验证在这里限于 $n=5$。本文不满足 [TCS500](https://vaclavrozhon.github.io/TCS500/) 对整题和 Lean 证明的验收要求，不主张优先权。已查来源与背景见论文末尾，未把预印本结果当作无需证明的前提。

## What is proved?

The proposed computer-assisted argument is for **exactly five states**, stationary initialization and discrete-time irreducible reversible chains. It covers arbitrary nonnegative conductances, missing edges with connected support, and arbitrary holding masses. It claims the sharp bound $25/3$, with equality only for simple random walk on the loopless complete graph. The variance surplus in (1) concerns the loopless case.

The general Aldous–Fill conjecture is not resolved here. Section 2 applies at all orders $n\ge3$ but estimates third discovery only. The cancellation and sign computation used for cover time are specific to order five. This is not a Lean submission or full solution to [TCS500](https://vaclavrozhon.github.io/TCS500/) problem TCS-7480. No priority claim is made; see the papers' references for the sources checked.

## Reproduce / 复现

From this directory, with a C++17 compiler and optionally Python 3:

~~~sh
c++ -O3 -std=c++17 verify.cpp -o verify && ./verify
python3 crosscheck.py
~~~

The programs require no input data, network access or third-party packages. The C++ program is the finite part of Lemma 2. It constructs (7) from scratch and checks all cones up to vertex relabeling; a positive run ends with **PASS**. Bounds checks remain active regardless of compiler assertion settings. The Python program is a separate diagnostic, not required for the sign proof. It computes exactly with fractions on all 728 connected simple labeled graphs of order five and 32 weighted cases, testing each both without and with holding.

两份程序不读取输入数据，不需要网络或第三方库。C++ 程序从头构造式 (7)，按顶点重标号去重，对每个锥做有限整数验证。它是引理 2 的证明环节；成功时最后一行含 **PASS**。Python 程序是独立的有理数交叉核验，检查全部 728 个五顶点带标号连通简单图及 32 个带权例子，分别计算不含与含自环的版本。后者不能替代符号证明。
