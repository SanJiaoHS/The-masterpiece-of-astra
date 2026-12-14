# Pivot Gray codes for rooted digraphs with one feedback vertex per non-root component

*Research note, 14 December 2026. AI-generated mathematical argument; not peer reviewed. [中文版](paper.zh-CN.md).*

## Abstract

Can all spanning out-arborescences at a fixed root be listed by changing just one parent at a time? We give a constructive affirmative answer when, in each strongly connected component left after removing the root, a single vertex meets every directed cycle. The components need not have a common feedback vertex. The key is an endpoint condition for Gray codes of accepting settings of acyclic switching networks. It allows us to join blocks without prescribing both endpoints of a recursive path. This is a **special case** of TCS-7488, not a solution for all digraphs.

## 1. The problem and the result

Let $G$ be a finite loopless digraph with a vertex $r$ from which every vertex is reachable. Opposite arcs are allowed. In a spanning out-arborescence rooted at $r$, each $v\ne r$ has exactly one incoming arc $p(v)\to v$, and $r$ has none. We represent it by reversed **parent pointers** $v\to p(v)$. A setting of all these pointers is valid exactly when every pointer chain reaches $r$, or equivalently, when the selected pointers have no directed cycle. Thus exchanging one arc between valid trees means changing exactly one pointer.

The general question appears as the [TCS500 index](https://vaclavrozhon.github.io/atlas/index.html) as [TCS-7488](https://prove2.me/theorems/c38c5823-4343-58bf-9da3-50a35ebb5c9f), and as Problem 2 in [Behrooznia and Mütze](https://doi.org/10.4230/LIPIcs.STACS.2025.16), following Knuth. The desired order is a Hamilton path in the graph of valid settings adjacent by single-coordinate changes. We allow a one-element path and do not demand that the last setting be adjacent to the first.

**Theorem 1.** Suppose every strongly connected component $C$ of $G-r$ has a vertex $x_C$ such that $G[C]-x_C$ is acyclic. Then the spanning out-arborescences rooted at $r$ admit a pivot Gray code.

The condition is automatic for a singleton component. The theorem allows arbitrarily many components and unbounded numbers of overlapping cycles within a component. For example, in **pointer orientation** take vertices $r,x,a_1,\ldots,a_m,b_1,\ldots,b_m$, and allow exactly

$$
x\to a_i,\qquad a_i\to b_j,\qquad b_j\to x,\qquad b_j\to r
\quad (1\le i,j\le m).
$$

All non-root vertices form one strongly connected component, and deleting $x$ breaks every cycle. The setting at $x$ and the $m$ settings at the $a_i$ determine which $b_j$ the chain from $x$ reaches. That vertex must choose $r$, and the other $b$-vertices are free, giving $m^{m+1}2^{m-1}$ trees. For $m\ge3$ the graph is neither a tournament nor symmetric, and its support contains $K_{3,3}$.

## 2. Two path constructions

**Free coordinate.** If a set of settings has a Gray path, adjoining a free coordinate with $d\ge1$ choices preserves this property: replace each setting by all $d$ versions, alternately in forward and reverse order. A desired value of the free coordinate at the last setting can be arranged by permuting labels. The same back-and-forth construction combines paths on independent sets of coordinates.

**Lemma 2 (enter anywhere, leave at one end).** Suppose the base settings have a Gray path $z_1,\ldots,z_n$, and a free coordinate has $d\ge2$ choices. Given any start $(z_i,A)$, there is a Gray path through the product ending at $(z_n,B)$ for *some* $B$.

**Proof.** Think of the $z_j$ as columns and the $d$ choices as lanes. First visit lane $A$ from column $i$ down to column 1. Next, in columns $1,\ldots,i$ in order, visit the $d-1$ other lanes of each column. Start the first such column in any other lane, and each subsequent one in the lane just used. Finally traverse all $d$ lanes in each column $i+1,\ldots,n$, again starting with the lane just used. Each column is a clique, so these orders exist; transitions between columns keep the lane unchanged. This covers every pair once, including when $n=1$ or $i=n$. $\square$

We do not claim that an arbitrary interior column can be prescribed as the final column. It will matter that the recursive path already has a suitable endpoint.

## 3. The switching lemma

An acyclic switching network has two sinks $+$ and $-$ and finitely many switches. At each switch one must select one of its nonempty list of labeled outgoing arcs. Parallel choices count separately. The full directed multigraph is acyclic. A **setting** includes the choices at *all* switches, even those not visited on the route of interest. A vertex **accepts** under a setting if following selected arcs from it reaches $+$. A vertex is **viable** if it has some directed path to $+$; in particular $+$ is viable and $-$ is not.

**Lemma 3.** For any viable vertices $s,t$, the settings under which $s$ accepts admit a Gray path with an endpoint under which $t$ also accepts.

**Proof.** Induct on the number of labeled arcs. We may reverse any path to put the promised endpoint last. If $s=+$, all settings are allowed. Fix choices along any accepting route from $t$, extend arbitrarily to a full setting, and end a product path there by relabeling the coordinates. This includes the no-switch case. If $t=s$, we may replace the auxiliary target by $+$, since the extra condition is automatic.

We use three reductions, each strictly decreasing the arc count.

1. **A switch with one choice.** Bypass it by redirecting every arc entering it to its unique successor, retaining distinct labels. Replace $s$ or $t$ by that successor if necessary. Restoring the fixed choice gives a bijection preserving acceptance and single-coordinate changes.
2. **Two parallel choices at a switch.** Merge them and use induction. In the resulting path, expand each setting using the merged choice into its two versions, in alternating orders along each maximal consecutive run of such settings. Within each run the boundary labels agree between successive pairs. Entry to and exit from a run change only the switch in question, because the merged choice appears or disappears there. The two versions have identical acceptance behavior. This lifts both the path and its endpoint condition.
3. **A first switch other than $s$.** Fix a topological order on switches, with arcs pointing forward, and let $u$ be first. If $u\ne s$, its choice is free for acceptance of $s$, as no arc enters $u$. Remove $u$. If $t=u$, prescribe a viable successor of $u$ as the new target; otherwise keep $t$. Apply induction and restore the free coordinate, choosing the indicated successor at the promised endpoint if $t=u$.

It remains to handle a network without repeated choices or one-choice switches, with $s$ first in topological order. List the **viable** successors of $s$ as $v_1,\ldots,v_k$ in topological order, putting $+$ last if present. Since $s$ is viable, $k\ge1$. Partition the desired settings by their choice $s\to v_i$. Block $i$ consists precisely of the settings on the network without $s$ in which $v_i$ accepts, with $s\to v_i$ restored. If $k=1$, apply induction to $v_1,t$ on that network; $t\ne s$ remains viable because $s$ had no incoming arc.

Assume $k\ge2$. Then $v_1$ is a switch with at least two choices.

* **First block.** In the network without $s$, apply induction with source $v_1$ and target $v_2$. Orient this path to end with $v_2$ accepting. If $t$ can reach $v_1$ (allowing a path of length zero), choose a route from $t$ to $v_1$. All switches strictly before $v_1$ on that route are free for acceptance of both $v_1$ and $v_2$. Independently permute their choice labels throughout this block so that the **initial** setting follows the route. This is a bijection of the block preserving adjacency and the exit condition. The initial setting now makes $t$ accept.
* **Later blocks.** On entry to block $i\ge2$, the last setting of block $i-1$ already makes $v_i$ accept. Change only $s$ to enter. Let the target $w$ for this block be $v_{i+1}$ if $i<k$. In the final block use $w=t$ if $t$ cannot reach $v_1$, and $w=+$ otherwise.

  Neither $v_i$ nor $w$ can reach $v_1$. In the network without $s$, remove $v_1$ and redirect any references to it to $-$, retaining all remaining choice labels. This changes neither the acceptance tests at $v_i,w$ nor their viability. Thus block $i$ is the product of the smaller network's $v_i$-accepting settings with the free choice at $v_1$. Induction gives a path of the smaller settings whose **last** setting makes $w$ accept. Lemma 2 lifts it from the exact entry setting, ending above that last setting. This gives the required exit for the next block or, when needed, for $t$.

The disjoint blocks exhaust the settings in which $s$ accepts. Consecutive blocks meet by one change at $s$. The auxiliary target accepts at the initial endpoint if it can reach $v_1$, and at the final endpoint otherwise. This proves the induction. $\square$

## 4. Proof of Theorem 1

Delete arcs entering $r$ and use the parent-pointer orientation. The strongly connected components off $r$ are the same vertex sets as in $G-r$, because reversing all arcs preserves strong connectivity. A selected directed cycle lies inside a single component. Hence the valid settings form a Cartesian product of local settings, one per component: a local setting chooses one pointer at each vertex of the component and contains no internal directed cycle. Distinct pointers leaving the component remain distinct choices.

Fix a component $C$ and the vertex $x=x_C$. Keep $x$ as a source switch. Redirect every pointer entering $x$ from within $C$ to the reject sink $-$; redirect every pointer leaving $C$ to the accept sink $+$. Keep all labels. The resulting network is acyclic: $x$ has no incoming pointers, and deleting it leaves an acyclic graph on switches. The source is viable because an original pointer path from $x$ to $r$ can be chosen simple, so it leaves $C$ before returning to $x$.

The chain from $x$ ends at $-$ precisely when it would close a cycle through $x$. Every internal cycle would contain $x$. Thus the required local settings are **exactly** the settings in which $x$ accepts. Lemma 3 with $s=x,t=+$ supplies a local Gray path. Combine these paths by the reflected product from Section 2. For $G$ consisting only of $r$, the empty setting alone is the desired list. Reversing the pointers yields the claimed out-arborescences. $\square$

## 5. Scope and references

The block proof relies on a topological order after splitting one vertex. If no such vertex exists in a component, the proof no longer supplies a free coordinate for later blocks. We do not claim a cyclic order, a constant-delay algorithm, or priority over all prior work. The argument is independent of the accompanying finite checks.

* N. Behrooznia and T. Mütze, [*Listing Spanning Trees of Outerplanar Graphs by Pivot-Exchanges*](https://doi.org/10.4230/LIPIcs.STACS.2025.16), STACS 2025, Problem 2.
* M. Bonamy, M. Hoffmann, C. Legrand-Duchesne and G. Rote, [*A Gray code for arborescences of tournaments*](https://arxiv.org/abs/2603.28614), 2026. See also their ladder construction (Lemma 3) and arc-duplication reductions.
* B. Liu and D. Wong, [*Generating pivot Gray codes for spanning arborescences of complete digraphs and split digraphs in constant amortized time*](https://arxiv.org/abs/2610.37783), 2026. They also cover symmetric proper interval digraphs rooted at the leftmost interval (Section 4). Their parent pointers point toward the root, as do ours before reversing back.
