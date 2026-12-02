# Two corners can move while every affine image still has two unstable tips

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

On the published layout-0 specimen, fix eight corners. Move original atlas corner 4 through its entire allowed interval and independently move original corner 0 within the three-dimensional tetrahedron specified below. **Every combination is a genuine seventeen-edge solid. Every invertible affine image of every resulting solid has at least two strictly unstable corners at its uniform volume centroid.** The permitted region for the second corner is small and explicit. The rest of that corner's admissible region and other realizations of the layout remain open. [Independent proof and exact data](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-affine-opposite-tip.zip)

Use the chain's labels \(x_0,\ldots,x_9\). Here \(x_0\) is original corner 4, and \(x_1\) is original corner 0. The first moves along the line fixed by two original polygon planes, determined by the triples \((2,6,8)\) and \((4,7,8)\). Its volume-ratio coordinate takes every value \(0<t<1/3\). At \(t=1/3\), the points \(9,2,0\) become collinear. This boundary of the original layout is independent of the position of \(x_1\). [Proof for the first moving corner and all affine transformations](affine-fiber-layout-zero.md)

For the other corner let \(x_1^*\) be its published position. Its three neighbors \(x_3,x_5,x_9\) stay fixed. Set

\[
x_1=x_1^*+a(x_3-x_1^*)+b(x_5-x_1^*)+c(x_9-x_1^*).
\]

Take \((a,b,c)\) in the **closed** convex hull of \((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\), divided by 4,096. In particular every displacement with \(|a|+|b|+|c|\le1/4096\) is allowed. The three directions are linearly independent because the original cell \((1,3,5,9)\) has positive volume. These bounds are relative to the three actual edges and persist under affine changes of coordinates.

## Certifying a solid four-parameter family

For a prescribed cyclic triangle of a physical facet and an outside vertex, the oriented determinant is affine in \(t\) and separately affine in \((a,b,c)\). The determinant includes each of the two moving vertices at most once. The checker verifies support signs on all eight combinations of the four displacement vertices and two \(t\)-endpoints. The weak signs there and a strict sign at one endpoint of every displacement-vertex interval imply all required strict signs for every \(0<t<1/3\), including on the boundary of the displacement tetrahedron. Facet coplanarities also hold identically.

Use the positive weighted sums of uphill and distance-order comparisons previously certified on this layout. They exclude all possible combinations of a spanning tree of uphill steps, its farthest corner and its second-farthest corner. In a homogeneous solid, the volume times its centroid is the sum of the signed first moments of its tetrahedra. Relative to the new variables, only the two terminal tetrahedra change. The volume of the one on \(x_1\) is multiplied by \(1-a-b-c\). The last cell at \(x_0\) has volume proportional to \(t\). Each comparison matrix after multiplying by the positive total-volume denominator is a polynomial of degree at most three in \(t\) and total degree at most three in \((a,b,c)\). This also follows by expanding the products of the volume, the first moment and affine corner positions.

Expand each negative weighted sum in cubic Bernstein bases on the ratio interval and the displacement tetrahedron. Their basis functions are nonnegative and sum to one. Each certificate has four interval coefficients and twenty tetrahedral coefficients, giving eighty symmetric matrices. If all are positive definite, its weighted contradiction holds for every positive definite physical metric over the full parameter product.

Of the previous 667 certificates, 664 already give strictly positive matrices throughout this test. Their 53,120 strict matrix checks suffice for all 4,466 physical spanning trees and all 80,388 rooted-tree and runner-up choices. Two programs reconstruct the tetrahedral coefficients differently. The first polarizes a homogeneous cubic. The second recovers the four vertex controls from the corners of the parameter tetrahedron, twelve edge controls from its trisection points and four face controls from the face barycenters. The second also integrates the true centroid using a different subdivision of the physical solid and independently enumerates graph coverage.

After extracting the archive, run:

~~~console
python -B -S affine-fiber-pocket-recheck.py gomboc-chain19-geometry.zip affine-fiber-0-full.json 4096
~~~

The checker uses only the Python standard library. This is a quantitative region within the previously known qualitative neighborhood of the nine-corner core. The minimum edge count remains open.
