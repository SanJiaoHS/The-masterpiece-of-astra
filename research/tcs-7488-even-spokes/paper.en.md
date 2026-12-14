# Pivot Gray codes for cones with even bidirected spokes

*Research note, 14 December 2026. AI-generated mathematical argument; not peer reviewed. [中文版](paper.zh-CN.md).*

## Abstract

Start with an arbitrary finite digraph, add a root, and join the root to every original vertex by a private bidirected path of positive even length. We construct a Gray code for the spanning out-arborescences rooted at the new vertex: successive trees differ only in the parent of one vertex. The core may have arbitrarily complicated directed cycles. A dormant spoke provides a path of cut positions. Its even order lets the enumeration enter a recursive block at an arbitrary column and leave above a prescribed endpoint. This is a special case of TCS-7488, not a proof for arbitrary rooted digraphs.

## 1. The class

Take a finite loopless directed **core** $H$ and a new root $r$. For each core vertex $v$, join $r$ and $v$ by at least one path of positive even length, replacing each of its edges by a pair of opposite arcs. All these **spokes** have new, pairwise disjoint interiors with no other incident arcs. Further spokes of any positive length, including direct edges, are allowed. Keep all original core arcs. We may omit arcs entering $r$ because they never appear in an out-arborescence rooted there.

**Theorem 1.** The spanning out-arborescences rooted at $r$ in every graph just described have a pivot Gray code.

Here an out-arborescence is a directed spanning tree oriented away from $r$. For the proof we reverse arcs and use **parent pointers**: each non-root vertex selects exactly one pointer, and following pointers must always reach $r$. Replacing one pointer is precisely an exchange of one tree arc for another. A Gray code is a listing without repetitions in which every two consecutive settings differ by such an exchange. It need not be cyclic.

**Corollary.** For an arbitrary undirected core, add an apex and subdivide every new apex edge into a path of positive even length. The resulting undirected graph has a pivot Gray code for its spanning trees, with the two exchanged edges at each step sharing an endpoint.

Indeed, replace all undirected edges by opposite arc pairs. Every undirected spanning tree has exactly one orientation away from the apex. Apply Theorem 1 and forget the directions. This operation is bijective on the trees, and the exchanged edges share the vertex whose parent changes.

For example, the core can be a bidirected complete graph on $n$ vertices. Deleting the root still leaves a strongly connected component containing $\lfloor n/2\rfloor$ vertex-disjoint directed 2-cycles. Thus the theorem does not require a bounded feedback vertex set. It does require special structure at the root.

## 2. Cut positions and a rectangular path

Write a spoke in pointer orientation as $v=y_0,y_1,\ldots,y_L=r$. Each internal vertex points one step left or right. A right pointer immediately followed by a left pointer creates a 2-cycle. In the absence of such a pair, some $k$ initial internal vertices point left and the remaining ones point right, where $0\le k<L$.

If $v$ enters this spoke, then $k=0$ is forced. Otherwise all $L$ positions are possible, and increasing or decreasing $k$ by one changes a single pointer. No other vertex can enter the interior. Therefore an unused spoke introduces a path of $L$ possible settings, whereas a used spoke contributes the single position 0. All remaining cycle tests concern only the core choices.

**Lemma 2 (even rectangle).** Given a path of $n\ge1$ base settings and an additional path of $m$ positions, $m\ge2$ even, their Cartesian product has a Hamilton path starting above any prescribed column $i$ at either boundary position and ending above column $n$ at some boundary position.

**Proof.** Number the $m$ positions as rows, starting from the prescribed boundary. In the first row go from column $i$ down to 1. In the next row go from 1 back to $i$, and alternate until all $m$ rows of the first $i$ columns are exhausted. Evenness leaves us at column $i$ on the opposite boundary. For each column $i+1$ through $n$, enter it at the current boundary and traverse the full column to the other boundary. This covers every pair exactly once, including when $i=1$ or $i=n$. $\square$

We also use the reflected product of two paths: over consecutive vertices of the first path, traverse the second path alternately forwards and backwards. This gives a path on the product, and reversing either input permits prescribing which of its two endpoints appears at the final pair. Iterating gives the same freedom for finitely many factors.

## 3. A two-terminal lemma

It is helpful to state the induction for a slightly more general system. There are finitely many core vertices and two terminals $+$ and $-$. At each vertex $v$, choose one labeled option pointing to another core vertex or to a terminal. Distinct options may have the same destination. Every option $e$ has an integer length $d_e\ge1$ and its own position $k_e$ from 0 to $d_e-1$. For a chosen option $k_e=0$ is compulsory; the unused positions are independent. At each core vertex there is a **designated** option pointing to $+$ with even length.

A state is valid if the chosen core pointers have no cycle. A core vertex **accepts** if its route ends at $+$. The terminal $+$ itself accepts. A move either changes a single chosen option, keeping all positions fixed, or changes one unused position by one unit, keeping all other data fixed. In the spoke application, the core arcs are options of length 1, the spokes are options to $+$ of their respective lengths, and there is initially no option to $-$.

**Lemma 3.** Fix a target $t$ that is a core vertex or $+$. Each of the following sets has a Gray path with at least one endpoint at which $t$ accepts:

1. all valid states;
2. all valid states in which a specified core vertex $s$ accepts.

The target never denotes an internal spoke vertex. Only the endpoint condition is imposed on $t$.

**Proof.** Prove both statements together by induction on the number of core vertices. With none, there is one empty state and only the first assertion applies. In case 2, if $t=s$ we can replace $t$ by $+$. In case 1, choose $s=t$ if $t$ is a core vertex; otherwise choose any core vertex $s$.

Remove $s$ and its outgoing options to form a smaller system. Redirect all options formerly pointing to $s$ to $-$. In case 1 only, also redirect all options that **originally** pointed to $-$ to $+$. These are simultaneous operations: options formerly pointing to $s$ still point to $-$. Preserve all surviving labels, lengths and designated options. Thus the smaller system has the same hypotheses.

For an option $e$ at $s$, let $a(e)$ be its original destination, except that an original terminal $-$ is read as $+$ in case 1. In case 2 discard options at $s$ pointing directly to $-$. Partition the desired states into blocks according to the option at $s$, starting with the designated option $e_0$; the rest may be in any order.

A block for $e$ has the following exact description:

* On the smaller system take all valid states if $a(e)=+$, or those in which $a(e)$ accepts if $a(e)$ is a core vertex.
* Set $k_e=0$. The positions of every other option at $s$ are free.

To see this, a cycle through $s$ would arise precisely if the route from $a(e)$ returned to $s$. This is what the new reject terminal records. In case 2 the route must also avoid the original reject terminal, whereas in case 1 reaching either original terminal was legal. Cycles avoiding $s$ are excluded by validity of the smaller state. In particular, every listed block is nonempty, since each remaining vertex can choose its designated option.

**First block.** Here $a(e_0)=+$, so the smaller states are unrestricted. If a next block exists, apply the inductive hypothesis there with target the destination of that next option, as interpreted above. Orient the resulting path to end with that destination accepting. Take its reflected product with the free positions, arranging that the next option's position is 0 at the end. If this is the only block, use target $t$ in case 2 and $+$ in case 1. In case 1 the original target is already satisfied at the initial endpoint: it is either $+$ or the vertex $s$ taking its designated route to the original $+$. This last observation is essential because the smaller case-1 system no longer distinguishes the two original terminals.

**Later blocks.** The preceding endpoint has the new destination accepting and the new option's position 0. Change only the chosen option at $s$ to enter this block. The position of $e_0$ is now a free coordinate of even size. It is at a boundary, initially 0.

On the smaller states of this block, invoke whichever inductive assertion its description calls for. If a subsequent block exists, require its destination to accept at the final endpoint. Otherwise require $t$ in case 2 and $+$ in case 1. In case 2, $t$ is either $+$ or a surviving core vertex, and acceptance in the smaller system suffices for acceptance after restoring $s$. Combine this smaller path with the remaining free positions at $s$, **except** the position of $e_0$, by a reflected product. Make the next option's position 0 at the endpoint whenever there is a next option.

This provides a base path with the required last column. The inherited state projects to some column of this path. Apply Lemma 2 with $m=d_{e_0}$, starting at that column and the inherited boundary position. The lifted path ends above the required last column, again at a boundary of the designated position. Thus we can continue without fixing which boundary we obtain.

Each block is traversed exactly once and the connecting moves change only the choice at $s$. Case 1 has its target at the initial endpoint, case 2 at the final endpoint. This proves both assertions. $\square$

## 4. Conclusion and limits

Apply Lemma 3, case 1, with $t=+$, using the cut representation of Section 2. The representation is bijective: each position fixes all pointers internal to its spoke, and valid core choices ensure that even the unused portions leading back to a core vertex eventually reach $r$. Every move of the lemma changes just one actual parent pointer. This proves Theorem 1. $\square$

The even length is used in Lemma 2. We do not infer that odd spokes preclude a Gray code. Nor does a code after adding spokes imply a code for the original core. We make no claim of a cyclic listing, a constant-delay implementation or historical priority.

The unrestricted question is [TCS-7488](https://prove2.me/theorems/c38c5823-4343-58bf-9da3-50a35ebb5c9f) in the [TCS500 index](https://vaclavrozhon.github.io/atlas/index.html), following Knuth. Relevant sources:

* N. Behrooznia and T. Mütze, [*Listing Spanning Trees of Outerplanar Graphs by Pivot-Exchanges*](https://doi.org/10.4230/LIPIcs.STACS.2025.16), STACS 2025, Problems 1 and 2.
* M. Bonamy, M. Hoffmann, C. Legrand-Duchesne and G. Rote, [*A Gray code for arborescences of tournaments*](https://arxiv.org/abs/2603.28614), 2026. Their Lemma 3 concerns two-row ladders. Subdividing just one directed arc, as in their Observation 8, is different from our bidirected spokes: an unused spoke has several cut positions.
* B. Liu and D. Wong, [*Generating pivot Gray codes for spanning arborescences of complete digraphs and split digraphs in constant amortized time*](https://arxiv.org/abs/2610.37783), 2026. Section 4 also treats symmetric proper interval digraphs rooted at the leftmost interval.
