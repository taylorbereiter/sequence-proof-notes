# A nine-face polyhedron with one resting face needs more than 20% variation in face area

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** Let a homogeneous convex three-polyhedron have nine facets, a single strictly stable face, and nondegenerate equilibria. Its largest face has **more than $6/5$ the area of its smallest**. Consequently, if all face areas are within a factor $6/5$ of one another, a homogeneous polyhedron in the nondegenerate mono-monostatic prize class has **at least eighteen edges**. The latter uses the earlier exclusion below seventeen and the result that any qualifying seventeen-edge solid has ten vertices and nine faces. [General lower bound](seventeen-edges.pdf) · [Complete seventeen-edge nine-vertex exclusion](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-complete.zip)

There is a separate restriction invariant under arbitrary invertible affine transformations. Join the volume centroid to every facet, and write $b_i$ for the fraction of the total volume in the resulting pyramid. Then

$$\max_i b_i>2\min_i b_i,\qquad \max_i b_i>2/15,\qquad \min_i b_i<1/12.$$

These quantities can be measured on a single realization before trying any stretch or shear. All pyramids and the entire solid have their volumes scaled by the same absolute determinant. The area threshold uses the actual metric of the proposed solid.

There must also be two **edge-adjacent** faces whose area ratio, in some order, exceeds $\sqrt[3]{6/5}$. The dual graph has nine vertices and is three-connected. On a shortest path of length $d$, each of the $d-1$ interior distance layers separates its two endpoints and hence contains at least three vertices. Thus $2+3(d-1)\le9$ and $d\le3$. Use such a path between the smallest and largest faces and multiply the consecutive ratios.

## The location of the mass

Use polar coordinates $q_i$ for the facets about the volume centroid, with supporting inequalities $q_i\cdot x\le1$. From each nonstable face select an adjacent parent satisfying $q_i\cdot q_j\ge |q_i|^2$. These choices give an uphill tree rooted at the stable face. They always exist because the incident polar edges generate the tangent cone at a nonpeak vertex. The following volume floors hold in **every** such tree.

| Facets selected by distance from the stable face in the tree | Combined fraction of the solid in their pyramids |
|---|---:|
| At least three steps | more than 20% |
| At least five steps | more than 10% |
| At least six steps | more than 5% |

Every degree-one member of the undirected tree has an individual pyramid of more than 1% of the volume. These fractions refer to the nine pyramids from the original volume centroid. Deleting a wall produces a different volume question. [Bounds for wall deletion](leaf-wall-deletion.md)

## Constraints used in the exact computation

Scale so the stable root has $|q_0|=1$. It is a farthest polar vertex. Put $G_{ij}=q_i\cdot q_j$, put $u_i=4b_i$, and let $c_i$ be the area centroid of facet $i$. We use $0\le u_i\le1$, $\sum u_i=4$ and $\sum u_iq_i=0$. The individual upper bound follows from the affine subspace concentration theorem for a single polar point. For selected $h$ the weights

$$w_{hi}=3b_i(1-q_h\cdot c_i)$$

are nonnegative, vanish at $i=h$, sum to three and satisfy $\sum_i w_{hi}q_i=-q_h$. They are at most $5549/5000$. Centroid asymmetry bounds them by $12b_i$. For adjacent facets the area centroid inequality on the facet improves this to $8b_i$. If the stable foot $q_0$ is used, the value of the affine function $1-q_h\cdot x$ at $c_0$ lies between one third of its value at $q_0$ and one third of that value plus $8/3$. Cone a triangulation of the face from the foot and average the values at its three triangle vertices to obtain this interval. [Freyer, Henk and Kipp, Theorem 1.1](https://arxiv.org/abs/2207.08477) · [Sharp opposition coefficient](sharp-polar-coefficients.pdf) · [Centroid identities and adjacency refinement](coupled-opposition-weights.md)

The previously certified six rooted shapes exhaust all possibilities. The replay includes and reruns their proof. A comparison to a different parent that would create a cycle or one of the 280 excluded rooted shapes cannot be uphill. This gives additional weak linear inequalities in $G$. For two vertices at tree distance $d$ with common ancestor $a$ nearest to them, we use $G_{ij}\ge-|q_a|^2\cos^{d+1}(\pi/(d+1))$ when $d\ge2$, with upward rational bounds on the coefficient. Multiply the edge contraction bounds along the two branches and use concavity of the logarithm of cosine. The adjacent case has nonnegative dot product. [Six-tree prerequisite and proof](polar-coupled-280.md)

For each choice of weights the model uses the Gram matrix together with positive semidefinite copies $u_iG$, $(1-u_i)G$, and the corresponding copies for $w_{hi}$ divided by its established cap. Their pair sums are $G$. Weight sums give matrix equalities. Vector balances are dotted with every Gram vector. A linear inequality between weights with nonnegative slack can also be multiplied by $G$ and represented by an extra positive semidefinite block. Division by the sum of its positive coefficients bounds the new multiplier by one. For a proposed limit on the mass of a group of faces the individual and group opposition caps also follow from $w_{hi}\le12b_i$. To test the maximum-to-minimum mass ratio, an extra weight equal to nine times the smallest $b_i$ bounds every $4b_i$ from both sides.

## Testing the face areas

Write $t_i=u_i$ and $\alpha_i=t_i|q_i|$. Since $b_i=A_i/(3V|q_i|)$, where $A_i$ is its area and $V$ the volume, $\alpha_i$ is proportional to $A_i$. Suppose $\max\alpha_i\le K\min\alpha_i$. The following necessary inequalities use only weighted Gram entries. For every child $i$ with parent $j$,

$$ K t_i\ge t_j,\qquad K t_j|q_j|^2\ge t_i|q_i|^2.$$

They follow from $|q_i|\le |q_j|$ and the area ratio. For every positive $a$, $K t_i(a^2 |q_i|^2+4)\ge4a t_0$, by the square $(a|q_i|-2)^2\ge0$. For every pair $i,j$ we also have $|t_jq_j\cdot q_i|\le Kt_i|q_i|^2$. Some certificates adjoin vectors $v_i=t_iq_i$. The entries $v_i\cdot z$ then equal the corresponding entries of $t_iG$, and their squared norms are within factor $K^2$. All have norm at most one. If all nine are adjoined, their sum is zero.

For some interval certificates let $m=\min\alpha_i^2$ and use the positive semidefinite pair $mG,(1-m)G$. Suppose $l\le t_i\le h$. Then

$$m\le((l+h)t_i-lh)|q_i|^2,\qquad K^2m\ge(2a t_i-a^2)|q_i|^2.$$

The first follows from $(h-t_i)(t_i-l)\ge0$, the second from $(t_i-a)^2\ge0$. A certified interval $L\le t_0\le H$ gives $t_i\ge L/K$ because $|q_i|\le1$. The checker takes a union of closed intervals covering $0\le t_0\le1$ separately on each rooted shape. Thus no value of the stable face's pyramid mass is lost between cases.

## Reproduction

Extract the archive and run Python 3 with `python -B -S replay.py`. The script regenerates the six rooted trees by checking the previous exclusions, reconstructs the linear rows for each new contradiction, and tests integer dual multipliers and positive definite matrices with fraction-free elimination. Every true Gram entry has absolute value at most one. The diagonal pads and off-diagonal integer rounding are charged against this bound, with the two scaled copies in each weight partition charged together. The summed charge must be strictly smaller than the certificate's integer normalization. This is the same integer separation test used in the earlier small-core proof. The final step checks the mass thresholds, area-interval cover, distances and individual leaf coverage on each tree. [Residual check explained](small-core-peak-margins.md) · [Self-contained certificate archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-face-pyramid-masses.zip)
