# One geometry proof excludes seventeen marked cases across nine layouts

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**The same 49 integer matrices rule out seventeen choices of a rooted corner tree in nine different seventeen-edge layouts.** Each choice specifies which genuine edges point uphill toward a proposed unstable corner. The contradiction applies to every convex realization of those face connections with uniform volume density. Other choices of edges or root within each layout require their own proofs. [Exact matrices](nine-layout-certificate/certificate.json) · [The seventeen mappings](nine-layout-certificate/placements.json)

The nine layouts each have two triangles and seven quadrilaterals. Drawing one diagonal in each quadrilateral produces sixteen triangles without adding a corner. For the seventeen cases below, the seven diagonals can be chosen so the resulting triangular patterns match, including the selected nine tree edges and the root. The new diagonals may lie flat. They carry no required uphill comparisons.

| Layout | Rooted tree choices excluded by this certificate |
|---:|---:|
| 406 | 1 |
| 522 | 4 |
| 530 | 4 |
| 557 | 1 |
| 565 | 1 |
| 592 | 2 |
| 622 | 1 |
| 623 | 1 |
| 626 | 2 |

### The geometric contradiction

Take the uniform volume centroid as the origin. Write $x_i$ for corner $i$. A selected step from $i$ to its parent $j$ requires $x_i\cdot x_j\ge |x_i|^2$. The root has the greatest radius, which we normalize to one. The Gram matrix $G$ contains the scalar products $x_i\cdot x_j$.

There is an angular bound for each pair of corners at tree distance $d$ with common ancestor $w$. Their scalar product is at least $-\cos^{d+1}(\pi/(d+1))|x_w|^2$. Along the two paths from $w$, each child's radius is at most the parent's radius multiplied by the cosine of their angular separation. When the final scalar product is negative, append the supplement of the angle between the two endpoints. The $d+1$ angles sum to at least $\pi$ by the spherical triangle inequality. The product bound follows from concavity of $\log\cos$ on $[0,\pi/2)$. The checker verifies rational upper bounds for the cosine powers.

The certificate uses several partitions of the solid into tetrahedra with a common apex. For each distinct tetrahedron $T$, let $v_T$ be its volume divided by the volume of the solid. The 49 unknown matrix blocks are one copy of $G$ and 48 matrices $v_TG$. The certificate supplies a positive definite integer multiplier matrix for each block. In each partition the weights sum to one. The centroid of each tetrahedron is the mean of its four corners, so the weighted tetrahedron centroids sum to zero. An oriented triangle on a supporting face fixes the weak sign of every tetrahedron formed from it and another corner. The same inequalities hold when a tetrahedron has zero volume. The alternating determinants of five lifted points $(1,x_i)$ give further exact linear relations between these volume-weighted scalar products.

The integer multipliers combine those relations, the tree inequalities and the 49 positive definite matrices. If the marked tree were realizable, the result would bound the normalized squared root radius by $6{,}540{,}773/10^{10}$, strictly below one. The checker uses fraction-free integer elimination to verify the matrices. It also checks that every original boundary polygon is tiled exactly once, that the tiles have a consistent orientation, and that the original root and tree edges carry to precisely the same root and tree on the common triangulation.

The atlas labels follow Brinkmann and McKay's *plantri* enumeration. The checker regenerates the 633 ten-corner types through planar duality. Extract the archive and run `python -B -S check_nine_layout_certificate.py`. The seventeen individual rooted trees are also listed as explicit edge pairs in `placements.json`. [Standalone proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/nine-layout-shared-tree-certificate.zip) · [Whole-layout exclusion census](small-face-seventeen.md)
