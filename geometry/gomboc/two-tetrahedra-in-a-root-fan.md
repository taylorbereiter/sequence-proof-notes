# A two-tetrahedron test rules out 243 marked trees across six seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. External mathematical review is pending.

The volume of an inscribed tetrahedron places a restriction on which edges can lead uphill to the unique unstable corner of a uniform polyhedron. Applied to six seventeen-edge layouts, the test excludes **243 marked trees** and all **996** stable-face choices recorded for them in the comparison. A marked tree specifies the layout, the unstable corner and nine uphill edges. Each excluded tree is impossible in every geometric realization with the specified properties. Other trees remain on each layout. [Exact proof, data and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-tetrahedra-root-fan.zip)

A concrete example is layout 2, unstable corner 5, tree mask 59989. An earlier theorem showed that this placement required a largest-to-smallest volume ratio exceeding 12 in a specified seven-piece partition. The new result excludes the placement for every volume ratio and every stable-face choice in a mono-monostatic solid. [Earlier volume-ratio theorem](volume-ratio-shadow-trees.md)

## Why pairs of tetrahedra suffice

Let $P$ be a uniform three-dimensional convex polyhedron centered at its volume centroid. Choose a root corner $x_r$ and a spanning tree whose arrows $i\to j$ satisfy $x_i\cdot(x_j-x_i)\ge0$. Triangulate every true face missing $x_r$ and cone each resulting triangle to $x_r$. Write $m_T$ for the volume fraction of the tetrahedron on base triangle $T$. The tetrahedra partition $P$ up to their boundaries. The centroid equation gives

$$
\sum_T m_T=1,\qquad
\sum_T m_T\left(x_r+\sum_{i\in T}x_i\right)=0.
$$

For a solid with one stable face, each $m_T<14/15$. For a solid with one unstable corner, a tetrahedron consisting of a true degree-three corner and its three true neighbors has $m_T<4/5$. Replace these strict bounds by the weak bounds $m_T\le c_T$ when applying the test. Use $c_T=1$ when testing without a volume bound. [Stable-face bound](stable-faces-and-inscribed-tetrahedra.md) · [Simple-corner bound](simple-corner-volume.md)

Every $c_T$ used here exceeds one half. At a vertex of the polytope $\{0\le m_T\le c_T,\ \sum m_T=1\}$, at most one coordinate can be strictly between its bounds, since two such coordinates could be varied in opposite directions. Two coordinates cannot both attain their upper bounds. Thus every vertex puts $c_T$ on one triangle $T$ and $1-c_T$ on a different triangle $U$. The latter mass fits its bound because $c_U>1/2$. A single nonzero coordinate is the case $c_T=1$.

It suffices, for one suitable triangulation of every face, to show that for every ordered pair $T,U$ of distinct base triangles,

$$
x_r\cdot\left(x_r+c_T\sum_{i\in T}x_i+(1-c_T)\sum_{i\in U}x_i\right)>0.
$$

Convex interpolation would give the same strict inequality for the physical masses, contradicting the centroid equation. This criterion applies to arbitrary rooted trees and any number of corners when the necessary mass bounds and scalar inequalities are available.

## Verifying the positive projection

Write $w_i=c_T{\bf1}_{i\in T}+(1-c_T){\bf1}_{i\in U}$. For most pairs a direct depth estimate suffices. At depth $d$ below the root, $x_r\cdot x_i\ge-|x_r|^2\cos^{d+1}(\pi/(d+1))$. Indeed each path step bounds the ratio of radii by the cosine of its turning angle. Appending the angle from the endpoint to the opposite root direction gives total angle at least $\pi$, and concavity of $\log\cos$ bounds the product when the projection is negative. The checker verifies rational outward roundings for all depths used.

For the other pairs the archive supplies nonnegative rational multipliers $y_i$ on the arrows $i\to p(i)$. The quadratic form

$$
2x_r\cdot\left(x_r+\sum_i w_ix_i\right)
   -2\sum_{i\ne r}y_i\,x_i\cdot(x_{p(i)}-x_i)
$$

is positive definite as a scalar form in the ten vertex labels. Apply it to each of the three coordinate vectors and sum. The resulting strict inequality, together with the uphill arrows, proves the required projection. Permuting labels while preserving the root, tree and $w_i$ preserves the certificate. The checker uses this to verify 5,896 ordered-pair references with 310 distinct positive definite integer matrices. It regenerates the rooted tree from each edge mask and verifies that the listed triangles exactly tile every physical face used by that fan.

## The six-layout comparison

The frozen comparison consists of 9,521 marked trees on atlas layouts 0 through 5. It retains the placements admitted by the earlier angular and 494-source physical-transfer survey after removing hits of the 29-source bridge survey. The analysis tried triangulations of the physical faces, first with unit caps, then with $14/15$, and finally with the additional $4/5$ cap on simple-corner tetrahedra. Each placement appears once under the first method to produce a proof. The 100 additional proofs using volume bounds cover 441 recorded stable-face choices. These counts describe this comparison and these tests.

| First successful test | Excluded marked trees | Recorded stable-face choices |
|---|---:|---:|
| No volume restriction | 143 | 555 |
| Every tetrahedron at most $14/15$ | 59 | 282 |
| Simple-corner tetrahedra at most $4/5$ as well | 41 | 159 |
| **Total** | **243** | **996** |

The numbers of excluded trees on layouts 0 to 5 are respectively 33, 36, 49, 49, 39 and 37. The first test and the two-tetrahedron interpolation use only the specified uphill tree and the physical centroid. The second additionally assumes one stable face. The third additionally assumes one unstable corner.

Extract the archive and run **python -B -S replay.py** for all geometric label, triangulation, angle and integer matrix checks. It includes the frozen mass-bound prerequisite archives with their own replay directions. [Download the archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-tetrahedra-root-fan.zip)

## Supplement for layouts 512 and 589

For a seventeen-edge prize candidate, any inscribed tetrahedron has volume fraction below $10/11$, and a tetrahedron cut off by a three-edge corner has fraction below $7/9$. Use the labeled faces from layouts 512 and 589 and apply the ordered-pair test above with these two limits. This excludes 21 specified rooted trees on 512 and 13 on 589, allowing any choice of the stable face. Each excluded tree is identified by its true-edge mask and its root. These 34 statements can overlap other proofs for the same layouts. Both layouts remain open. [Universal volume bound](one-eleventh-outside.md) · [Three-edge corner bound](simple-corner-seven-ninths.md) · [Certificates and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-512-589-capped-fans.zip)

The two limiting weights, written with a common denominator of 99, have numerators 90 and 77. The supplement checks the actual face triangulations, the tree comparisons and 757 ordered pairs requiring an integer matrix certificate. It verifies 245 distinct positive definite matrices. Extract it and run `python -B -S check_target_fan_caps.py`. Archive SHA-256 is `be3a5ecd50924f9cfa274af3771e0ea84d7c7af1729c10ae72b9740cedf4422e`.
