# Every homogeneous pyramid with at most nine base corners has at least two unstable corners

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 2026. Computational preprint. External mathematical review is pending.

A subsequent proof covers all ten-sided bases and establishes a lower bound of eleven base sides. [Ten-sided pyramid theorem](pyramids-through-ten-sides.md)

Consider the convex hull of any convex polygon with three through nine true corners and any point outside its plane. Give the resulting pyramid uniform volume density. **It can balance unstably at two or more distinct corners about its own center of mass.** The proof works for an apex at any height and lateral displacement, allows other degenerate equilibria, and places no condition on the number of stable resting faces.

Consequently, a pyramid with one strictly unstable corner would need a base of at least ten sides and at least twenty edges. Published homogeneous lattice examples with one unstable equilibrium have a seventeen-sided base; the exact minimum remains undecided by this proof. [*Homogeneous, Monostatic Lattice Polyhedra, or the Magic Pyramid with 17 Sides*](https://real.mtak.hu/229740/)

## What the checker exhausts

Place the origin at the volume centroid. A strictly unstable vertex $x_i$ uniquely maximizes the functional $x\mapsto x_i\cdot x$. If it fails to do so, an incident edge to a vertex $x_j$ satisfies $x_i\cdot(x_j-x_i)\ge0$, since the incident directions generate the tangent cone. With distinct vertices this implies $|x_j|>|x_i|$. If the pyramid had only one strictly unstable corner, choose one such edge from each of the others. The arrows form a spanning tree directed to that corner. A farthest vertex is always strictly unstable. [Bozóki, Domokos, Papp and Regős on the vertex-shadow method](https://arxiv.org/abs/2401.17906)

A nonagonal pyramid has nine rim vertices, one apex, nine rim edges and nine spokes. The verifier directly generates every nine-edge spanning tree of this graph, tries each root, and groups physically equivalent labels under the nine cyclic rotations and nine reversals. It uses the embedded exact exclusion of 673 of the 719 abstract ten-vertex rooted tree shapes. A further scalar test uses angular depth bounds and tetrahedra coned from the root. The remaining assignments are checked against the actual pyramid, with its true facet and volume-centroid equations.

| Stage | Count |
|---|---:|
| Spanning trees of the nine-sided pyramid | 5,776 |
| Choices including the unstable vertex | 57,760 |
| Excluded by the rooted tree shape | 53,098 |
| Excluded by the scalar root-depth test | 324 |
| Remaining physical assignments | 4,338 |
| Distinct assignments after relabeling the base | 241 |
| Additional integer positive-definiteness checks | 8,519 |

For each remaining system, form the Gram matrix $G_{ij}=x_i\cdot x_j$ and its products with normalized tetrahedral volumes. The facets can be triangulated and coned from any selected vertex. Their volumes sum to that of the pyramid, and the volume-weighted sums of the four vector positions in the tetrahedra vanish. Five-point signed affine determinant identities relate overlapping choices of tetrahedra. The weak shadow inequalities apply to each nonnegative volume multiple of $G$. The exact checker reconstructs 9 single-fan, 203 multiple-fan, and 29 full multiple-fan certificates. The largest residual allowance is $8{,}013{,}118/10^{10}$, strictly less than the normalized contradiction of one. [Projected example explaining the moment construction](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/upright-pyramid-nine-sides.md)

## Extending the proof to fewer base corners

Repeat one base corner next to itself in cyclic order until there are nine base labels. Assign every copy its original three-dimensional vector. For each insertion, write $A,A',B$ for the consecutive corners, with $A'=A$. If the old edge $AB$ belonged to the directed spanning tree, replace it with the directed two-edge path through $A'$ in the same orientation. Otherwise make $A'$ a child of $A$. This gives a tree on the enlarged wheel. Every new comparison is either an original weak shadow or an equality of identical vectors. The root's norm is still positive, all norms are at most the root norm, and every ancestry angle bound holds. The checker also verifies all 29,828 one-step padding operations on rooted wheels with three through eight rim vertices.

The algebra for the embedded 673-shape prerequisite extends to these repeated labels. Its first 588 exclusions use the weak Gram inequalities and a centroid fan from the root, with three other labels in each positive-volume tetrahedron. The remaining 85 add weighted centroid rows from selected vertices and exact implications from previously excluded rooted trees. For any requested copy of a geometric vertex $h$, cone from that physical vertex, assign it this copy's label, and assign each other geometric vertex one representative. Unused copies receive zero weights. All coned row weights are in $[0,1]$, sum to three, and their weighted sum of vectors is $-x_h$. The same Gram matrix satisfies all such rows. Each alternative-parent test explicitly produces a tree before applying an earlier shape exclusion, so equality on a copied edge introduces no exception. None of these three arguments requires a strict increase between duplicate labels.

For the physical wheel equations, a weakly convex rim with repeated positions is the limit of genuine strictly convex nonagons formed by splitting each repeated corner into a short convex arc. The apex can be fixed. The limiting pyramid has positive volume. Every fan identity, weak supporting-face sign and five-point circuit identity therefore passes to the limit. The shadow inequalities are used on the limiting vectors themselves. This justifies using the exact wheel certificates with repetitions regardless of any genericity in other equilibria.

The proof of the combinatorial enumeration, relative volumes and integer contradictions is reproducible with standard Python. Extract the archive and run `python -B -S e17dual_wheel_check.py` with assertions enabled. The archive contains 12,204,604 bytes and has SHA-256 `912b89d0028d9b71a71c4bb9b2ea065e6554246aea1f95f26230efe2496c20f0`. [Full proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/pyramids-through-nine-sides.zip)
