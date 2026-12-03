# The only possible highest corner outside the two deep walls of a seven-step face tree

Research directed by Taylor Bereiter. Mathematical development, computation and internal verification by OpenAI Codex. December 3, 2026. Research preprint awaiting external mathematical review.

Stand a hypothetical uniformly filled, nondegenerate 17-edge Gömböcedron on its sole stable face. Suppose its canonical face tree is the path with arms 0–1–2–3–4–5–6–7 and 0–8, rooted at that face. **If a highest corner lies outside walls 6 and 7, its incident walls are exactly 2, 3 and 5. It differs from the unstable corner, and its physical uphill parent shares the edge cut out by walls 2 and 5.** In particular, every highest edge meets wall 6 or wall 7. If the highest part avoids both walls entirely, it consists of that one corner.

On the pinned starting census, 29,377 marked candidate arrangements carry this face tree. The new result eliminates 9,988 of 11,409 candidate locations for an off-terminal highest corner. Every highest corner belongs to wall 6 or 7 in 27,956 arrangements. Each of the other 1,421 has a single remaining candidate outside those walls. Combining the result with earlier proofs about the physical corner tree excludes nine entire marked arrangements on nine layouts. This leaves 61,381 such arrangements on 512 layouts. A marked arrangement specifies a layout, an uphill corner tree, an unstable corner and a resting face. Other arrangements on all nine affected layouts remain. The minimum-edge question and the remaining 235 corner case are open.

## The three wall labels

Normalize the physical volume centroid to zero. Write the wall planes as \(q_i\cdot x=1\), with \(\lVert q_0\rVert=1\). For a highest corner \(p\), put \(A=-q_0\cdot p\). The earlier seven-arm theorem settles the four- and six-visible-wall patterns and the five-wall pattern through \(A=29/10\). In the remaining case the overhead walls are 3 through 7 and \(29/10<A\le3\). The opposite point \(-q_0/A\) belongs to the convex polygon of wall normals incident to \(p\). If neither wall 6 nor wall 7 contains \(p\), any triangle in that polygon which contains the opposite point must include 5. The four-step long prefix and the one-step short prefix cannot reach \(-q_0/A\). The prior proof further limits the covering triangle to 235, 245 or 345. [Earlier highest-set and roof theorem](seven-arm-highest-contact.md) · [Opposite-ray geometry](sharp-two-arm-ray.md)

In particular, triangulate the polygon by first cutting off the triangle formed by 5 and its two cyclic neighbors. All remaining triangles omit 5, so this specific triangle must cover the opposite point. The reasoning allows a point on a diagonal or a side and requires no strictly positive ray coefficient. The atlas code checks the other triangulations too and then recovers the actual uphill neighbor \(y\) of \(p\) from the rooted physical tree. The possible combinations in the 61,390-assignment starting ledger are as follows.

| Incident walls | Required triangle | Walls shared with the uphill neighbor | Candidate corners | Result |
| --- | --- | --- | ---: | --- |
| 3,4,5 | 345 | 3,5 | 5,009 | Excluded |
| 2,3,4,5 | 245 | 2,5 | 3,217 | Excluded |
| 2,4,5 | 245 | 2,5 | 1,652 | Excluded |
| 2,4,5 | 245 | 2,4 | 110 | Excluded |
| 2,3,5 | 235 | 2,5 | 1,421 | Open |

The entries count physical highest-corner choices. The removed choices occur on 9,971 marked arrangements. Of those, 8,623 newly lose their final off-terminal candidate. A stable-face-parallel highest facet was previously excluded. If an entire highest edge avoided 6 and 7, both endpoints would have to be incident with 2, 3 and 5. Three planes meeting at such a trihedral vertex have a unique intersection, so the endpoints would coincide. This proves that every highest edge meets 6 or 7. The edge conclusion permits one endpoint outside both walls.

## Three apex partitions of a single uniform body

Let \(c_i\) be the true area centroid of facet \(i\), and \(b_i\) the fraction of the volume obtained by coning that facet to the origin. Coning to another point \(X\) of the body changes the height above the facet by the factor \(1-q_i\cdot X\). The pyramid has centroid \((X+3c_i)/4\). Its volume fraction \(\beta_i^X\) consequently satisfies

\[
\beta_i^X=b_i(1-q_i\cdot X),\qquad
0\le\beta_i^X\le4b_i,\qquad
\sum_i\beta_i^X=1,\qquad 3\sum_i\beta_i^Xc_i=-X .
\]

The upper bound uses the uniform-centroid support inequality \(q_i\cdot X\ge-3\). Boundary apices are allowed, with zero mass on incident walls. Apply the identities at the highest corner \(p\), the resting foot \(q_0\), and the physical uphill neighbor \(y\), using the same nine area centroids and the same nine origin masses. With the walls indicated in the third column of the table, \(q_i\cdot y=1\). The uphill condition gives \(p\cdot y\ge |p|^2\), and \(q_0\cdot y\ge q_0\cdot p\) follows from \(p\) being highest. Ray balance may also be dotted with \(y\) when a contact coefficient vanishes.

The exact matrix test adds these relations to the earlier weighted wall centroid, height moment and polar opposition conditions. A nonnegative scalar weight multiplies the Gram matrix of the actual geometric vectors. Splitting the origin weight \(4b_i\) into \(\beta_i^X\) and its nonnegative complement produces two positive semidefinite matrices; every genuine body supplies all these matrices simultaneously. The normalization \(2/41\) for physical vectors uses the established radius bound. The common tilted-direction inequalities use the actual depths 1 through 7 on the long arm and depth 1 on the short arm. The same two-arm argument applies to each prefix of length \(d\), including \(d=7\). The program recomputes the directional upper bounds using outward rational cosine bounds. The scalar wall-direction second moments are needed only in the first label of the required triangle. [Two-arm direction bounds](sharp-two-arm-ray.md) · [Area centroids and apex partitions](fork-entire-highest-set.md) · [17-edge radius bound](seventeen-edge-radius-20-5.md)

For each of the three pairs of required triangle and shared edge, the two records cover the closed intervals \([29/10,59/20]\) and \([59/20,3]\). Only the three required top walls are imposed. Thus the same 245 proof covers the four-wall vertex that also meets wall 3. The six integer certificates verify 1,866 positive definite matrices in each of two elimination orders, with zero rounding charge.

## Nine complete marked arrangements

These nine arrangements have a physical corner tree with arms of seven and two steps. Number that tree from its unstable root along the longer arm first. After the top-site restriction, the only possible highest corners have physical label 3 or 6 on standing rim 01245, or physical label 6 on standing rim 02345. Three earlier exact certificates rule these out at \(A\ge207/100\). That threshold is already valid throughout the seven-plus-one family. [Earlier physical certificates](two-highest-assignment-exclusions.md)

| Layout | Physical tree | Unstable corner | Stable face |
| ---: | ---: | ---: | ---: |
| 16 | 109476 | 2 | 5 |
| 67 | 110129 | 2 | 5 |
| 133 | 43861 | 9 | 3 |
| 239 | 94932 | 7 | 6 |
| 282 | 52588 | 8 | 6 |
| 367 | 90492 | 9 | 3 |
| 391 | 57724 | 8 | 3 |
| 405 | 95457 | 7 | 6 |
| 564 | 53877 | 8 | 3 |

## Replay

Extract the ZIP and run `python -B -S verify.py`. The standard-library checker authenticates and replays the two precursor archives, checks both elimination orders for the new records and rebuilds the entire combinatorial and physical transfer. The machine-readable new marks are in `excluded.json.gz`. The output census is `remaining-after.json.gz`, and `bindings.json` records the exact labeled top choices for the nine exclusions. The starting census comes from the sixteen-layout timed sample, whose release archive has SHA-256 `ab08dad059c486753b62bd82416b6e83ce37d5eedfa807f7dbf9e8f112f8b3c8`. Its embedded remaining-mark ledger has SHA-256 `49e8232b7b880d1f61a5259aa8b2f9f33e25aefa20494735d86d06c8113ed60c`. [Certificate and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seven-arm-apex-return.zip)
