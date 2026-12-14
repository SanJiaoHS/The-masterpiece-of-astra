# Review notes: Erdős Problem 614, m = 10

**Status:** AI-generated research draft; internal audit, not external review or a formal verification. Dated 14 December 2026. No priority claim. The ordinary mathematical proof is in [English](paper.en.md) and [Chinese](paper.zh-CN.md). The calculator/checker is not needed by the proof.

## Problem and sources

* [Bloom #614](https://www.erdosproblems.com/614) (indexed statement), [UCSD's problem archive](https://mathweb.ucsd.edu/~erdosproblems/erdos/newproblems/SparseInducedSubgraphs.html) and [the formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/614.lean) agree on “every $k+2$ vertices” and “maximum degree at least $k$”. The [teorth problem table](https://github.com/teorth/erdosproblems#table) read for this review has row 614 marked open (README git blob 77bc57254aa07f345ac2a77856a0ed61cb23801a). The [aggregation page](https://aixiv.online/problems/erdos-614) flags a counterexample concerning an auxiliary join bound at $n=2k+1$, not a general formula for $f(n,k)$. A direct load of Bloom's page failed; the exact statement was cross-checked in the other sources.
* [Shmalo, 10 December 2026, archived preprint](https://doi.org/10.5281/zenodo.25072443): checked [source lines 118–145](https://github.com/yspennstate/erdos614/blob/a122a23fdf0e7046beb768b16292589263094e1e/erdos614.tex#L118-L145) and [539–542](https://github.com/yspennstate/erdos614/blob/a122a23fdf0e7046beb768b16292589263094e1e/erdos614.tex#L539-L542), git blob 077b42b3298f3590a9081f2ec51bae8f2c5a3f59. His $D_8$ is our $M_{10}$. His open question asks if $\limsup M_{10}(n)/n^{6/5}=1/2$. For a generalized hexagon of order $q$, set $N=1+q+\cdots+q^5$. The incidence graph has $2N$ vertices and $(q+1)N$ edges, giving normalized coefficient $2^{-6/5}$. Where a polarity exists, the graph on the $N$ points has degrees $q$ or $q+1$, giving $1/2$ along an infinite sequence, not a uniform lower bound of $1/2$. As Shmalo shows, an even cycle lifts to a closed nonbacktracking walk of its own length in the incidence graph, and an odd cycle to one of twice its length. Girth 12 of that incidence graph excludes even cycles through length 10 and odd cycles of length below 6 in the polarity graph. A supported ten-set would therefore have to be a ten-cycle or contain two cycles meeting in at most one vertex, or a theta. The first is excluded, two odd cycles need at least 13 vertices, and a theta contains an even cycle. This verifies the distinction between the two constructions.
* [Koch, version 4.0, 12 December 2026, PDF p. 1](https://zenodo.org/records/25134963/files/Subgraphs_Erdos_614_v4.pdf#page=1), [DOI](https://doi.org/10.5281/zenodo.25134963); PDF SHA-256: fc31fe3899a1cb12059cd34e8c1279fc72927338626c38d6866994581da843d0. Read Theorem 1 on the rendered page and checked §2.1, especially Lemma 8 (p. 5). For even $m$, $s=m/2$, its first displayed estimate is
  $$
  M_m(n)\le\binom{m-1}2+\frac n2(2n)^{1/s}+O(n).
  $$
  Thus $m=10$ gives $2^{1/5}/2$ as a valid comparison; the second, odd-order formula does not apply. Predicting an adjacent edge and reducing regular paths to multiplicity two are already present there. Our argument uses the signs of the predictions and a conditional entropy comparison to improve the factor. Koch's odd-order result already covers $m=9$ sharply in the leading term. That is why an independent $m=9$ derivation is not a claimed advance here.
* Searches for the problem number, both preprints, and decagon Turán bounds, plus [OpenAI's overview](https://github.com/openai/math/blob/main/overview.tex) and [history](https://github.com/openai/math/blob/main/history.md), did not yield a comparison sharper for this case. This was a scoped search, not exhaustive. [Conlon, Mulrenin and Pohoata, Theorem 1.3](https://arxiv.org/pdf/2603.24515) illustrates why removing an arbitrary positive proportion of edges to eliminate eight-cycles in a ten-cycle-free host cannot be assumed. The note makes no such assumption.

## Proof checks

1. The complement translation is exact: within $m=k+2$ vertices, maximum degree below $k$ is equivalent to complementary minimum degree at least two. A supported set stays supported when extra edges are present. The three cleanups together remove at most $(9+57+5)n$ edges. The four-cycle proof counts cycles of the original packing through the endpoints even if their other vertices lie outside the high-minimum-degree subgraph.
2. For a shared interior vertex of two paths, the prefix/suffix alternatives are forced by total length $10<2\cdot6$. After removing common pieces, the differing interval has length three or four. In the length-four case the common predictions determine the two boundary vertices of the alternative, and the remaining bridge has length two. Its uniqueness uses no four-cycle, not a regularity assumption on an unknown supergraph.
3. Stationary **simple** random walk, not nonbacktracking walk, is essential for the two fresh exterior signs. Nonregular paths are excluded by conditioning, not by assuming a global bound on multiplicity. Local degree averaging after conditioning uses $a_v=d_v\Pr(A\mid X_i=v)$; the sum runs over all $n$ vertices, including zeros, so no minimum degree is required.
4. There are eight transitions from the window starting at $-3$ to that starting at $5$. Only the first exterior window is reversed. The event of **equal outward** signs therefore requires at least one failure to alternate. The stationarity identity $\Pr(LR)=\Pr(RL)$ requires only equality of the one-time marginals, not independence.
5. Under the reference law, independent uniform roots with the same outgoing sign experiment give equality probability at least $1/2$. Isolation is harmless: set any fixed sign law there and give the same extension to the conditional kernel. Relative entropy after a common conditional experiment equals the original relative entropy. The factor $p$ in both entropy inequalities cancels in the $r$ terms, and (2) yields a degree loss bounded by a constant. No conjectural input or numerical approximation is required.

## Reproducible finite check

Run `python3 verify.py` from this directory using Python 3.9+ without optimization. The script uses no packages outside the standard library. It enumerates the local path unions up to first-appearance relabelling, not all graphs. The first path is fixed. Any second path pattern violating girth or containing a ten-cycle is discarded. For each remaining pattern the auditor enumerates all available completion constraints and all allowed signs. Only a simultaneously regular pair can occur in a regular triple, so the third-path step extends only such pairs. The script also checks the coefficient by exact rational arithmetic and the eight-transition implication on all binary words of length nine.

```text
0.56950115 < leading coefficient < 0.56950116 < 2^(1/5)/2
all 512 nine-sign words: parity check passed
pair_graph_admissible: 5
pair_patterns: 208
pair_regular_possible: 2
triple_extensions_after_pair_filter: 3918
triple_graph_admissible_after_pair_filter: 14
triple_regular_possible: 0
finite local audit passed; see the paper for the asymptotic proof
```

These counts are not a finite determination of $M_{10}$, a proof for arbitrary $n$, or a validation of the external preprints. In particular, “graph-admissible” in the script means only girth at least six and no ten-cycle, which are exactly the post-cleaning hypotheses.
