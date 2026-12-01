# How far the average of the corners must lie from the center of mass

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2026. External mathematical review is pending.

**A uniform convex polyhedron with ten vertices and a unique unstable corner must have a measurable offset between two natural centers.** Give the corners equal weight to find their average. Give the entire volume uniform density to find its center of mass. The distance between those points exceeds 9 percent of the root-mean-square corner distance from the center of mass. The statement applies in the nondegenerate class for any number of edges or stable faces.

If that offset is at most 10 percent, the solid must obey three further restrictions.

1. Every corner except the unstable one has exactly one other corner in the closed half-space beyond its own perpendicular plane. More explicitly, place the center of mass at zero and take a corner $x$. Exactly one other corner $y$ satisfies $x\cdot(y-x)\ge0$. Those links are true edges and form one path through all ten corners. The unstable corner divides the path into arms of five and four edges.
2. The tip of each arm, together with the next-to-last corner of the longer arm, forms a triangular face. Connecting that face to the unstable corner gives a tetrahedron holding **at least 9/16 of the whole volume**. The center of mass lies strictly inside this tetrahedron. Starting at the unstable corner and looking through the center of mass, the ray exits through the interior of the specified triangular face.
3. In a 17-edge prize candidate, the tree on the nine faces uses the complementary eight edges. In the frozen census of 556 unresolved layouts, 247,440 oriented paths visit all ten corners. The required triangular face leaves 23,018, of which 13,905 admit a complementary face tree of a permitted shape. All 556 layouts retain at least one assignment. The cutoff and these counts apply only in the stated near-centroid case. [Complementary trees](shadow-pair.pdf) · [556-layout census](affine-peak-atlas.md)

If the outer radius divided by the inner radius about the volume centroid is also at most 4.8, a previously proved restriction leaves one rooted path shape for the nine faces, with arms of lengths two and six. Imposing both conditions leaves 10,240 choices of a corner path and a stable face on 555 of the 556 layouts. Layout 632 admits none. It has four triangles, three quadrilaterals and two pentagons. This conditional exclusion leaves its other geometries open. [Radius theorem and verifier](cap-centroid-path.md)

There is also a bound for the faces. For a uniform convex polyhedron with nine faces and a unique stable face in the nondegenerate class, draw one vector perpendicular to each face, pointing outward, of length equal to the reciprocal of the distance from its plane to the volume centroid. The length of their average exceeds 20 percent of their root-mean-square length. This uses the volume centroid of the original solid throughout. [Polar coefficient bound](sharp-polar-coefficients.pdf)

## The centroid and tree equations

Write $G_{ij}=x_i\cdot x_j$ and normalize the largest squared radius $G_{00}$ to one. For $n$ corners, an offset at most $h$ means

$$
\sum_{i,j}G_{ij}\le nh^2\sum_i G_{ii}.
$$

An arrow $i\to j$ requires $G_{ij}\ge G_{ii}$. It strictly increases squared radius because the corners are distinct. On every path to the first common ancestor of two vertices, the known angular bound supplies a lower bound on their dot product. Replacing a parent by another corner that has a nonnegative derivative and is outside the detached subtree gives another valid tree. If its rooted shape has already been excluded, the reversed weak inequality is therefore necessary. These shape exclusions apply even to links between nonadjacent corners. The earlier exhaustive classifications leave 46 of the 719 rooted ten-corner shapes, and six of the 286 nine-corner polar shapes. [Corner classification](primal-coupled-673.md) · [Face classification](polar-coupled-280.md)

For each apex $x_a$, triangulate the faces away from it and cone their triangles to $x_a$. The tetrahedra partition the body. Write $w_{ai}$ for the total volume fraction of tetrahedra containing the other corner $i$. Then $0\le w_{ai}\le1$, $\sum_{i\ne a}w_{ai}=3$, and $\sum_{i\ne a}w_{ai}x_i=-x_a$ by the tetrahedron centroid formula. For the polar vectors there are nonnegative weights satisfying the same two equalities and the bound $w_{ai}\le5549/5000$. [Proof of the polar bound](sharp-polar-coefficients.pdf)

Let $C$ be the relevant upper bound. The Gram matrix multiplied by $w_{ai}/C$, and the same matrix multiplied by $1-w_{ai}/C$, are positive semidefinite. They sum to the original matrix. Every homogeneous arrow, angular and offset inequality applies to each scaled matrix. The centroid equality at apex $a$ gives a linear equation upon taking its dot product with each corner. The checker combines these equations and inequalities, then verifies positive definiteness of integer matrices by exact elimination. The integer residual allowance includes diagonal padding and all rounded off-diagonal entries. Each true entry of a scaled matrix is bounded in absolute value by its weight, because all squared radii are at most one. For $k$ apexes the weights of all matrix blocks, including the original, sum to $1+(n-1)k$. In each certificate the total allowance is strictly below the contradiction margin.

At $h=1/5$ these tests exclude all six polar shapes. At $h=1/10$ they exclude 45 primal shapes. At $h=9/100$ they also exclude the remaining two-arm path. The following argument studies that last path at $h=1/10$.

## The tetrahedron and uniqueness

Label the long arm $0,1,2,3,4,5$ and the short arm $0,6,7,8,9$. Put $z_i=x_0\cdot x_i$. The three smallest nonroot values have sum at most $-1$. Indeed, $\sum w_{0i}z_i=-1$, $\sum w_{0i}=3$, and each weight is at most one. Angular bounds from the root leave five possible triples. Four have exact contradictions after ordering their values against all outside entries. This leaves vertices $4,5,9$.

Take any of the root triangulations above. For weights $w_{04}$ and $w_{09}$, split the unit square into 16 closed quarter-by-quarter squares. The certificates exclude 15 of them. In the remaining square, split $w_{05}$ into quarters and bisect the surviving boxes. The verifier checks an entire closed cover. Each box either has an exact contradiction or a lower-endpoint sum of at least $41/16$ for the three weights. Each sector missing one of the three marked corners contributes at most twice its volume fraction to this sum. The sector containing all three, if present, contributes three times its fraction. Its fraction is therefore at least $41/16-2=9/16$.

Every boundary triangulation from the root must thus contain triangle $(4,5,9)$. If it lay inside a face with another vertex, triangulating that face by a fan from the other vertex would omit the triangle. It follows that the three corners are a true triangular face, and its tetrahedron with the root has the claimed volume.

Consider another permissible parent of any nonroot corner. Every reattachment must keep the same rooted path shape. Detaching a terminal segment from an arm leaves a path. To produce a different path, its detached end must attach to the tip of the opposite arm. The arm lengths can remain five and four only by moving the single tip 5 to the tip 9. The alternative has long arm $(0,6,7,8,9,5)$ and short arm $(0,1,2,3,4)$. It requires the same triangular face.

A separate exact certificate excludes the two parent choices coexisting. Apply the arrow, angular and forbidden-parent inequalities for both trees to the same Gram matrix. Here a reattachment to any shape other than the one remaining at the 10 percent threshold is forbidden. In the cone partition at 0, set aside a volume fraction $m=9/16$ of the tetrahedron with vertices $0,4,5,9$. The remaining mass can be written with normalized participation weights $0\le u_i\le1$, $\sum u_i=3$. Its centroid equation is

$$
x_0 + m(x_4+x_5+x_9)+(1-m)\sum_{i\ne0}u_i x_i=0.
$$

The partition at apex 5 is the ordinary one. Both partitions obey the same offset constraint. The proof verifies 37 integer matrix blocks for this contradiction. Thus each nonroot corner has exactly one permissible parent. Choosing a tree along actual edges shows that each unique parent is adjacent.

## Why the tetrahedron contains the center of mass

This volume argument applies to any tetrahedron $T$ in any three-dimensional convex body $P$ of uniform density. Normalize the volume of $T$ to one, put $m=V(T)/V(P)$, and let $D=1/m-1$. Take any barycentric coordinate $L$ with respect to $T$. It has mean $1/4$ on $T$. Its minimum on $P$ is $-a$ with $a\ge0$. If $a>0$, coning the opposite face $L=0$ to a minimizer gives a tetrahedron inside $P$ on the other side of that face. It has volume $a$ and mean $-a/4$. The remaining region has volume $D-a$ and $L\ge-a$. The same estimate holds at $a=0$. Consequently the volume centroid $g$ obeys

$$
L(g)\ \ge\ m\left(\tfrac14-aD+\tfrac34a^2\right)
\ \ge\ m\left(\tfrac14-D^2/3\right).
$$

At $m\ge9/16$ all four coordinates are at least $47/1728>0$. More generally any inscribed tetrahedron occupying more than $2/(2+\sqrt3)$ of a convex body contains its centroid strictly inside. The 17-edge conclusion about the exit ray follows by continuing the line from the apex through this interior point to the opposite triangular face of the body.

## Reproduction

Extract the archive and run `python -B -S check_centroid_separation.py`. It replays the two prerequisite tree classifications, checks the polar coefficient arithmetic and the 81 new certificates (1,995 positive integer matrices), verifies coverage of the weight intervals, then walks the Hamiltonian paths on the 633 atlas layouts. The arithmetic phase requires only standard Python. The census reports both the 633-layout baseline and the published 556-layout subset. The exact minimum edge count remains open. [Certificates, atlas and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/centroid-separation.zip)
