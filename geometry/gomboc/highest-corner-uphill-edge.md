# An uphill tree edge from the highest corner cannot lead onto the stable base

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint. External mathematical review is pending.

Stand a hypothetical uniformly filled, 17-edge Gömböcedron on its stable face. Consider the family whose wall tree has parents \((0,1,2,3,4,5,4,0)\) for labels 1 through 8. Its deepest wall is wall 6. **The unique unstable corner lies strictly below the top. At every highest corner, the next corner on the complementary uphill tree toward the unstable corner must also lie off the stable base.** Uphill here means increasing squared distance from the center of mass. The physical path can descend in ordinary vertical height.

Starting with the earlier classification of 70,543 assignments on 514 layouts, this theorem excludes all 860 assignments for which every possible highest corner would send its first tree edge directly to the stable face. The exclusions occur on 288 layouts. Applied by itself the theorem leaves 69,683 assignments on the same 514 layouts. It makes no assumption on edge lengths or face angles of the unknown uniform solid.

## The two corners in one Euclidean metric

Take the uniform volume centroid as origin and write the walls as \(q_i\cdot x\le1\). Normalize so \(|q_0|=1\), making the distance from the origin to the stable base one. Let \(A=-\min(q_0\cdot x)\). The face-tree result gives \(A>14/5\), and two of its seven remaining polar contact triangles give \(A>57/20\). In every case \(A\le3\).

Suppose \(v\) is a highest corner and its uphill parent \(p\) lies on the stable base. Write \(v=(u,-A)\) and \(p=(w,1)\), with the last coordinate measured along \(q_0\). The physical ascent inequality is \(v\cdot(p-v)\ge0\), hence

$$u\cdot w\ge |u|^2+A(A+1).$$

Since the right side is positive, \(u\ne0\). Cauchy–Schwarz and the arithmetic–geometric mean inequality give \(|w|\ge |u|+A(A+1)/|u|\ge2\sqrt{A(A+1)}\). In particular \(|p|\ge2A+1\). This bound uses one physical edge and the actual center of mass.

The preceding highest-corner certificates track \(q_0,\ldots,q_8\) and \(t=2v/41\). Add \(z=2p/41\). All eleven vectors have norm at most one by the certified radius bound for 17-edge candidates. The common Gram matrix now satisfies \(t\cdot z\ge |t|^2\), \(q_0\cdot z=2/41\), and \(|z|^2\ge4(2a+1)^2/1681\) when \(A\ge a\). For each of the two walls containing the edge \(vp\), its scalar product with \(z\) is \(2/41\). Every other wall satisfies \(-6/41\le q_i\cdot z\le2/41\) by convex support and uniform-centroid asymmetry. Fourteen certificates also use the same wall equalities at \(t\), since both endpoints are on those walls.

Keep the physical facet-pyramid masses, opposition weights, footprint bounds and polar contact weights of the preceding five-wall theorem. Its ray representation is \(\sum\lambda_iq_i=-q_0/3\), with nonnegative weights on the three selected triangle vertices and zero, of total weight one. Its centroid identities include \(\sum_i b_iq_i=0\) and \(\sum_i W_{hi}q_i=-q_h\). Testing each of these same identities against \(z\) gives the added scalar rows. All pointwise inequalities hold after multiplication by the same nonnegative weights used by the older Gram blocks. Allowing the positive semidefinite matrices to vary independently enlarges the feasible set. An exact contradiction still excludes all true solids satisfying the stated incidences.

## From 21 contradictions to complete assignments

At each candidate highest corner the opposite base-normal point \(-q_0/A\) lies on the polar face formed by its incident walls. Every triangulation of that polygon therefore contains a closed triangle containing this point. The previous height-interval theorem leaves seven possible contact triples, 256, 267, 356, 367, 456, 467 and 567. The new certificates also identify the two walls on the putative edge to a parent on the base. For each such edge, the verifier seeks a triangulation for which all potentially supporting triangles have an exact exclusion. A recurrence over the two subpolygons of a boundary-edge triangle checks this condition.

The starting family had **8,953** assignments and **15,494** possible highest-corner sites. None of those sites is the marked unstable root. Exactly 1,772 send their next tree edge onto the stable base. The 21 common incidence certificates exclude all 1,772, leaving 13,722 top sites and 8,093 assignments in this family. Each computational contradiction represents all coordinates with the given contact conditions. The count authenticates the actual graph, canonical polar labels, physical parent, corner incidence and all members of the empty or nonempty sets of possible highest corners. A separate implementation independently reproduced the 1,772 sites and 860 marks.

## Replay

From an extracted archive run `python -B -S replay.py`. The standard-Python verifier checks all 4,179 integer positive-definite matrices in both pivot orders. The maximum rounding charge is zero. It reconstructs `excluded.json.gz`, the complete 69,683-mark `remaining.json.gz`, `pairings.json` and `summary.json`. With `--archives DIRECTORY` it also checks the pinned predecessor archives, the earlier ledger difference, and the exact shared model source files. The earlier height and highest-wall theorems supply the proof of the seven input triangle bounds.

The proof archive contains 11,936,891 bytes. Its SHA-256 is `04fddec34f3e9b497c334f084df8247fa430f3026de6d5023c72e21054066733`. [Download the 21 exact certificates and census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-highest-corner-uphill-edge.zip)

The two preceding proofs establish the possible highest wall and the seven contact triangles used as inputs. [Highest-wall theorem](five-roof-highest-wall.md) · [Height-interval theorem](five-roof-height-interval.md)
