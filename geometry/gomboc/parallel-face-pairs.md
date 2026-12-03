# Two pairs of parallel faces leave one possible arrangement at seventeen edges

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex. December 4, 2026. External mathematical review is pending.

A homogeneous convex 17-edge polyhedron in the nondegenerate Gömböcedron class can have **at most two pairs of parallel facets**. If it has two, its canonical face tree must have arms of lengths six and two. Label their faces in order from the resting face 0 by $1,2,3,4,5,6$ and $7,8$. **The pairs must be $2,8$ and $4,7$**. Its upward-facing walls must be $3,4,5,6,8$. This condition leaves **2,044 of the current 54,780 marked assignments** on 389 layouts. Whether even one of those solids exists is open.

For construction, a 17-edge target cannot be produced from a parallelepiped by cuts that preserve positive-area pieces of all six original facets. The three parallel pairs would survive. If a construction retains two pairs, the distances to those planes must also meet the bounds below. These are extra conditions on that construction strategy. The unconditional minimum-edge interval remains 17 through 278. [Preceding face-tree classification](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/five-wall-tree-exclusion.md) · [Current unconditional layout census](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layouts-165-and-362.md)

## The elementary two-pair bound

A subsequent test of the common direction of the four paired faces narrows the 2,044 assignments to 372 on 137 layouts. [Common direction theorem and reproducible list](parallel-pair-common-axis.md)

Write the facet inequalities about the volume centroid as $q_i\cdot x\le1$ and scale to $\|q_0\|=1$. Parallel facets have opposite outward normals, so write $q_a=-s q_b$. The distance to face $b$ divided by that to face $a$ is $s$. Centroid asymmetry gives $1/3\le s\le3$. The resting face has already been excluded from every possible pair. Two siblings in the polar ascent tree have positive dot products with their common parent, so they cannot be antipodal. [Resting-face exclusion](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/no-parallel-resting-face.md)

Along a path from an ancestor to a descendant, the child-to-parent radius ratio on each edge is at most the cosine of the turn. Between antipodal endpoints the turns total at least $\pi$. Concavity of log cosine bounds the radius ratio by $\cos^d(\pi/d)$ on a path of $d$ steps when such a path is possible. Four steps or fewer contradict $s\le3$. Five steps force $s>72/25$, and six force $s\ge64/27$.

**Five steps cannot end at a leaf.** Take the supporting planes of the parallel pair as heights 0 and 1, with the farther face at 1. Write $u$ for the top-to-bottom linear scale of the frustum with the same mean height. The mean gives

$$
(3s-1)u^2+(2s-2)u+s-3=0.
$$

Brunn's section theorem makes the square root of the actual section density concave. Subtracting the affine square root of the matching frustum density leaves a concave function. Equal mass and first moment force the actual density at the top to be at most $3u^2/(1+u+u^2)$. The fraction of volume in the centroid pyramid on that facet is at most $3u^2/[4(1+u+u^2)]$, using the lower bound $1/4$ for the centroid height. For $s\ge72/25$ the displayed polynomial is positive at $u=1/20$ and increasing on the nonnegative axis, so $u<1/20$. The pyramid contains less than 1% of the solid. Every leaf requires more than 1%. [Frustum comparison](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/retained-centroid-frustum.md) · [Leaf volume theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/nine-face-pyramid-masses.md)

On the seven-plus-one tree, any within-long-arm pair still allowed by this argument contains label 1. Every cross-arm pair contains the short leaf 8. On the depth-five fork, the only nonroot ancestor pairs at distance at least five end at leaves five steps away. The sibling pair is also impossible. Thus every admissible parallel pair on the fork contains its short leaf 8. On the six-plus-two tree, the single within-long-arm pair at distance five ends at a leaf, so every parallel pair contains either 7 or 8. A facet can have only one parallel partner because a convex body has a unique supporting plane for each outward unit normal. These three observations prove the two-pair bound.

## Reducing two pairs to one labeled possibility

The Gram matrix has entries $G_{ij}=q_i\cdot q_j$. If $q_a=-s q_b$ with $l\le s\le h$, every nonnegative multiple of $G$ satisfies

$$
G_{aa}+(l+h)G_{ab}+lhG_{bb}\le0.
$$

The left side is $(s-l)(s-h)G_{bb}$. Introduce the two positive semidefinite copies $P=G/(1+s)$ and $Q=sG/(1+s)$. Their sum is $G$, and $P_{aj}+Q_{bj}=0$ for each $j$. Each available sign of $G_{bi}$ supplies the two endpoint inequalities for $G_{ai}=-sG_{bi}$. The allowed overhead sign patterns apply with weak inequalities. Parallel nonvertical walls have opposite overhead signs. Two parallel vertical walls would contradict the existing limit of one vertical wall. [Signed overhead patterns](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/overhead-facets.md)

For the area centroid $c_i$ on face $i$, use $U_i=4b_i$, where $b_i$ is the centroid pyramid volume fraction. The normalized weights $w_{hi}=(27/40)U_i(1-q_h\cdot c_i)$ vanish for $i=h$. Substitution of $q_a=-s q_b$ gives $40(w_{ai}+s w_{bi})=27U_i(1+s)$. Multiplying by $G_{bj}$ and using $sG_{bj}=-G_{aj}$ makes this identity linear in the weighted Gram entries. The checker also applies the published bounds on pyramid volumes, the root's projected area, opposition weights and the centered radius ratio. For ratios $s>1$, the frustum argument above gives an upper bound on the farther wall's pyramid weight. On the seven-plus-one tree these rows exclude both remaining within-long-arm pairs. [Opposition identities](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/coupled-opposition-weights.md) · [Centered radius bound](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/seventeen-edge-radius-twenty.md)

In the six-plus-two tree the one-pair tests leave $28,38,47,57$, where $28$ means the pair $\{2,8\}$. Exhausting disjoint pairs and allowed overhead signs leaves only $28,47$ with overhead set $34568$. For this last case write $q_2=-s q_8$, $q_4=-t q_7$. Additional certificates give

$$
11/9<s<19/9,\qquad 1/3\le t<1.
$$

To check the upper bound on $t$, append the vector $y=2x/41$ for a highest vertex $x$. The centered radius theorem gives $\|y\|\le1$, and the six-plus-two highest-set theorem gives $q_6\cdot y=2/41$. For each proposed opposite pair the same weighted centroid identities apply with $y$ as the extra Gram vector. The true edge between 7 and 8 gives $q_7\cdot q_8>0$, fixing the signs needed between the four paired normals. The $s$-intervals of width $4/9$ and $t$-intervals of width $2/3$ used in the final tests include their endpoints. [Highest-set theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/entire-top-on-wall-six.md)

## Reproduction

Extract the archive and run `python -I -B -S check.py` with standard Python 3.11 or later. It reconstructs 30 rational certificates, checks 3,692 positive matrices in both pivot orders using integer arithmetic, enumerates all disjoint wall pairs, and recounts the exceptional assignments. The last count uses the fact that two opposite parallel facets cannot share a corner, even at the endpoints of an edge. It is an upper bound on admissible assignments. The remaining geometric realizability question is open.

The archive has 9,150,934 bytes. SHA-256 is `9a3a58cb86580378195214ca3894f9d9c92424f49a8d241b944628ba57c99360`. [Download the proof archive and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-parallel-face-pairs.zip)
