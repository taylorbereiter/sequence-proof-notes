# Moving both high-valence corners of a 274-edge near miss

Research directed by Taylor Bereiter. Mathematical development and internal exact computation by OpenAI Codex, 3 December 2026. The source solid descends from Tancredi Schettini Gherardini's construction. Its license and source history are included. External mathematical review is pending.

**Theorem.** The specified uniform solid has 274 edges, two stable faces, one saddle edge, and one unstable corner. Its two corners of highest degree are neighbors with 15 and 13 incident faces. They lie on one twelve-sided face. Move both anywhere in that face's plane, leave the other 148 corners fixed, and retain the original faces and incidences. The other 25 faces that meet either moving corner are triangles and may all change. Apply any invertible affine transformation whose largest and smallest singular values have ratio at most √(41/39), about 1.0253. Every resulting uniform solid still has at least two strictly stable faces. All five independent parameters of the affine metric, modulo scale, may vary simultaneously with the four corner coordinates.

The ratio compares the greatest and least stretches of unit line segments under the same affine transformation. Overall scale, rotations, reflections and translations are unrestricted. A distinct example below removes 29 edges by allowing the incidence pattern to change, while keeping the center of mass within one quadrillionth of the original outer radius. It has 19 stable faces.

### All allowable corner positions

The two moving corners are 111 and 139 on face 55. Use their original difference and the difference from corner 111 to corner 126 as a basis in that plane. On each moving corner's two coordinates, every unchanged supporting wall supplies a linear inequality. A triangle that uses just one moving corner supplies additional linear inequalities by testing its oriented plane against unchanged corners. The verifier reconstructs these necessary inequalities and checks enclosures formed by four and six sides, respectively. Their normals positively span the plane. All vertices of each enclosure come from actual line intersections; a check against the larger set of necessary inequalities confirms containment. Additional inequalities from a triangle involving both moving corners, the position of the other moving corner relative to a moving triangle, and affected cyclic turns on the twelve-sided wall are bilinear. A strict violation lets the verifier discard a parameter box.

### The moving physical center

The checker triangulates the boundary and uses signed tetrahedra with an arbitrary fixed origin. A tetrahedron with oriented corner vectors x,y,z from that origin contributes det(x,y,z) to six times the uniform volume and det(x,y,z)(x+y+z) to 24 times the first moment. Only two original vertices move, so six times the volume has degree at most two in their displacements, with at most one factor from each moving vertex in a determinant. The first moment has degree at most three. The code constructs the coefficients directly by multilinearity and subtracts the original centroid multiplied by the changed mass. This gives a polynomial enclosure of the true center after multiplication by the positive new mass.

### A resting face after a general affine map

Let g be the changed uniform centroid and let the linear part of the subsequent affine map be L. In original coordinates the Euclidean metric of the image is LᵀL. Scale its inverse to a matrix N with extreme eigenvalues symmetric about one. The allowed singular-value ratio gives ‖N−I‖≤η=1/40 in operator norm. On a face with outward normal n and an oriented edge from u to v, set e=v−u, h=n·(u−g)>0, and W=n·[(u−g)×e]. The perpendicular foot in the transformed space pulls back to g+hNn/(n·Nn). Its strict inner-side test is therefore equivalent to

$$ (n\cdot Nn) W - h (e\times n)\cdot Nn>0. $$

The vector e×n is perpendicular to n. Also n·Nn≥(1−η)|n|² and |(e×n)·Nn|≤η|e||n|². Thus a sufficient test for every allowed affine metric at once is

$$ (1-\eta) W > \eta\, h\, |e| . $$

The checker evaluates this inequality on every edge needed to certify two separate faces. Boxes are bisected until a necessary incidence inequality fails or two complete sets of strict face tests pass. Of 159 terminal boxes, 50 violate an individual movement inequality, 35 violate a joint inequality, and the remaining 74 certify two stable faces. Cell boundaries are included. The proof uses integer interval arithmetic rounded outward at scale 2¹¹⁰.

### Two controls

The first test moves both corners by explicit rational vectors and applies a diagonal map with stretches 1003/1000, 1, and 999/1000. The resulting 274-edge solid has 45 stable positions, 86 saddles and 43 unstable positions. An independent integration about a different interior point confirms the volume and first-moment polynomials at that placement.

The second test takes the convex hull after replacing those same two corners by two more distant points in the plane of face 55. Verification in both directions identifies that hull exactly. The resulting solid has 134 vertices, 245 edges, 113 faces, 19 stable faces, 20 saddles and three unstable corners. Exact arithmetic establishes that the distance between the old and new uniform centroids is less than 10⁻¹⁵ times the old maximum vertex radius about its centroid. The old face incidence changes. This example shows how closely the physical center can be retained even when the number of equilibria changes substantially. The verified qualifying upper bound remains 278 edges.

Extract the archive and run `python -B -S replay.py` with Python 3.10 or later. Only the standard library is required. [Proof, exact input and controls](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-high-valence-corners.zip) · [Source 274-edge near miss](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/face-clearance-at-274.md)

For each of three fixed shapes, the original 274-edge solid, a moved 274-edge control and the 245-edge changed-incidence example, complete metric subdivisions also exclude every invertible affine map. [Three fixed-shape affine certificates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-high-valence-corner-affine-orbits.zip)
