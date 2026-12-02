# The smallest enclosing tetrahedron at a three-edge corner

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

At a three-edge corner of a uniform solid with exactly one strictly stable face and one strictly unstable corner, use the three incident edges as coordinate axes, with each neighboring vertex one unit away along its axis. **Some point of the solid must satisfy $x_1x_2x_3>4/81$.** This test uses the best possible containing tetrahedron that shares the three incident face planes. It applies to every simple corner and every affine image of the solid. An exact census detects violations in 357 of 549 reference solids. [Certificates, independent checker and source data](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-sharp-corner-product.zip)

## The optimal enclosing tetrahedron

Let $P$ be any full-dimensional convex polyhedron with the chosen corner at the origin and its three neighbors at the standard basis vectors. The tangent cone at the corner is the positive octant. Let $E$ be the tetrahedron cut off by the plane through the three neighbors, and write $M=\max_{x\in P}x_1x_2x_3$. For $p_i>0$, let $T(p)$ be the part of the octant satisfying $p\cdot x\le1$. Then

$$
\max_{P\subseteq T(p)}
\frac{\operatorname{vol}(E)}{\operatorname{vol}(T(p))}
=\max_{P\subseteq T(p)}p_1p_2p_3
=\frac1{27M}.
$$

Indeed, $E$ has volume $1/6$ and $T(p)$ has volume $1/(6p_1p_2p_3)$. For any such $p$ and $x\in P$, the arithmetic-geometric mean inequality gives $27\prod_i p_ix_i\le(p\cdot x)^3\le1$. To attain the bound, choose a maximizer $x^*$ of the product. It has three positive coordinates because $E$ contains points with positive product. The directional derivative of $\sum_i\log x_i$ from $x^*$ toward any $x\in P$ is nonpositive. Consequently $\sum_i x_i/(3x_i^*)\le1$ throughout $P$. The coefficients $p_i=1/(3x_i^*)$ give equality. Strict concavity of the log sum makes $x^*$ unique; equality in the arithmetic-geometric mean inequality also makes this enclosing tetrahedron unique.

The true ear volume fraction is at least $1/(27M)$. The known simple-corner theorem makes that fraction strictly less than $3/4$ for a solid with both required equilibria, proving $M>4/81$. The optimization is sharp within the stated family of containing tetrahedra. Whether the equilibrium conditions force a larger universal product remains open. If only uniqueness of the unstable corner is assumed and $M\le4/81$, the same prior theorem says the chosen corner must lie strictly closer to the homogeneous centroid than each of its three neighbors. [Three-quarter ear theorem](simple-corner-three-quarters.md)

## An entire region of a projective family

For a fixed canonical shape with vertices $y$ in the positive octant, the projective corner coordinates have the form $x_i=b_i y_i/H_b(y)$, with $H_b(y)=1+\sum_i(b_i-1)y_i$ positive at every vertex. A given positive $p$ with $\prod_i p_i\ge3/4$ certifies exclusion wherever

$$
\sum_i [1+(p_i-1)b_i]y_i\le1
$$

at every canonical vertex. Those are linear inequalities in the three parameters $b_i$. Since all three $e_i$ are retained, every feasible $p$ satisfies $p_i\le1$. Increasing any of the $b_i$ thus preserves both the supporting inequalities and denominator positivity. For each fixed canonical shape the full set of positive enclosing normals expands when the parameters increase componentwise. In particular an exclusion at one parameter triple applies to every componentwise larger triple. [Projective corner coordinates](projective-corner-frame.md)

## Exact comparison on the 549 reference solids

The following counts use the same 549 integer realizations and all 3,667 of their three-edge corners. The left count records corners that fail the prize-class requirement. The right count records realizations with at least one such corner.

| Method | Corners detected | Reference solids detected |
|---|---:|---:|
| Opposite plane taken from a facet disjoint from corner and neighbors | 89 | 89 |
| Opposite plane taken from any actual facet with positive intercepts | 373 | 353 |
| Optimal containing tetrahedron with the three incident planes fixed | **377** | **357** |
| Direct measurement of the actual ear volume | 545 | 498 |

The disjoint-facet test detects 152 of 7,850 corner–facet marks. In the full atlas 104 simple corners have no disjoint facet, and four of those corners fail the optimal test. The optimal choice also detects four reference solids missed by every individual facet, at corner 0 of layouts 58, 61, 64 and 66. For example, at corner 0 of layout 58 the best actual facet gives the ratio $457/612<3/4$. With axes in neighbor order $(6,7,8)$ the plane $x_1+(9/10)x_2+(5/6)x_3=1$ contains the full solid on its origin side. Its coefficients have product exactly $3/4$. The remaining 141 detections from direct measurement illustrate the extra information provided by the entire volume.

The data distinguish strict inequality and equality. The exact maximum equals $4/81$ at corner 1 of layouts 307 and 548. The other 375 detected corners have smaller maxima, and 3,290 corners have larger maxima. Each detection holds for every invertible affine image of its reference realization. These calculations do not exclude every geometric realization of the corresponding layouts; the minimum edge count remains open. [Reference coordinate atlas](chain-chart-atlas.md)

## Verification

The generator considers vertices, edge interiors and face interiors. Along an edge the product is cubic, so its interior extrema are tested by integer arithmetic in a quadratic extension. At an interior maximizer on a facet $n\cdot x=h$ with $h>0$, the supporting gradient gives $x_i=h/(3n_i)$ and all $n_i>0$. Membership of this point is tested against every facet. These cases exhaust the boundary, and a positive product maximizer cannot lie in the solid's interior.

The independent verifier needs no optimization. For each of the 3,290 strict passes it checks a rational point against the original physical facet planes and evaluates its product. For each of the 377 detections it checks a rational positive plane against every original physical vertex. At the two threshold equalities it also checks the maximizing contact point. The package includes the full atlas and the earlier three-quarter proof.

~~~console
python -B -S replay.py gomboc-chain-chart-atlas.zip certificates.json
python -B -S check_corner_product.py gomboc-chain-chart-atlas.zip
~~~
