# The 17-edge layout 428 cannot realize a Gömböcedron

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

The 58 candidate assignments remaining on layout 428 all fail, for every convex realization of the layout with uniform density. This layout has two pentagons, three quadrilaterals and four triangles. It has one five-edge corner, two four-edge corners and seven trivalent corners. One more assignment fails on layout 217, with edge mask 27500, unstable corner 4 and resting face 7. The 59 new exclusions leave 74,178 assignments on 514 layouts when intersected with the 74,237-assignment starting archive. The unrestricted minimum remains between 17 and 278 edges. [Starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-wall-strip-face-path-joint-census.zip)

## How the proof uses the true faces

Write $q_h$ for the normal of face $h$ scaled so its supporting inequality is $q_h\cdot x\le1$ about the volume centroid. Write $b_i$ for the volume fraction of the pyramid from the centroid to face $i$. Standing on the true resting face $s$, let $G_{hi}=q_h\cdot q_i$. The overhead-area theorem gives

$$\sum_i b_i\max(0,-G_{si})\ \ge\ \alpha_s G_{ss}.$$

The numerator and denominator scale in the same way if every $q_h$ is scaled by a common positive factor. The constants are $87/500$ on the seven-step resting-face branch and $181/1000$ on the six-step branches. Four polar tree shapes remain. Earlier proofs restrict the faces with $G_{si}<0$ to ten possible sets over those four shapes. A prescribed assignment may still have several choices. [Overhead-area theorem and allowed signs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-overhead-facets.zip)

A single inequality covers all possible signs on a given tree. Use $-G_{si}$ where the face must point upward and zero where it must point downward. On any undetermined face let $c$ be the rational ancestor coefficient at its depth, so $-cG_{ss}\le G_{si}\le G_{ss}$. The secant line over this interval bounds the positive part from above,

$$\max(0,-G_{si})\ \le\ \frac{c}{1+c}(G_{ss}-G_{si}).$$

Consequently the sum using those upper bounds must still reach the required area threshold. Every origin tetrahedron in the triangulation of face $i$ contributes its own positive volume fraction times its Gram matrix. These fractions sum to the genuine $b_i$. We also impose all the forced wall signs on the common Gram matrix and on its copies weighted by nonnegative masses.

Finally, let $c_i$ be the area centroid of face $i$, and $W_{hi}=3b_i(1-q_h\cdot c_i)$. If $i$ is a triangle sharing an edge with $h$, two of its three vertex slacks are zero. Every slack lies in $[0,4]$ by centered asymmetry. This gives $W_{hi}\le4b_i$. If the triangle has just one vertex in $h$, the same calculation gives $W_{hi}\le8b_i$. For any polygon sharing an edge with $h$, its planar centroid is at most two thirds of its width from that edge, again giving $W_{hi}\le8b_i$. These inequalities use the actual common vertices and the true triangular decomposition of each face.

The remaining equations identify the supporting planes of every corner and encode the mass and zero first moment of both the origin tetrahedra and the tetrahedra formed from the unstable corner. The same matrix represents the actual metric for corners and wall normals. For 428 the solver checked one choice of wall and corner tree at a time with all the allowed sign sets. A control computation also proved the first assignment using the earlier equations alone. The archive establishes all the stated exclusions. It does not assign the gain on each individual case to a particular new inequality. [Physical mass and Gram equations](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)

After extraction, run <code>python -B -S replay.py</code>. The verifier checks every mark against the frozen original ledger, every actual vertex incidence and every required positive definite matrix by two integer elimination orders. To authenticate the underlying files against their three upstream sources, add <code>--archives DIRECTORY</code>. The file <code>excluded.json.gz</code> stores the exact excluded stable-face masks by layout, tree and unstable corner.

[Download the proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-overhead-native-428.zip)

The updated census contains 52,587 rooted physical trees, 34 physical tree shapes, four polar shapes and 110 pairings. Run **python -B -S recount.py PATH_TO_ARCHIVES** to trace the 59 removals to their source records and rebuild the complete list. [Remaining assignments and exact recount](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-upright-joint-census.zip)
