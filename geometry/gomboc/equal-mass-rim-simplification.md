# Simplifying a polyhedral rim while keeping both volume and center of mass

Research directed by Taylor Bereiter. Mathematical development, construction and exact checks by OpenAI Codex. The construction descends from Tancredi Schettini Gherardini’s MIT-licensed polyhedron. December 3, 2026. Research note awaiting external mathematical review. [Original construction](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)

Starting from the verified 278-edge solid, we replace six consecutive corners along one face with two. The new solids have **270 edges, exactly the original volume and exactly the original volume centroid**. Throughout the certified interval they have one unstable corner and three stable faces. The qualifying edge-count upper bound remains 278. [270-edge coordinates and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-equal-mass-rim.zip) · [278-edge source](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

## Replacing a planar cap

Suppose a convex polygon has an edge \(AB\). Choose affine coordinates on its plane so that \(A=(0,0)\), \(B=(1,0)\), and the rest of the polygon lies above that edge. Let \(D\) be twice its area and write its area centroid as \((G/3,H/3)\). If it has more than three genuine corners, then \(0<H<D\).

To prove this strict inequality, let \(d\) be the greatest height. The triangle joining \(A,B\) to a highest point is a proper subset of the polygon, so \(d<D\). The width of horizontal sections is concave on \([0,d]\) and starts at one. Compare it with \(1-y/D\), the section width of a triangle of area \(D/2\) and height \(D\). The width difference is concave while the polygon exists, starts at zero, and can switch from positive to negative at most once. Above \(d\) it is negative. Since the two areas agree, the polygon has a strictly smaller vertical first moment. The comparison triangle has centroid height \(D/3\).

Every \(0<k<H\) gives a strictly convex quadrilateral \(A,X,Y,B\) with the same area and centroid. Its two movable corners have coordinates

\[
 h=\frac{D(H-k)}{D-k},\qquad
 X=\left(1-\frac{D}{H}+\frac{(G-1)h}{H},h\right),\qquad
 Y=\left(\frac{D}{H}+\frac{(G-2)k}{H},k\right).
\]

Cut the quadrilateral along \(AY\). The two triangles have twice-areas \(D-k\) and \(k\). Substitution in their area-weighted centroids gives horizontal and vertical first moments \(DG/6\) and \(DH/6\). The four absolute oriented triangle determinants for consecutive corners are \(k,h,D-k,D-h\), all positive in the clockwise order. These formulas also describe every strictly convex quadrilateral with those data in the given order, by solving its two triangle-centroid equations. They give rational corners whenever the polygon and \(k\) are rational. [Three-triangle deformation leading to the chart](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-triangular-wall-strips.zip)

For a solid, apply this operation to a subpolygon between a chord \(AB\) and a chain of face edges whose exterior triangles all meet at one apex \(v\). Changing the rim must retain supporting faces of the complete hull. When that condition holds and the only changed faces are the rim and triangles through \(v\), coning the boundary from \(v\) proves equality of the two volumes and first moments. The moving part of the rim has equal area and area centroid by construction. A pyramid of height \(h_0\), base area \(A_0\) and base centroid \(c\) has volume \(A_0h_0/3\) and volume centroid \((v+3c)/4\).

## The certified eight-edge reduction

Using the sorted vertex labels in the all-pairs checker for the original 278-edge solid, the rim chain is \(15,24,30,35,36,41,121,117\) on face 121. Its seven triangular neighbors share vertex 116. The endpoints of the chain serve as \(A,B\), and the first original intermediate corner sets the second planar basis vector. The new solids have 148 genuine vertices, 270 edges and 124 faces for every \(7/16\le k/H\le5/8\).

The two new corners move on separate straight lines, monotonically in their respective heights. Four combinations of their endpoint positions give a rectangular parameter region containing the entire path. Each signed tetrahedron determinant testing a supporting face, and each oriented triangle determinant testing cyclic order, is affine in each moving point separately. The verifier confirms consistent signs at all four combinations. It also matches the unchanged faces to the source, checks the area and centroid identities, and independently compares the two exact tetrahedral volume integrals and volume centroids at \(k/H=1/2\).

For each corner except the unique peak, one witness \(y\) gives \((x-g)\cdot(y-x)>0\) throughout that rectangle. The expression is concave in \(x\) and affine in \(y\), so the endpoint inequalities suffice. For the fixed peak the inequality is strictly reversed for every other corner. To check the stable faces, take a face with cyclically oriented normal \(n\) and edge \(i\to j\). The sign of \(n\cdot((x_i-g)\times(x_j-g))\) tests which side of that edge contains the perpendicular foot from the centroid. These signs have degree at most two in either moving point's linear parameter. The verifier bounds the necessary signs by the coefficients in the quadratic Bernstein basis on eight overlapping-endpoint subintervals. This proves that the same three faces are stable throughout. The midpoint also has two saddle edges in both independent exact equilibrium checks.

Extract the archive and run `python -B replay.py` with NumPy and SciPy installed. The midpoint hull and the interval verification use rational arithmetic. The certificate includes the upstream license.
