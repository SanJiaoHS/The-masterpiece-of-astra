# Review scope: directional predictions at fixed even order

[English proof](supplement.en.md) · [中文证明](supplement.zh-CN.md) · [Finite checks](verify.py)

**Internal audit, 14 December 2026.** The supplement proves an upper bound, not a matching construction or an exact solution. The asymptotic parameter is $n$, with $s$ held fixed. The proof does not require the ten-vertex note or any unproved lemma from the cited preprints.

## Source comparison

* [UCSD problem statement](https://mathweb.ucsd.edu/~erdosproblems/erdos/newproblems/SparseInducedSubgraphs.html), [Bloom #614](https://www.erdosproblems.com/614) and [maintained table](https://github.com/teorth/erdosproblems#table). On the date above the community table listed #614 as open. The case in the supplement is $k=2s-2$ and the maximum concerns the complement. It is not a statement about all odd values of $k$.
* [Koch v4, Theorem 1, p. 1](https://zenodo.org/records/25134963/files/Subgraphs_Erdos_614_v4.pdf#page=1), PDF SHA-256 fc31fe3899a1cb12059cd34e8c1279fc72927338626c38d6866994581da843d0, gives $\binom{2s-1}2+(n/2)(2n)^{1/s}+O(n)$ for even order. Both the short-cycle cleaning idea and the predicted-edge argument for bounding regular multiplicity are indebted to §§2–2.1, including Lemmas 7–8. Formula (G) retains a smaller leading coefficient since $1+2^{-1/(2s-2)}<2$, but its error is not uniform as $s$ varies. The use of varying $s$ in Koch's theorem cannot be transferred to this supplement.
* [Shmalo, 10 December 2026](https://doi.org/10.5281/zenodo.25072443) gives a stronger estimate at $s=3$ and a limsup lower bound $1/2$ at $s=5$. See the [ten-vertex audit](https://github.com/SanJiaoHS/The-masterpiece-of-astra/blob/astra/erdos-614-sign-entropy/research/erdos-614-sign-entropy/REVIEW.md) for specific sources and the scope of the literature search. No priority claim is made.

## Boundary issues checked

1. Removing a maximal edge-disjoint packing of cycles of current length $r$ hits every such cycle. The temporary pruning inside $J$ does not remove the packed cycles as witnesses. Two packed cycles cannot share a third vertex: both shorter arcs for every pair of common vertices must have length $r/2$. Only one antipode is possible at a given vertex in a given even cycle.
2. The last-step argument uses only even $r\ge4$ at a restricted endpoint. The unique arc of length $r/2-1$ has at least one edge, so it identifies the relevant packed cycle. At $\ell=1$ the two disjoint cycles already have the required order $2r=2s$; the argument needs no internal connector vertex.
3. A shared internal vertex of two $s$-paths lies in a common prefix or suffix, since two distinct pieces on each side would require $2s\ge2(s+1)$. For $j\le s-2$ the chosen interior prediction has both adjoining edges present, even at equality $q_j=j-2$. At $j=s-1$, the alternate path's forced boundary edges alone need not determine its interior by girth. Instead, two **regular** alternatives of the same type would disagree on a shorter interval. This is what gives uniqueness.
4. When $s$ is even, a nonsimple window of even length $s-2$ can be a palindrome. Independent fair coins at nonsimple indices suffice: the flipped sign at the left endpoint has the same law as a fresh outward sign. No impossible deterministic antisymmetry on a palindrome is required. Conditional on the two endpoints and regularity of the middle path, the exterior signs are independent by the two-sided stationary Markov property.
5. The multiplicity lemma, probabilities and entropies all concern ordered endpoints. Conditioning on regularity is done before bounding entropy. Internal degree terms use $x\log x$ at zero by continuity. The comparison experiment uses uniform roots on all vertices with a shared fallback convention at isolates. Its two sign outputs have the same marginal and are independent, not necessarily fair.

## Optional finite consistency checks

Run `python3 verify.py` without optimization (standard library only). Observed output:

```text
s=3..64; cleaning cases: 1953
short differing intervals rejected: 11780
long differing intervals with forced LR: 124
s=3..10; exterior sign words: 699040
finite checks passed, not a proof for arbitrary graphs or orders
```

The script checks numerical inequalities for the family sizes and connector lengths, constructs every single-interval pair pattern in the indicated range, and checks direction constraints from the complementary cycle arc. It assumes the single-interval reduction proved in the text. It tests neither all finite graphs nor the general asymptotic statement.
