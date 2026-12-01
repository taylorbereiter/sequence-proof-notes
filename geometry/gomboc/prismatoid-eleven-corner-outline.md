# Every seventeen-edge prize candidate needs vertices on more than two parallel planes

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2026. External mathematical review is pending.

**A full-dimensional convex polyhedron of uniform density whose vertices lie in two parallel planes needs at least eleven true corners in its perpendicular outline if it has just one strictly unstable corner about its center of mass.** The outline is its orthogonal projection onto a plane parallel to the two layers. In particular, the solid itself needs at least eleven vertices. The assertion holds for arbitrary layer dimensions, separation, and relative displacement. It assumes only one strictly unstable corner and places no condition on the number of stable faces.

Two consequences concern homogeneous polyhedra with exactly one stable and one unstable equilibrium, all equilibria nondegenerate.

- **A qualifying solid whose vertices lie in two parallel planes has at least eighteen edges.** The earlier edge bound gives at least seventeen. At exactly seventeen, the vertex theorem gives ten vertices and nine faces. Ten physical vertices can project to at most ten true outline corners. Thus every two-layer construction is excluded across the entire seventeen-edge atlas. A remaining face layout could still be realized with vertices outside every such pair of planes. [Edge and vertex bounds](seventeen-edges.pdf)
- **A qualifying solid invariant under reflection in a plane has at least twenty-eight edges.** Its section by that plane equals its projection. The unique radial maximum and zero saddle equilibria imply that the section has exactly one strictly unstable corner about the projected centroid. The argument below gives at least eleven section sides, and the mirror incidence theorem gives $E\ge 2k-2+\lceil 2k/3\rceil\ge28$. A rotational symmetry without a plane of reflection has a separate bound. [Planar equilibrium argument](mirror-seven-sides.md) · [Mirror incidence theorem](symmetry-twenty.md)

## Why a decagon cannot be the outline

The geometric input is the centroid inclusion $p=3z-2g\in Q$, where $Q$ is the outline, $g$ its uniform area centroid, and $z$ the projection of the volume centroid. Use $z=0$ as origin. The other input, $-Q/3\subseteq Q$, follows from the centroid asymmetry of a uniform three-dimensional convex body. In a two-layer solid every strict radial maximum of the outline lifts to a strict spatially unstable vertex on at least one layer. The earlier proof establishes these facts, the two monotone arcs of the outline, all area identities and the exact exclusions through nine true corners. A mirror section has the same planar hypotheses by the previous paragraph. [Full analytic proof and previous certificates](prismatoid-ten-corner-outline.md)

Suppose $Q$ is a decagon with one strict radial maximum. Its vertices form a path $x_0,\ldots,x_9$ directed toward that maximum, after the stable edge is omitted. Reverse the path if necessary. The peak index is one of $0,1,2,3,4$. The first three cases have direct certificates using the exact centroid, triangle areas, support, angular and convex-combination conditions.

For each of the two remaining roots, express the centroid witness $p$ as a convex combination of the outline vertices. At least one index $w$ must satisfy
\[
                       p\cdot x_w\ \ge\ |p|^2 .
\]
Indeed taking the dot product of the convex combination with $p$ gives exactly $|p|^2$. Attach $p$ as a leaf below $x_w$ in the rooted path. The length bound along this new edge is the same weak inequality satisfied by every other edge. For each $x_i$, the common ancestor of $p$ and $x_i$ is the vertex with path index equal to the median of $i,w,$ and the peak index. Their distance in the augmented tree is $1+|i-w|$. This branch imposes no condition on the physical location of the line from $p$ to $x_w$ within a facet.

At distance $d$ the oriented path argument in the earlier note gives $p\cdot x_i\ge-|x_{\rm anc}|^2\cos^{d+1}(\pi/(d+1))$. The proof uses certified rational upper estimates for $d\le9$. At distance ten it is enough to use $p\cdot x_i\ge-|x_{\rm anc}|^2$ from Cauchy's inequality and the rootward radius ordering. The closed tests include $p=0$, a witness equal to its parent, and tied choices of $w$.

## Arithmetic and scope

The decagon uses a Gram matrix on twelve vectors, together with multiples by ten rim areas, 120 triangle areas, 80 edge slacks and ten convex coefficients of the centroid witness. There are 221 positive semidefinite blocks, including the unweighted Gram matrix. A certificate can contradict these necessary conditions even when the feasible matrices are allowed to have rank exceeding two.

| Peak index | Cases | Positive definite integer matrices | Largest rounding error over $10^{10}$ |
|---:|---:|---:|---:|
| 0 | 1 | 221 | 9,503 |
| 1 | 1 | 221 | 9,724 |
| 2 | 1 | 221 | 9,945 |
| 3 | 10 | 2,210 | 10,166 |
| 4 | 10 | 2,210 | 10,608 |

All twenty-three decagon certificates pass exact integer elimination. They account for 5,083 positive definite matrices. The same archive replays the earlier four octagon and five nine-corner certificates, giving **6,397 positive definite matrices in total**. Outlines with fewer than eight vertices satisfy the octagon's weak equations after repeating the peak as an extra label. All proof files, matrix builders, earlier analytic arguments and an integrity manifest are included.

Extract the archive and run **python -B -S check_prismatoid_eleven.py**. This uses Python's standard library. [Download certificates and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/prismatoid-eleven-corner-outline.zip)
