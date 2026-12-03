# An equal-volume cone for a solid standing on its stable face

Research directed by Taylor Bereiter. Proof development, independent mathematical checks and exact computation with OpenAI Codex. December 3, 2026. Preprint awaiting external mathematical review.

**Every qualifying uniform 17-edge polyhedron, standing on its stable face, would share more than \(2744/3375\), or 81.30%, of its volume with a solid cone of the same volume and height.** One can choose any point at the maximum height as the cone apex. Its base lies in the plane of the resting face. The cone can extend outside the polyhedron. The result gives an additional geometric test of hypothetical 17-edge specimens. The minimum edge count remains open. [Stable-face height theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/55d726d293e200c8057b1e80d171dd4b1607dc27/geometry/gomboc/stable-face-support-width.md)

## Equal-volume cone in arbitrary dimension

Let \(K\) be a full-dimensional compact convex body in \(\mathbb R^d\), \(d\ge2\), of uniform density and volume \(V\). Choose parallel supporting planes at distance \(H\). Measure normalized height \(z\) from the base plane at zero up to one, and write \(\mu\) for the height of the volume centroid. Choose any point \(u\) of \(K\) at height one. There is a cone \(C\) with apex \(u\), base in the prescribed plane, and volume \(V\), such that

\[
 \frac{|K\cap C|}{V}\ \ge\
 \left(\frac{(d+1)(1-\mu)}{d}\right)^d. \tag{1}
\]

There is a refinement when the actual base support set has positive \((d-1)\)-volume \(A\). Write \(p=AH/(dV)\) for the fraction in the pyramid joining the base support set to \(u\), and put \(m=((d+1)\mu-1)/d\). For the very same cone,

\[
 \frac{|K\cap C|}{V}\ \ge\
 p+(1-p)\left(1-\frac{m}{1-p}\right)^d. \tag{2}
\]

The expression is interpreted as one for \(p=1\). One may also take \(p=0\), recovering (1). If \(b\) is the volume fraction in the pyramid joining the actual base to the centroid, then \(p=b/\mu\).

**Construction.** For \(0\le z<1\), cast the section of \(K\) at \(z\) from the apex \(u\) onto the base plane and denote its image by \(B(z)\). These sets increase by inclusion, since the segment from each point of a lower section to \(u\) lies in \(K\). Write \(a(z)=|B(z)|_{d-1}\). Section areas are \(a(z)(1-z)^{d-1}\), and \(a(z)\) is continuous on the interior. The continuous monotone function \(a\) takes its weighted average \(dV/H\) at some \(s\in(0,1)\), including the constant case. Indeed a nonconstant continuous function has average strictly between its endpoint limits, even if its upper limit is infinite. Use the cone with base \(B(s)\). At each height, either its section contains the section of \(K\) or the section of \(K\) contains its section. They agree at \(s\). By integration its fractional overlap with \(K\) consequently equals \(1-\operatorname{TV}(f,f_0)\), where \(f\) is the probability density of actual height, \(f_0(z)=d(1-z)^{d-1}\) is the cone height density, and total variation for densities is half the integral of their absolute difference.

**The height mixture.** The ratio \(R=f/f_0=Ha/(dV)\) is nondecreasing. Define \(dR\) on \([0,1)\) as its Stieltjes measure with initial atom \(R(0+)=p\). For a convex compact body the section areas at the base converge to its actual area there. This follows by compactness for the upper limit and by contracting the base toward the apex for the lower limit. With \(d\nu(c)=(1-c)^d\,dR(c)\), Tonelli's theorem gives

\[
 f(z)=\int_{[0,1)} \frac{f_0(z)\mathbf1_{\{z\ge c\}}}{(1-c)^d}\,d\nu(c).
\]

Integrating in \(z\) gives \(\nu([0,1))=1\), even if \(R\) is unbounded near the top. The integrand describes cone height conditioned to lie above \(c\). Its conditional mean is \(c+(1-c)/(d+1)\); hence \(\int c\,d\nu=m\). Its overlap with the original height law is \((1-c)^d\). Concavity of density overlap under mixing, followed by convexity of \(c\mapsto(1-c)^d\), gives (1). Separating the atom of mass \(p\) at zero and applying Jensen's inequality to the remainder gives (2). For \(0<p<1\) and \(m>0\) this is strictly stronger than (1). If \(p=1\), convexity and equality of the two volumes make \(K\) a cone already.

For the 17-edge class the published height bound is \(\mu<3/10\), so (1) exceeds \((14/15)^3\). The three depth-six face trees of that theorem have stronger height bounds. The table uses its exact parent labeling, in preorder omitting the root, and rounds the guaranteed percentages downward. [Four rooted face-tree bounds](https://github.com/taylorbereiter/sequence-proof-notes/blob/55d726d293e200c8057b1e80d171dd4b1607dc27/geometry/gomboc/stable-face-support-width.md)

| Face-tree parents | Centroid height fraction | Guaranteed common volume fraction |
| --- | --- | --- |
| \(0,1,2,3,4,5,5,0\) | \(<5/17\) | \(>(16/17)^3\), or 83.37% |
| \(0,1,2,3,4,5,4,0\) | \(<5/18\) | \(>(26/27)^3\), or 89.29% |
| \(0,1,2,3,4,5,0,7\) | \(<27/91\) | \(>(256/273)^3\), or 82.45% |

Knowing \(\mu\) and the area of the resting face supplies (2) for that specific body. At the limiting cone height \(\mu=1/(d+1)\), the mixture is supported at zero and the two bodies coincide.

## Comparison with the classical stability rate

Write \(\eta=(1-\mu)/\mu=d-\varepsilon\), orienting height from the nearer plane, so \(1\le\eta\le d\). The relative symmetric difference supplied by (1) is at most

\[
 2\left[1-\left(1-\frac{\varepsilon}{d(d+1-\varepsilon)}\right)^d\right]
 =\frac{2\varepsilon}{d+1}+O(\varepsilon^2). \tag{3}
\]

Groemer's Theorem 1 proves a bound of \(4\varepsilon/(d+1)\) when the maximum centroidal support ratio of the body is \(d-\varepsilon\). His proof constructs a cone with apex and base in the two extremal planes by matching the section through the centroid. Here (3) applies in the chosen direction and uses the equal-volume cone. At a direction of maximum ratio the leading coefficient in the displayed upper bound is half the coefficient in Groemer's theorem. [Groemer, *Stability theorems for two measures of symmetry*, Theorem 1](https://doi.org/10.1007/s004540010037)

The leading coefficient in (3) is optimal under the equal-volume and two-support-plane requirements. Take a double cone whose section scale on \([0,1]\) is \(T_c(z)=\min(z/c,(1-z)/(1-c))\) for \(0<c<1\). Its height density is \(dT_c(z)^{d-1}\) and its mean is \([1+(d-1)c]/(d+1)\). Every admissible equal-volume cone in the same oriented height interval, whatever its base, has density \(f_0\). The densities cross at \(z=c/(1+c)\), and their total variation is exactly \(1-(1+c)^{1-d}\). Any actual cone-body symmetric difference divided by \(V\) is at least twice this number, by projecting onto height. Our nested-section cone attains this lower bound on the example. As \(c\downarrow0\), \(\varepsilon=(d+1)(d-1)c/[1+(d-1)c]\), giving the coefficient \(2/(d+1)\). This optimality concerns the prescribed comparison cones; Groemer permits a more general comparison.

## A strict upper bound on centered asymmetry at every edge count

The centered asymmetry of a body is the maximum ratio of opposite supporting distances from its volume centroid over all directions, with the larger distance as numerator. Define \(N=10^{14}+2\). Every uniform convex three-polyhedron having one strictly stable face and one strictly unstable corner satisfies

\[
 \frac{1-\mu}{\mu}<3-\frac{4}{N^3+1} \tag{4}
\]

in every direction. Orient height either way. This separates the entire class from the classical upper limit of three by an explicit, very small amount. The prior separation theorem bounds Hausdorff distance from every cone relative to the cone's diameter and gives a removed-volume corollary for a polyhedron contained in a cone. Here the volume comparison applies even when both solids extend beyond one another. [Explicit cone-distance theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/1c44c1585bd6ccf6fa54c4170b8efa3157e92fe4/geometry/gomboc/explicit-cone-distance.md)

For the equal-volume \(K,C\) in (1), put \(e=1-|K\cap C|/V\) and \(t=e^{1/3}\). In a unit direction where \(K\) extends beyond \(C\) by a positive amount \(\delta\), the outer cap of \(K\) contains its homothetic copy about an extreme point with scale \(\delta/\operatorname{diam}K\). The copy lies outside the interior of \(C\). Its volume proves \(\delta\le t\,\operatorname{diam}K\). Interchanging the bodies gives the other one-sided bound. For \(t<1/2\), the width bounds imply \(\operatorname{diam}K\le\operatorname{diam}C/(1-2t)\), and the Hausdorff support formula gives \(d_H(K,C)\le t\,\operatorname{diam}C/(1-2t)\). The explicit cone-distance theorem gives \(t>1/N\). The same conclusion holds immediately for \(t\ge1/2\).

By (1) and \(1-(1-m)^3\le3m\), we also have \(e\le4\mu-1\). Therefore \(\mu>(1+N^{-3})/4\), which is equivalent to (4). The set of directions is compact and the support ratio continuous, so its maximum also satisfies the strict inequality.

## A gap requiring only one unstable corner at up to ten vertices

There is an absolute \(\delta_{10}>0\) such that the centered asymmetry of any uniform three-polyhedron with at most ten vertices and exactly one strictly unstable vertex is at most \(3-\delta_{10}\), irrespective of the number of stable faces. This second conclusion is qualitative. Its proof uses the established thickness bound in every direction for such polyhedra and the exclusion of every two-layer polyhedron with at most ten vertices from the one-unstable class. [Uniform thickness theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/eaa943ff936067c56576d9985431c68d3a869072/geometry/gomboc/explicit-two-layer-gap.md) · [Two-layer vertex theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/cc730341afd2d92b74a22f2f86b977c98c4c3f17/geometry/gomboc/prismatoid-eleven-corner-outline.md)

Suppose to the contrary that a sequence has asymmetry tending to three. Translate centroids to zero, rescale diameters to one, and rotate directions realizing that asymmetry onto a fixed vertical axis, with mean height tending to \(1/4\). For any direction let \(W\) be its width and \(R_Q\) the greatest distance from the projected centroid in its perpendicular outline. The thickness theorem gives \(W/R_Q>\gamma>0\) uniformly. Since the projection diameter is at most \(2R_Q\), \(1\le W^2+4R_Q^2\), and all widths are bounded below by \(1/\sqrt{1+4/\gamma^2}\). After passage to a subsequence, the vertex count and labeling are fixed and the bounded coordinates converge. The limiting convex hull has positive width in every direction and hence nonempty interior. Hausdorff continuity of the centroid and supporting heights makes its normalized centroid height exactly \(1/4\). Equality in (1) makes the limit a solid cone. Its base is necessarily a polygon and all its at most ten true vertices lie in the two endpoint planes.

For each original polyhedron choose an ascent tree toward its sole strictly unstable vertex. At every other vertex \(v\), some neighbor \(w\) satisfies \(v\cdot(w-v)\ge0\). Otherwise every edge derivative is strictly negative and \(v\) is strictly unstable. Along every chosen step the squared endpoint radius increases strictly, so a tree exists. Fix its labeled tree on a further subsequence. The limiting two-layer polyhedron has at least two strictly unstable vertices by the cited theorem (every polyhedron has a farthest vertex, which is strictly unstable). Choose such a limit vertex \(x\) unequal to the limiting root image, and start with a label converging to \(x\). Along its fixed path to the root, a first edge leaves the cluster of labels with limit \(x\). Its endpoint converges to \(y\ne x\), and the weak derivative passes to the limit as \(x\cdot(y-x)\ge0\). Strict instability of \(x\) requires the opposite strict sign toward every distinct point of the limit body: equality would make squared radius strictly increase along the segment. This contradiction completes the argument, including when some original labels coincide or cease to be extreme in the limit.

## Reproduce the checks

Run `python -B -S check_cone_overlap.py` after extraction. The checker integrates rational convex solids with piecewise affine rectangle sections, verifies continuum bounds with rational bracketing of the equal-volume crossing, and tests the mixture law, the sharp double-cone example and the constants. The geometric arguments above establish the universal conclusions. The four project prerequisite statements are included in `references/`; their pinned originals link to the full earlier proofs and, where applicable, computational certificates.

The 22,490-byte archive has SHA-256 326370314f8c128baa3a84c0dc8c1e3646339b92a19acab4c8cd2fb44fd93e5c. [Download the proof and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-equal-volume-cone-overlap.zip)
