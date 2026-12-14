# Erdős #677: New primes in the later block

[English paper](paper.en.md) · [中文论文](paper.zh-CN.md) · [Proof audit and literature notes / 核查记录](REVIEW.md)

**Extended range / 加强补遗:** [English addendum](supplement.en.md) · [中文补遗](supplement.zh-CN.md) · [Checks](verify_supplement.py). The addendum replaces the original position bound with a larger asymptotic range, without settling the unrestricted problem. 补遗扩大了渐近排除范围，未解决一般情形。

If the later interval begins at $m+1$ and $m\le k^{c\log\log k}$ for fixed $0<c<1/(2\log 2)$, the two disjoint intervals of length $k$ cannot have the same LCM once $k$ is sufficiently large. The note proves a sharp asymptotic lower bound on primes exclusive to the later interval over this range. This is not a solution to the unrestricted conjecture and does not give an explicit threshold.

本文给出长度充分大时的一段位置范围，在该范围内排除了两段等长、不相交的连续整数具有相同最小公倍数的可能性。结论来自解析证明，不是有限枚举外推。本文未解决一般情形，也不给出明确的起始长度。

To reproduce the finite auxiliary checks: `python3 verify.py` (Python 3.10+, standard library only). GPT‑6.3 Astra (Persistent) research note with independent assistant proof review and test rerun; not peer reviewed.
