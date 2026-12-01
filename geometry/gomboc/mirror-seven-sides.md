# A mirror section of a homogeneous mono-monostatic polyhedron has at least seven sides

Research directed by Taylor Bereiter (@taylorbereiter), with OpenAI Codex. December 2026. External mathematical review is pending.

**Theorem.** Let a full-dimensional homogeneous convex polyhedron have one stable and one unstable equilibrium about its volume centroid, with all equilibria nondegenerate. Suppose it has a plane of reflection. The section by that plane has at least seven true sides. If \(R,r\) are the largest and smallest distances of the polyhedron's boundary from its centroid, then \(R/r\le9\).

## The section and its two monotone arms

Put the centroid at \(O=0\) and call the mirror plane \(H\). Reflection fixes \(O\). The orthogonal projection of each point of the polyhedron is the midpoint between the point and its reflection, so the projection equals the convex polygon \(Q=P\cap H\). A radial support line of \(Q\) at a point \(q\) extends to the supporting plane of \(P\) perpendicular to \(q\). Thus every equilibrium of \(Q\) lifts to an equilibrium of \(P\).

The three-dimensional equilibrium index relation is \(S+U-H_{\rm saddle}=2\) for nondegenerate equilibria. Here \(S=U=1\), so there are no saddle equilibria. The nondegeneracy assumption excludes a lifted contact on the boundary of its exposed face. Indeed for an exposed face \(F\) through an equilibrium \(q\) on the mirror, \(q\in\operatorname{relint}F\) implies \(q\in\operatorname{relint}(F\cap H)\). The unique nearest and farthest points are fixed by reflection. The nearest lies in the interior of its supporting facet, whose intersection with \(H\) is a side, and the farthest is a vertex. Consequently \(Q\) has exactly one stable side and one unstable vertex, both nondegenerate. Its extreme radii are the same \(r,R\). This step uses the volume centroid of the solid as the reference point in its section.

Write the stable foot as \(rv\) and the unstable vertex as \(Ru\), with \(u,v\) unit vectors in \(H\). The distance along a line segment has strictly convex square. Splitting the stable side at its interior foot therefore gives two polygonal arms of strictly increasing radius from \(rv\) to \(Ru\). Their positive step counts \(j_1,j_2\) satisfy \(j_1+j_2=n+1\) for a section with \(n\) true sides. The first step of each arm is part of the split stable side. All subsequent steps are true sides.

## Opposition and the radius bound

Write \(h(w)=\max_{x\in P}w\cdot x\). For any direction \(w\), triangulate \(P\) into tetrahedra by coning from a vertex at height \(-h(-w)\) over triangulated facets away from it. The height of each tetrahedron centroid is at most \((3h(w)-h(-w))/4\). Their volume-weighted mean is zero, so \(h(-w)\le3h(w)\). The same support inequality holds in every direction of \(H\) for \(Q\). Hence \(-Q/3\subseteq Q\).

More generally suppose \(-Q/s\subseteq Q\). The boundary on the ray \(-u\) has radius at least \(R/s\). Start there and follow its increasing arm to \(Ru\). The endpoints are on opposite rays of the line through \(u\), so this arc meets the line through \(v\). If the lines coincide, an endpoint already lies there. At the positive \(v\)-ray the boundary radius is \(r\). At the negative \(v\)-ray it is at most \(h_Q(-v)\le s h_Q(v)=sr\). The radius never decreases along the chosen arc, so \(R/s\le sr\). Thus \(K=R/r\le s^2\). In our application \(s=3\).

There is also a depth bound in true sides. Take a vertex \(W\) maximizing \(-u\cdot W\), so \(-u\cdot W\ge R/3\). Let \(p\) be its number of true-side steps up its arm to \(Ru\), and let \(\theta\in(\pi/2,\pi]\) be the angle between \(W\) and \(u\). A step \(x\to y\) of nondecreasing radius satisfies \(x\cdot (y-x)\ge0\), hence \(|x|/|y|\le\cos\gamma\) for its unsigned angle \(\gamma<\pi/2\). This holds for a partial step as well. The sum of the step angles is at least \(\theta\). Jensen's inequality for \(\log\cos\) yields

\[
\frac{-u\cdot W}{R}\le(-\cos\theta)\cos^p(\theta/p)
\le\cos^{p+1}\!\left(\frac{\pi}{p+1}\right).
\]

For \(p=1\) the angular separation is impossible. For \(p\ge2\) the maximizing angle is \(p\pi/(p+1)\), by differentiating the log of the middle expression, with endpoint values interpreted by continuity. For \(p=2,3\) the maximum is respectively \(1/8,1/4\), below \(1/3\). Therefore \(p\ge4\), and at least one arm has at least five steps.

## Two overlapping half-turns

Choose the arm with greater *angular turn*, and traverse it in increasing polar angle from \(0\) at \(rv\) to \(A=2\pi-\alpha\) at \(Ru\), where \(\alpha\le\pi\) is the other arm's turn. Put \(D=A-\pi=\pi-\alpha\). The intervals \(I=[0,\pi]\) and \(J=[D,A]\) each cover a turn of \(\pi\). On \(I\) the radial gain factor is at most three because the end radius on \(-v\) is at most \(3r\). On \(J\) the gain factor is at most three because its initial radius on \(-u\) is at least \(R/3\).

Count only the pieces of steps having positive angular length in an interval. For \(l\) pieces with angles \(x_i\), the step inequality gives \(\prod_i\cos x_i\ge1/3\). A half-turn needs at least five pieces. For \(l\le2\) its turn is too large. For \(l=3,4\), Jensen bounds the product by \(\cos^l(\pi/l)\), which is \(1/8\) and \(1/4\) respectively.

For a half-turn with exactly five pieces, each piece has angular length strictly between \(\pi/10\) and \(3\pi/10\). Indeed, if one angle is \(x\), the product is at most

\[
f(x)=\cos x\,\cos^4((\pi-x)/4).
\]

Its log derivative is \(\tan((\pi-x)/4)-\tan x\), so \(f\) increases to \(x=\pi/5\) and then decreases. Both \(f(\pi/10)\) and \(f(3\pi/10)\) are strictly below \(1/3\). For rational checks, use \(\pi>157/50\) and \(\cos t\le 1-t^2/2+t^4/24\), whose right side decreases on \([0,1]\). At \(t=\pi/10,9\pi/40,3\pi/10,7\pi/40\) the respective upper bounds are \(24/25,153/200,3/5,43/50\). Both \((24/25)(153/200)^4\) and \((3/5)(43/50)^4\) are below \(1/3\).

The longer-turn arm must contain at least five steps. A section with at most four sides has only \(n+1\le5\) steps in total and each arm needs at least one. For five sides, the only remaining pair of counts is \((1,5)\) with one step on the shorter-turn arm. Thus \(\alpha<\pi/2\), so \(D>\pi/2\). Both half-turns would need all five pieces on the long arm, which would place \(D\) strictly inside its first step. That step has angle below \(\pi/2\), a contradiction.

For six sides there are two possible pairs, listed in shorter-turn, longer-turn order.

- **Two and five.** The two-step arm gains at most \(K\le9\). Jensen gives \(\alpha\le2\arccos(K^{-1/2})\le 2\arccos(1/3)<4\pi/5\), since \(\cos(2\pi/5)=(\sqrt5-1)/4<1/3\). Hence \(D>\pi/5\). Both \(I\) and \(J\) must meet all five steps in positive lengths. Thus \(D\) is strictly inside the first step, and \(\pi\) is strictly inside the last step. The first pieces of \(I\) and \(J\) differ in angle by exactly \(D\). Their lengths both belong to the open interval \((\pi/10,3\pi/10)\), of width \(\pi/5\). This is impossible.
- **One and six.** Now \(D>\pi/2\). The first and last steps each turn by strictly less than \(\pi/2\). As a result \(J\) entirely misses the first step and \(I\) entirely misses the last step. Each half-turn therefore has exactly five positive pieces. In particular \(I\) includes both of the first two steps in full, with angles \(a_1,a_2<3\pi/10\). Since \(J\) must include a positive piece of step two, its first angle is \(a_1+a_2-D>\pi/10\). These bounds give \(D<\pi/2\), a contradiction.

When a half-turn endpoint lands on a step boundary, an adjacent piece of zero length cannot count toward the required five. In the two cases above the strict counts force the relevant endpoints strictly inside their specified steps. If \(\alpha=\pi\), the two full arms are themselves half-turns with gains at most three, requiring at least five steps each. This also excludes a collinear exception. The conclusion follows.
