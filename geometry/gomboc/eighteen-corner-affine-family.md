# Moving eighteen corners of a 274-edge polyhedron under every affine transformation

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2, 2026. Computational research note. External mathematical review is pending.

**Theorem.** Match the vertices of the two supplied rational polyhedra by their lists of incident facets. They share 132 vertices, and the other 18 pairs define 18 nonconstant line segments. Choose one point anywhere on each segment, independently, and take the convex hull together with the fixed vertices. Every such hull has 150 corners, 274 edges and 126 faces. Every nonsingular affine image of every such hull has at least two strictly stable faces or at least two strictly unstable corners at its uniform volume centroid.

The two endpoint polyhedra each have exactly two stable faces and one unstable corner in their original coordinates. One endpoint was obtained by adjusting the corners of the excess stable face and compensating elsewhere. The theorem rules out all 262,144 choices of old or new position for each moved corner, every intermediate choice, and every subsequent affine correction. It includes choices that change the identity of the closest face or farthest corner. Different corner directions and other 274-edge solids remain open. The verified upper bound remains 278 edges. [Earlier refit and equilibrium counts](https://github.com/taylorbereiter/sequence-proof-notes/blob/a52dc93a6c23dbe57098338e6820da343ea4065b/geometry/gomboc/marked-axis-274.md)

## Convexity over the whole family

An oriented determinant of four distinct corners is affine in each corner separately. Its value lies between its extreme values when each participating corner is at a segment endpoint. For each true face we check that its first three corners determine a supporting plane with the origin and all off-face corners strictly on its inner side. The remaining corners of the face lie on the plane. For every nontriangular face we also check its fixed original plane and that every directed boundary edge has all its other face vertices strictly on one side in that plane. Four affinely independent vertices stay fixed throughout. Every proposed edge belongs to precisely two of the resulting supporting faces, proving that these faces exhaust the hull. These tests use 45,657 exact sign or incidence checks in addition to the endpoint hull reconstructions.

## Following the true volume centroid

For any oriented tetrahedron with vertices x₀,…,x₃, write D for six times its signed volume and s for the sum of its vertices. Its volume, first-moment vector and second-moment matrix are D/6, Ds/24 and D(ssᵀ+Σxᵢxᵢᵀ)/120. First triangulate the boundary faces of the original solid and cone to the origin. Now move the 18 corners one at a time to their selected positions. When a vertex A goes to B, each triangle (A,u,v) oriented outwards sweeps a signed tetrahedron (A,B,u,v) of determinant det(B−A,u−A,v−A). These tetrahedra give the changes in each raw moment. Their boundary chains cancel on edges incident to A and on the fixed opposite edges, leaving exactly the change in boundary of the solid. The signs also cover inward motions. The computation keeps the common scalar in B−A as a single independent interval [0,1] when bounding each swept volume.

Integer interval arithmetic on a grid of 2⁻⁶⁵ bounds the centroid and the centered covariance matrix C simultaneously for every shape. For the supplied rational change of coordinates W, every absolute row sum of WCWᵀ−I is at most 89646208399851/2305843009213693952. This is less than 0.000039. The necessary adjacent covariance eigenvalue ratios of a qualifying affine image are at most 9. For any further affine map with linear part A, the covariance bound and the eigenvalue variational principle therefore bound adjacent eigenvalue ratios of G=AᵀA by 9.02. At trace one this gives λmin(G)>1/92, λmax(G)<0.892 and λmax(G)/λmin(G)<82. The proof of the necessary shape-independent covariance bounds is included in the archive. [Covariance theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/affine-spectral-covariance.md)

## The two edge graphs

In the W coordinates, let x be a centered corner and d the vector to a neighbor. A corner which is not strictly unstable has at least one outgoing edge satisfying xᵀGd ≥ 0. Along such an edge its squared radius increases by at least |d|²/92. If just one corner is strictly unstable, paths from every corner reach it. The same test on the centered polar uses J=adj(G), with minimum eigenvalue greater than 1/92². A strictly unstable polar corner gives a strictly stable physical face. The test uses the original solid's changing volume centroid as the polarity center.

For a triangular face, each coordinate of its uncentered polar corner is a ratio of determinants that are separately affine in its three corners. The denominator has constant nonzero sign at all eight endpoint choices and throughout the box. Consequently the ratio is between its endpoint extrema. Nontriangular face planes are fixed. Translation by the enclosed centroid c sends each uncentered polar point q to q/(1−q·c); the program verifies positivity of the denominator.

There is a more precise way to enclose the **direction** of an edge between neighboring polar vertices. Let the corresponding physical faces F and G meet at the edge ab. With X=W(a−c) and D=W(b−a), both transformed polar vertices pair to one with X and pair to zero with D. Their difference is a positive multiple of one orientation of X×D. Use the orientation that pairs negatively with a third corner of F, which lies strictly inside the half-space of G. The orientation is fixed by the boundary determinants since c and the origin lie strictly inside each solid and det(W)>0. This directional representative certifies the sign of the edge comparison. The lower bound on the squared polar edge length uses the actual difference of polar points.

The archive partitions all trace-one positive metrics inside the five-coordinate diagonal and off-diagonal bounding box. At each leaf either a necessary spectral condition fails, or some corner cannot reach any common root in the possible primal or polar ascent graph. Every possible arrow, including zero-derivative arrows, is allowed. Upper and lower bounds on possible squared radii also constrain the paths. The coefficient intervals for each geometric pairing are rounded outwards. At an individual metric box their six rounding and shape errors are multiplied by rigorous bounds for the six corresponding components of G or J. The matrix arithmetic in the final replay uses unbounded integers. These leaves cover the entire closed starting box.

| Certificate | Metric leaves |
|---|---:|
| Primal graph exclusion | 1,656 |
| Polar graph exclusion | 246 |
| Spectral exclusion | 450 |
| Total | 2,352 |

## Reproduction

The standalone archive has SHA-256 `b0b92bb55694cd499d0dd5862a33bcce6384209dda931e4be8ae574a77f1ac3f`. [Download the exact shape family and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-274-eighteen-corner-affine-family.zip)

From the extracted archive run `python -B multiwall-affine-family.py --replay multiwall-affine-certificate.json` with Python, NumPy and SciPy installed and assertions enabled. The replay reads integer half-spaces, tests the stored endpoint hull proposals using exact predicates, checks the whole product of positions, recomputes the moment enclosures, and traverses all 2,352 metric leaves. The certificate supplies the proposed rational W, all splits and the spectral test bases. Its acceptance requires no floating-point search. The two original half-space files permit independent checks of the endpoints.

The template and 278-edge construction descend from Tancredi Schettini Gherardini's example. Its upstream MIT license is included. [Original source and data](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)
