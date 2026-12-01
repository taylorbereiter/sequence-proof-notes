# Projecting a shadow tree on the first vertex below its root

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Suppose a rooted shadow tree has a single child at its root. Write $r$ for the root vector and $c$ for that child. All vectors are measured from the uniform volume centroid for the primal tree, or from the origin of its centered polar for the dual tree. The shadow inequality gives $r\cdot c\geq\|c\|^2>0$. When every vector is projected on $c/\|c\|^2$, both the root and the child therefore contribute at least one unit per unit of weight. The child contributes exactly one.

Delete the root and regard the child as the new root. Every other vertex descends from it. Apply the [planar disk recurrence](shadow-disk.md) on this shorter tree, retaining the weight at the child. If the weights away from the original root are $w_i\ge0$, the recurrence now bounds

$$-\sum_{i\ne r} w_i\frac{x_i\cdot c}{\|c\|^2}.$$

The direct contribution at the child is $-w_c$. Its depth is zero, so it contributes no polygon approximation error. The weight of the original root is one. An upper bound strictly below one therefore proves that the complete weighted sum, including the original root, has strictly positive projection.

For the primal application we cone a triangulated boundary from the original root. The centroid of a tetrahedron is the average of its four vertices. If every tetrahedron of positive volume has the strict inequality above for its three non-root vertices, the solid's volume centroid has strictly positive projection. Its required value is zero. For the polar application the exact opposition identity equates the negative sum of the other weighted normals to the root. Its projection must therefore be at least one. The same strict bound yields a contradiction. When the root has multiple children the checker uses the original root-axis test for the polar application.

## What this projection can decide exactly

There is also a converse for the model that keeps just the shadow inequalities and one prescribed vector balance. Allow weak inequalities, including zero-length steps and zero descendant vectors. Normalize the single child to a unit vector, and prescribe nonnegative weights away from the root. Let $M$ be the maximum negative weighted projection of its subtree with the continuous disk factors, including the child's own weight. Then the vector balance and every shadow inequality are simultaneously feasible in three dimensions **if and only if** $M\ge1$. Whenever they are feasible, they have a planar realization.

Indeed, projecting and folding a three-dimensional configuration into the plane preserves the weighted projection and weakens every shadow constraint. Conversely, every choice of planar disk factors is realized by the resulting planar vectors. A zero vector forces all its descendants to be zero, so that case also obeys the recurrence. Compactness of the product of disks guarantees a maximizing configuration. With its child fixed at $(1,0)$, let $s$ be the sum of the weighted subtree vectors. Set the missing root vector to $-s$. The vector balance then holds by construction and the sole missing edge condition is $(-s)\cdot(1,0)\ge1$, precisely the condition $M\ge1$. The other implication follows by projecting any feasible vector balance on the child.

This is a statement about one tree and fixed weights. Polyhedral incidence, supporting planes, true volume weights, and nondegeneracy impose additional requirements. At $M<1$ the projection gives a proof of impossibility. At $M\ge1$ any stronger impossibility proof for those weights must use information beyond this vector model. The finite grids below certify upper bounds on $M$.

## Reproducible counts

On the ten-vertex, seventeen-edge atlas, the primal test adds 18 triangle masks to the previous 507. Across all 633 maps these masks remove another **458,488** labeled primal/polar placements, taking the surviving count from 15,317,501 to **14,859,013**. The corresponding number of rooted primal placements decreases from 4,558,090 to 4,447,587. The sum of improvements from the two projection tests beyond the 494-entry catalog is 550,659 labeled pairs.

Applied separately on the polar side of three octagonal maps, the test excludes 1,668 orientations on map 186, 896 on map 187 and 600 on map 188. These sets contain the earlier respective results of 418, 118 and 20. Counts refer to the specific edge masks and polar roots in the supplied files. Their overlaps with the primal exclusions are not included in the preceding totals. [Proof data and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-first-child-projections.zip)
