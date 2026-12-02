# Every remaining projective class contains a solid with less than half its volume in any tetrahedron

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Research note awaiting external mathematical review.

**Theorem.** Let $P$ be any full-dimensional convex three-polytope with a quadrilateral facet and at least six vertices. Some nonsingular projective image of $P$ has strictly less than half its volume in **every** inscribed tetrahedron. Such images can be taken arbitrarily close to a square pyramid. Every one of the 549 ten-corner, seventeen-edge layouts at the published cutoff has a quadrilateral facet, so the conclusion holds within the projective class of **every realization** of every one of these layouts. [Atlas and census cutoff](chain-chart-atlas.md) · [Proof, exact coordinates and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-projective-square-limit.zip)

A prize candidate must put less than $10/11$ of its volume into any tetrahedron, and less than $3/4$ into the tetrahedron cut off by a simple corner and its three incident edges. Consequently those two necessary conditions, even when tested on every tetrahedron, cannot exclude an entire projective class among the 549. The earlier 172-layout result supplied particular realizations with small tetrahedral fractions. Here the starting realization can always be prescribed. Projective transformation can change both these fractions and the uniform body's equilibria. [General tetrahedron bound](one-eleventh-outside.md) · [Simple-corner volume bound](simple-corner-three-quarters.md) · [172 earlier witnesses](chain19-geometry.md)

## A projective path to a square pyramid

Choose a quadrilateral facet $F$. On its plane use a nonsingular projective transformation sending its four corners, in boundary order, to $(0,0),(1,0),(1,1),(0,1)$. It can be chosen with strictly positive denominator on the whole quadrilateral. For an explicit construction, let the cyclic corners be $p_0,p_1,p_2,p_3$, and write $p_3=a p_0+b p_1+c p_2$ with $a+b+c=1$. Convexity in that order gives $a,c>0$ and $b<0$. Use affine barycentric coordinates $(u,v,w)$ on the plane relative to the first three corners. The two numerators and denominator

$$
\ell_1=-v/b+w/c,\qquad \ell_2=w/c,\qquad d=u/a-v/b+w/c
$$

give those four square corners. The denominator takes the positive values $1/a,-1/b,1/c,1$ at the four vertices. Its positivity holds throughout their convex hull.

Extend the three forms affinely into space and choose a fourth affine form $s$ zero on $F$ and strictly positive at all other corners. For $L>0$ define

$$T_L(x)=\frac{(\ell_1(x),\,\ell_2(x),\,L s(x))}{d(x)+L s(x)}.$$

The three planar forms are linearly independent on the facet plane, and $s$ supplies an independent fourth homogeneous coordinate. Thus $T_L$ is nonsingular. For all sufficiently large $L$, the denominator is positive on every corner and hence on $P$. The resulting convex polytope has the original face lattice. The four corners of $F$ form the fixed unit square at height zero; every other corner converges to $(0,0,1)$. The transformed polytopes converge to their square-pyramid limit, of positive volume $1/3$.

Any tetrahedron with at least two off-base corners has volume tending to zero, since at least two of its vertices converge to the same point. There are finitely many corner quadruples, so all their volume fractions are below one half for sufficiently large $L$. A tetrahedron using four base corners is flat. A tetrahedron using exactly three base corners and one off-base corner $q$ has exactly half the volume of the pyramid over the entire square with that same apex $q$, by equality of the two base-triangle areas. This five-vertex pyramid is a **proper subset** of the transformed $P$, since $P$ has additional extreme vertices. The difference in volume is strictly positive. Thus these tetrahedra also have strictly less than half the volume for finite $L$. Their fractions tend to one half as $L$ tends to infinity.

Finally, the maximum volume over four arbitrary points of a convex polytope is attained at four vertices. The signed determinant is affine in each point separately, and its absolute value cannot exceed the maximum over the vertices in that slot. Replacing one point at a time proves the assertion. This extends the strict bound to all inscribed tetrahedra. The limiting value one half is exact for the square pyramid; this argument does not compute the best possible fractions for an individual ten-vertex projective class.

## The same images can already be excluded by their equilibrium geometry

For at most ten vertices the large-$L$ examples eventually have at least two strictly unstable corners about the true uniform centroid in **every invertible affine image**. The explicit thickness theorem requires that, between any pair of parallel supporting planes a distance $W$ apart, a uniform mono-unstable body must have a vertex more than $W/21{,}600{,}000{,}000$ from both planes. [Explicit two-layer theorem and arithmetic certificates](explicit-two-layer-gap.md)

Use the bottom plane of the square and the parallel upper support. Write $z_{\min},z_{\max}$ for the least and greatest heights of the off-base corners. All of them converge to one, while the base vertices stay at zero. Every vertex is therefore within the fraction $(z_{\max}-z_{\min})/z_{\max}$ of the total width from one of the two planes. This fraction tends to zero. Relative heights between parallel supporting planes are affine invariant, so the contradiction to the thickness bound persists under every affine change. This verifies failure of a single unstable equilibrium for sufficiently large $L$, even though the tetrahedral-volume fractions pass both candidate tests. The strict inequalities persist on an open neighborhood of each sufficiently large finite parameter in projective-coordinate space.

## Three exact finite examples

The 549 layouts with exactly one, two, three, four or five quadrilateral faces number 63, 122, 195, 68 and 101 respectively. From the frozen integer solids the three with the highest maximum tetrahedron fraction are layouts 319, 2 and 1. Each starts with over 96% of its volume in a single simple-corner tetrahedron. The checker uses four affine barycentric coordinates relative to the first three selected facet corners and the lowest-numbered nonfacet corner. It extends both planar numerators by zero at that fourth reference point, sets $d=1$ there, and takes $s$ as the fourth barycentric coordinate. Thus the data below specify each rational transformation completely.

| Layout | Ordered facet corners | $L$ | Original largest fraction | Transformed largest fraction |
|---:|---|---:|---:|---:|
| 319 | 1, 9, 7, 2 | 256 | $1716/1777$ | $6166291503064/15304100290869$ |
| 2 | 2, 9, 8, 3 | 256 | $47970/49721$ | $377197600608/972144504533$ |
| 1 | 1, 2, 5, 9 | 32 | $24100/25013$ | $8870472/22259599$ |

With $L=2^{50}$ all three images again have largest tetrahedron fraction below one half. Their upper-layer relative widths are respectively $147/1125899906842625$, $137/1125899906842625$ and $2912/42221246506600247$. Each is below the published thickness threshold. These are concrete instances where a projective image meets every tetrahedral-volume requirement yet fails the equilibrium test even after any affine deformation.

Extract the archive and run **python -B -S replay.py**. It rechecks the 549 face lists, ranks the 549 exact reference solids, verifies all original facet supports after each reported transformation, computes all 210 four-corner tetrahedron volumes per image, and checks the exact two-layer ratios. **python -B -S replay.py --full** also replays both the input atlas and the thickness theorem's certificates. [Download the proof and standard-library replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-projective-square-limit.zip)
