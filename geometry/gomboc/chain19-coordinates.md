# Volume coordinates for a common family of 172 seventeen-edge layouts

Research directed by Taylor Bereiter. Proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

Every convex realization of each of 172 labeled face layouts admits a common reconstruction, up to an invertible affine transformation. Its coordinates are six positive ratios of adjacent tetrahedron volumes and five real coefficients. The admissible parameter values form an open set. In particular, at every genuine realization all seven volume fractions can vary independently nearby, subject to their sum being one. The construction below also computes the full admissible interval when the last ratio varies alone. The minimum edge count remains open. [Earlier geometric partition proof](optimal-volume-templates.md) · [172 exact input solids and their face lists](chain19-geometry.md)

## Reconstruction

Number the corners as in the supplied layout-specific bindings. Build the following tetrahedra in order.

```text
1359   3569   5679   6789   4789   2489   0248
```

Fix the four corners of the first tetrahedron to any affine frame. Each new tetrahedron introduces a corner \(v\) across a shared triangle \(abc\) from a previously placed corner \(u\). Let \(s\) be the new tetrahedron volume divided by its predecessor's volume. Signed heights over the common triangle give

\[
v=\lambda_a a+\lambda_b b+\lambda_c c-su,\qquad
\lambda_a+\lambda_b+\lambda_c=1+s.
\]

Indeed, \((v+su)/(1+s)\) lies in the plane of the triangle. Suppose an original face through \(v\) already has at least three placed corners. These span its supporting plane \(L=0\), where \(L\) is an affine functional. In our orders every such face contains precisely one edge of the shared triangle. If that edge is \(ab\), then

\[
\lambda_c=s\,L(u)/L(c).
\]

The denominator is nonzero on every genuine realization because \(c\) is outside that physical face. The numerator can vanish. The checker reads the face lists and verifies that these constraints fix distinct coefficients and leave at least one coefficient undetermined at every step. With \(k\) coefficients fixed, choose \(2-k\) scalar values freely and obtain the last coefficient from the sum. Over six steps there are seven face equations, so exactly five free choices suffice. Across the 1,032 attachments on the 172 layouts, 106 have no newly determined face plane, 648 have one and 278 have two.

Every original face is planar by construction. As soon as three corners of a face have been placed, each subsequent member is constrained to its plane. The parameters must still pass the strict support and polygon convexity tests. At a genuine realization these tests have strict signs, every plane denominator is nonzero and the cell volumes are positive. They persist on an open neighborhood. Conversely any realization yields the ratios and free coefficients uniquely by reading off the tetrahedron volumes and the barycentric coordinates on each shared triangle. Fixing the same first tetrahedron then recovers the given realization exactly. The six ratios determine the seven normalized masses by taking successive products and dividing by their total. These operations and their inverse are continuous on positive masses.

For equilibrium computations the physical metric matters. After choosing a standard affine frame it is represented by a positive definite symmetric three-by-three matrix with five free entries after normalization by scale. The resulting sixteen variables describe shape and metric in this family. Their existence does not bound the cost of deciding the equilibrium inequalities over the full parameter domain.

## A complete interval for the final volume ratio

Fix a genuine set of coordinates and vary only the last ratio \(s\). All previous corners are fixed. In the last formula every forced coefficient is proportional to \(s\), every chosen free coefficient is constant and the remaining coefficient is affine in \(s\). Thus corner 0 moves on a straight line, affinely in \(s\).

For each physical face, use an ordered triple from the face and test it against every outside corner by a signed tetrahedron determinant. Use every cyclically ordered triple of that face against one fixed outside corner to require its strict polygon order as well. The required signs come from the genuine starting solid. They are the same for all realizations in this fiber: the labeled boundary has a consistent orientation fixed by the unchanged corners of a face away from corner 0 and a fixed corner outside that face. Each determinant is affine in \(s\), since only one corner moves. Required coplanarities hold identically by construction. Intersecting these strict linear inequalities with \(s>0\) gives the entire admissible open interval. The endpoints are rational or infinite for rational input. At a finite positive endpoint at least one strict requirement fails.

On the 172 published starting solids, 14 intervals are all of \((0,\infty)\). Another 143 start at zero and have a finite upper endpoint. The other 15 have two positive finite endpoints. These are geometric intervals for specific choices of the other parameters. The accompanying checker reconstructs the starting shapes, compares all mass ratios with independent determinants, checks the unit-frame reconstruction, and tests both sides of every finite positive endpoint.

Extract the archive and run `python -B -S chain19_coordinate_check.py --full`. It includes the coordinate library, checker and exact input package. [Download the standalone replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain19-coordinates.zip)
