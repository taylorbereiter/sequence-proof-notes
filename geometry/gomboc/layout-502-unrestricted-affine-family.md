# Two unstable corners throughout every affine image of a two-parameter family

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Fix the seven integer core corners specified below. Every compatible placement of the other three corners, followed by any invertible affine transformation, gives a homogeneous solid with at least two strictly unstable corners.** The conclusion also holds throughout an open neighborhood of those seven-corner cores after affine normalization. This gives an open family of excluded seventeen-edge polyhedra with layout 502. The extent of that neighborhood and the status of other realizations of layout 502 remain open. The proof places no condition on stable faces or on the distortion of the affine transformation.

## The whole parameter square

Use labels $2,4,5,6,7,8,9$ for the fixed core corners. In this order their integer coordinates are $(509,233,79)$, $(258,276,84)$, $(310,325,114)$, $(0,0,0)$, $(0,855,464)$, $(855,0,0)$ and $(378,126,0)$. The other corners, $0,1,3$, each move along a fixed line from their respective anchors $4,7,9$. The previous chart characterizes all three placements by two positive parameters $\alpha,u$. In this fixed core $0<\alpha<B=56\,244/37\,297$, $0<u<\infty$, $a=-13/6$ and $b=-150/13$. Divide the displacement of corner 0 by its maximum to get $A=\alpha/B$. Divide the corner-1 and corner-3 displacements by their respective maxima to get $z,y$. Eliminating $u$ from $s=1/(u-a)$ and $t=u/(1-bu)$ gives

$$0<A,z<1,\qquad y=\frac{25(1-z)}{25(1-z)+z}.$$

Every physical member occurs in this square. [Complete chart, support conditions and rational tests](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layout-502-realizations.md)

Treat the three normalized displacements as independent while forming polynomials. The cell decomposition consists of the five fixed core tetrahedra about the tip-to-tip diagonal and the three removed corner tetrahedra. Each moving tetrahedron has six-volume proportional to its own displacement. Let $V$ be total six-volume and $M$ the sum over all eight tetrahedra of six-volume times the sum of that tetrahedron's four corners. The uniform center is $g=M/(4V)$ on the physical square. [Earlier result for bounded affine distortion](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layout-502-core-family-exclusion.md)

## How an affine transformation enters

An invertible linear transformation $L$ induces a positive definite symmetric matrix $G=L^{\mathsf T}L$. Translation disappears after subtraction of the centroid. The sign of the radial derivative at corner $i$ toward $j$ in the transformed solid is the sign of the linear form

$$F_{ij}(G)=(4Vx_i-M)^{\mathsf T}G(x_j-x_i).$$

For either direction between a moving corner and its anchor, divide the edge by the strictly positive normalized displacement. This keeps its sign even arbitrarily close to a parameter endpoint. The six coefficients of $F_{ij}$ are polynomials of degree at most three in each independent coordinate $A,z,y$.

Convert these coefficients to tensor Bernstein form on the unit cube. Substitute the displayed formula for $y$, clearing the common positive denominator $(25-24z)^3$. Specifically, the product of degree-three basis functions $B_k^3(z)B_l^3(y)$ becomes

$$\frac{\binom3k\binom3l25^l}{\binom6{k+3-l}}B^6_{k+3-l}(z).$$

This leaves $4\times7=28$ coefficient matrices for each directed comparison. The program scales each common coefficient index by a positive number and each directed comparison by its own fixed positive number. A matrix is reconstructed by halving its three off-diagonal polynomial coefficients. An independent coordinate calculation checks 1,620 evaluations of these forms against actual tetrahedral centroids and edge vectors.

## Checking every candidate unstable corner

If a vertex is not strictly unstable, at least one incident edge has nonnegative radial derivative. If $j$ is the other endpoint, then its squared radius is strictly greater, because the squared edge length supplies a strictly positive term. With only one strictly unstable corner, selecting one such edge from each other corner produces a spanning tree directed toward that root. At the root, every comparison toward another vertex is strictly negative because the incident directions generate its tangent cone. The verifier uses the weaker nonpositive sign for these root comparisons.

For each of the 5,896 spanning trees and each of the ten possible roots, form its nine nonnegative parent comparisons and the nine nonnegative comparisons obtained by negating the root's outgoing forms. Each stored certificate selects a subset of these signed comparisons and nonnegative integer multipliers. At every one of the 28 Bernstein indices, the negative of their sum is positive definite. The checker tests its three leading principal minors with rational arithmetic. All Bernstein basis functions are nonnegative and sum to one, so the negative sum stays positive definite everywhere on the square. Its scalar product with $G$ is strictly positive. The presumed nonnegative comparisons give the opposite sign. Thus none of the covered rooted trees can occur.

The verifier enumerates the spanning trees directly from all nine-element subsets of the seventeen true edges. The 2,238 stored certificates cover all 58,960 rooted choices and require 62,664 exact positive-definiteness tests. One certificate can serve many choices that contain the same signed comparisons.

## Nearby cores

Normalize a nearby labeled pentagonal bipyramid by the affine frame $2,5,7,9$. The three directions, $a,b$, and the volume and moment coefficients depend continuously on its other nine coordinates near the specified fixture. At the fixture the fixed supporting plane through $6,8,7$ is reached by moving corner 0 exactly at $\alpha=B$. Its directed side test has a strictly positive intercept and strictly negative slope. These signs persist nearby and give a continuous positive ceiling $B'$ for $\alpha$. Every actual extension of such a core has $0<\alpha/B'<1$. The signs $a,b<0$ also persist. The normalized third displacement then equals $ab(1-z)/(ab(1-z)+z)$, with positive denominator on the entire closed interval.

The same eight-cell decomposition exists for every such geometric core. The Bernstein construction in the preceding proof now uses $ab$ at the occurrences of 25. All fixed positive rescalings from the fixture can be kept, and every matrix coefficient varies continuously. Positive definiteness is an open condition. Since there are only finitely many certificate matrices, all remain strictly definite on some common open neighborhood of the labeled core. It follows that all compatible choices of the three remaining corners and all invertible affine images in that neighborhood retain at least two strictly unstable corners. This gives a qualitative neighborhood without an explicit radius.

Extract the archive and run `python -B -S e17dual_502_all_affine_check.py` with assertions enabled. Verification uses standard Python and requires no optimization software.

The 113,155-byte archive has SHA-256 `2d39749f69525c600b132123b1dac458b0a1a71d9618d03cde95443a2e607b7d`. [All ten root covers and exact verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-502-unrestricted-affine-family.zip)
