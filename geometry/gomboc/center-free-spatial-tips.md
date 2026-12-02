# Ruling out a moving corner using nine fixed corners

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**For reference solids 313 and 317, moving corner 0 anywhere in its three-dimensional admissible region cannot produce a uniformly dense Gömböcedron, even after applying an arbitrary nonsingular affine map to the resulting solid.** In each example the other nine corner coordinates are fixed before the affine map. The upper and lower bounds on the minimum number of edges remain 278 and 17.

The moving corner lies on exactly three triangular faces. Deleting it leaves a triangular face on its nine-corner parent. The admissible positions form the intersection of the open half-space beyond this triangle and the open inner half-spaces of all other parent facets. The calculation below uses only fixed corner coordinates. An exact width test previously reduced the admissible equilibrium assignments to 13 for reference 313 and 11 for reference 317. An assignment specifies the candidate unstable corner, stable face and tree of uphill edges. [Complete moving-corner domains](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/single-corner-domains.md)

## Eliminating an unknown reference center

Let $p_i$ be the starting point of a prescribed arrow with displacement $d_i$. Allow any center $g$ and any symmetric positive definite metric $M$. Weak ascent requires $(p_i-g)^TMd_i\ge 0$. Writing $z=Mg$ makes this a linear constraint on $(M,z)$. For nonnegative weights $\lambda_i$ satisfying $\sum_i\lambda_i d_i=0$, set

$$T(\lambda)=\tfrac12\sum_i\lambda_i(p_i d_i^T+d_i p_i^T).$$

Then $\mathrm{tr}(MT(\lambda))\ge0$. An explicit nonzero negative semidefinite $T(\lambda)$ contradicts the positive definiteness of $M$ for **every** center. Conversely, if there is no such $T$, the weak system admits some $M,g$. Indeed the matrices $T(\lambda)$ form a polyhedral cone, closed as the linear image of a polyhedral cone. Strictly separate it from the compact convex set of negative semidefinite matrices of trace $-1$. On the first cone the separating functional has nonnegative values, and on every matrix $-vv^T$ for unit $v$ it has negative value. Its representing matrix $M$ is positive definite. Farkas' lemma supplies $z$ for this $M$, then $g=M^{-1}z$.

Two gains come from the arrows incident to the tip and the homogeneous centroid condition.

1. If fixed points $c,a$ are linked by two uphill arrows through the unknown corner $u$, their squared radii in metric $M$ satisfy $\|a-g\|^2-\|c-g\|^2\ge\|a-u\|^2+\|u-c\|^2\ge\frac12\|a-c\|^2$. With $d=a-c$ this adds the fixed constraint $(c+d/4-g)^TMd\ge0$.
2. Suppose replacing a retained child's parent by another fixed corner produces a spanning tree whose rooted shape is forbidden for a uniformly dense ten-corner solid with one unstable corner. That replacement cannot be weakly uphill at the true centroid. Reversing the sign yields a strictly positive constraint. If $T(\lambda)=0$ and at least one such constraint has positive weight, the sum of the weighted comparisons must be strictly positive and zero. This test uses the previously proved 673 forbidden shapes. [Rooted-tree proofs and the 46 other shapes](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-673-shadow-trees.zip)

## Exact counts

Across 12 nine-corner parents, the earlier width test left 476 assignments, involving 369 distinct rooted trees with fixed labels. The three cumulative tests gave the following results.

| Fixed-coordinate constraints | Assignments excluded | Verified positive metric for the relaxed constraints | Undecided |
|---|---:|---:|---:|
| Retained edges | 257 | 202 | 17 |
| Retained edges and two-step paths | 280 | 173 | 23 |
| Both and reverse comparisons from forbidden shapes | 430 | 29 | 17 |

The last round includes 409 exclusions with a nonzero semidefinite matrix and 21 with a zero matrix and a strictly signed term. It excludes all 24 remaining assignments on the two named parents. On reference 317 the tree with mask 104329, peak 0 and resting face 5 has a particularly small proof. Six positive integer weights cancel all three displacement coordinates and all six symmetric matrix coordinates, and four weights multiply strict rows. The feasible-metric column only verifies the stored weak constraints. The 46 remaining assignments need additional geometry to decide whether the full physical and centroid conditions can hold. Other realizations of layouts 313 and 317 may have different nine-corner parents.

Run `python -B -S check.py` after extracting the proof archive. The checker reconstructs the rooted constraints, tests the integer weights and all seven principal minors, and reproduces the 430 assignments in `excluded.json` as [reference, moving corner, tree mask, peak, resting face]. To authenticate the fixed coordinates, the allowed rooted shapes and the upstream width ledger against their source archives, run `python -B -S check.py --archives DIRECTORY` with the three linked ZIPs in that directory. The raw width ledger has SHA-256 `939d6b090724de5d35ccdc47b2dbdeb9b2962e85f9b85e493d20622c1c295cc7`. [Rational reference shapes](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-three-mass-tests-all-layouts.zip) · [Spatial width proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-single-corner-domains.zip) · [Retained-edge certificates and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-center-free-spatial-tips.zip)

Archive SHA-256 `ae50d4998a77c25e9b52ff51e3ea4bbd36dd46ab81c615da10730829c25cb7e4` (48,011 bytes).
