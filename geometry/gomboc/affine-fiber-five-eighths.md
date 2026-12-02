# Two unstable corners throughout 63.73 percent of a tip's full movement region

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

Fix eight of the ten corners of the published seventeen-edge layout-0 specimen. Two opposite corners remain free. A new certificate covers five of eight equal-volume parts of the three-dimensional placement region for one corner. For every placement covered, the other corner may move along its entire allowed line, and the solid may undergo any invertible affine transformation. **Every resulting homogeneous solid has at least two strictly unstable corners.** Combining this result with an earlier overlapping region brings the covered fraction to **63.7312277 percent**. This fraction measures physical placement volume for these eight fixed corners. The minimum possible edge count remains open. [Exact data and two reconstructions](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-affine-five-eighths.zip)

## The five regions

In the published chain labels the first moving corner is 0, with terminal volume ratio $0<t<1/3$. The other is corner 1, with displacement coordinates $q=(a,b,c)$ along its original edges to fixed corners 3, 5 and 9. Its complete admissible region is the interior of a tetrahedron $K$. The two movements are independent. Three vertices of $K$ correspond to the moving tip merging with an existing corner. Write the four vertices in this order

$$
A=(-118650/54407,-7467254/2230687,-82899/54407),\quad
B=(0,0,1),\quad C=(0,1,0),\quad D=(1,0,0).
$$

The edge midpoints cut $K$ into four corner tetrahedra and a central octahedron. Each corner tetrahedron has one eighth of the total volume. The octahedron has one half. **The theorem covers the entire central octahedron and the corner tetrahedron at $A$, wherever the original physical layout is genuine.** The checker divides the octahedron into four tetrahedra around its diagonal joining the midpoints of $AB$ and $CD$. Interior interfaces are included. The boundary of $K$ consists of degenerate placements. [Coordinate derivation and full physical domain](affine-fiber-half-pocket.md)

## Proof

Any solid with a unique strictly unstable vertex admits a spanning tree of nondecreasing radial steps to its farthest vertex, with its second-farthest vertex adjacent to the farthest in that tree. Each tree, root and runner-up has a corresponding list of necessary homogeneous linear inequalities on the positive definite metric matrix. Their coefficients use the physical centroid, calculated afresh from the varying solid. Their matrix polynomials have degree at most three in $t$ and total degree at most three in $q$. [Derivation of the tree conditions](affine-fiber-layout-zero.md)

The proof takes nonnegative integer combinations of necessary inequalities and reverses the sign. If the resulting symmetric matrix is positive definite, its trace product with every positive definite metric is positive, contradicting the required comparisons. Bernstein interpolation on the interval and parameter tetrahedron expresses this matrix as a convex combination of 80 coefficient matrices.

First, 1,779 combinations are valid on the whole open pocket. Their 80 coefficient matrices are individually positive semidefinite and their sum is positive definite. Every Bernstein basis function is positive at an interior point of the product. The weighted matrix there is therefore positive definite, including along boundaries between the five smaller regions that lie inside the physical domain.

Each of the five regions also has a short list of additional combinations, respectively 98, 118, 74, 88 and 124. All 80 coefficient matrices of each additional combination are positive definite, so these local exclusions cover subdivision boundaries as well. Together the global and local combinations cover every one of the 80,388 root, runner-up and tree choices on each of the five regions. Two exact reconstructions verify 182,480 coefficient matrices apiece, one using polynomial polarization, the other using vertex, edge and face interpolation with an independent physical volume decomposition.

## Combining the two certificates

The previous result covers $K/2$, the closed tetrahedron obtained by halving the displacement from the reference position $q=0$. In $K$, the barycentric coordinates of that reference position at $B,C,D$ are respectively $123/650,\;61207/147225,\;32431/119743$. Write these as $b,c,d$. In the corner cell at $B$, the barycentric $B$ coordinate is at least $1/2$. A point $x/2$ with $x\in K$ belongs to that corner cell precisely when the $B$ coordinate of $x$ is at least $1-b$. This cuts a tetrahedron of volume $b^3$ times the full volume before the factor-of-two scaling. The same argument at $C,D$ gives the exact fraction covered by the union

$$
\frac{5+b^3+c^3+d^3}{8}
=\frac{29543806673551095806843}{46356876737965989000000}.
$$

The remaining placements in the three collision-corner sectors remain open. [Earlier certificate for the closed central half](affine-fiber-half-pocket.md)

The archive contains the two proofs and requires only the Python standard library. From the extracted directory, run

~~~console
python -B -S affine-fiber-five-check.py gomboc-chain19-geometry.zip affine-fiber-five-certificate.json
python -B -S affine-fiber-pocket-target-recheck.py gomboc-chain19-geometry.zip affine-fiber-0-full.json affine-fiber-pocket-target-prefix.json
~~~
