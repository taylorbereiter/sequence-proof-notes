# When a face forces two unstable corners

Research directed by Taylor Bereiter, with OpenAI Codex. December 2, 2026. Research note awaiting external mathematical review.

**On a convex polyhedron, suppose one face has all its vertices on a circle and the whole solid projects orthogonally into that face. Then at least two corners of that face are strictly unstable about every interior reference point.** The other faces and their number are unrestricted. In particular the result holds at the uniform volume centroid. Every triangle satisfies the circle condition.

There is a more local test that also applies when part of the solid overhangs the face. If a corner angle of a face is at most 90 degrees and the two edges bounding that angle both have interior dihedral angle at most 90 degrees, that corner is strictly unstable about every interior reference point. Thus on an acute or right triangular face with exactly one obtuse interior dihedral angle, **the corner opposite that edge must be the unique unstable corner of any qualifying realization**. Two disjoint triangles of this kind are impossible. These tests constrain the geometry of a proposed layout. The number of surviving combinatorial layouts must be counted separately.

## Two corners in a polygon inscribed in a circle

Let the circle have center zero and radius $R$. Let $c$ be an interior point of the convex polygon. A rim edge whose line receives the perpendicular projection of $c$ strictly between its endpoints has strictly negative outgoing radial derivatives at both endpoints along that edge. We show that two distinct edges have this property. If $c=0$, every edge does.

First suppose all consecutive angular gaps at the circle center are smaller than $\pi$. Select the two arcs containing the directions $c$ and $-c$, choosing either incident arc in an endpoint tie. They are distinct. For either chord let $\phi$ be half its arc angle. Its tangent direction is perpendicular to the radius through its midpoint. Relative to that midpoint, the displacement of the foot along the chord is at most $|c|\sin\phi<R\sin\phi$, the half-length. Both chords have interior feet.

If one angular gap is at least $\pi$, all vertices lie on the complementary arc of length at most $\pi$. Projection onto the chord joining its extremes is strictly between the endpoints for every interior point of the polygon. Indeed the scalar coordinate parallel to that chord increases strictly along the complementary arc. The direction of $c$ lies strictly between the extreme directions of that arc, since $c$ is interior. A chord of the complementary arc containing this direction therefore supplies the second interior foot by the same half-length argument. This also covers a diameter as the first chord.

Removing the two selected edges leaves two disjoint nonempty paths, allowing isolated vertices. On each path choose a corner $w$ maximizing $|w-c|$. Along any remaining incident edge to $v$,

$$2(w-c)\cdot(v-w)=|v-c|^2-|w-c|^2-|v-w|^2<0.$$

The removed edges also have negative derivatives at both endpoints. Thus each chosen corner has strictly negative derivatives along both of its incident rim edges. Every other displacement into the polygon at that corner is a nonnegative combination of these two directions, so $(w-c)\cdot(y-w)<0$ for every $y$ in the polygon different from $w$.

## Lifting the result to any convex roof

Put the face in $z=0$, with the solid in $z\ge0$. Under the projection hypothesis an interior reference point $(c,h)$ has $h>0$ and $c$ in the polygon interior. For another point $(y,z)$ of the solid the comparison at a chosen corner is $(w-c)\cdot(y-w)-hz$. This is strictly negative unless $(y,z)=(w,0)$. Both corners are therefore strictly unstable in three dimensions.

The projection hypothesis can be tested at the boundary edges of the face. In a section perpendicular to an edge, the neighboring supporting half-plane forces every point of the solid to project to the inward side of that edge when the interior dihedral angle is at most 90 degrees. For an obtuse dihedral angle, points on the adjacent face sufficiently near the middle of the edge project outside. Intersecting the inward half-planes gives the polygon. Thus every cyclic face of a polyhedron with a single unstable vertex must border an obtuse interior dihedral angle.

For the local test use only the two inward half-planes at the chosen corner. The tangent cone of the solid there lies in the product of their planar wedge and the nonnegative vertical half-line. If the wedge angle is at most 90 degrees, any two directions in this product have nonnegative dot product. The direction toward an interior reference point has positive height and a horizontal projection strictly inside the wedge. Its dot product with any nonzero direction in the product is strictly positive. This proves the local assertion, including right angles. In a computation using outward facet normals $n_f,n_g$, an obtuse interior dihedral is equivalent to $n_f\cdot n_g>0$. The corner-angle test is the sign of the dot product of the two actual edge vectors leaving the corner.

## A cyclic pyramid may overhang its base

**For a uniform pyramid with all rim vertices on a circle and all consecutive angular gaps at most 90 degrees, at least two vertices are strictly unstable at every positive height and every horizontal apex position.** This allows the area centroid of the base to differ from the circle center. It supplies an additional test for constructions seeking a single unstable corner. Pyramids were already excluded from the prize class. [Earlier pyramid dichotomy](pyramids.pdf) · [Earlier result for centered cyclic bases and sharp regular counts](cyclic-pyramid-bases.md)

Write $g$ for the area centroid of the base. The polygon contains the concentric disk of radius $r=R/\sqrt2$. Its area is at least $\pi r^2$. In any unit direction, the positive first moment of the annulus between $r$ and $R$ is $2(R^3-r^3)/3$, by polar integration. Subtracting the centered disk gives

$$ |g|/R \le \frac{4}{3\pi}\left(1-\frac1{2\sqrt2}\right)<\frac8{27}. $$

For apex $(p,H)$ the volume centroid is $(c,H/4)$ with $c=(3g+p)/4$. At a basal corner $w$ with $w\cdot c\le0$, the comparison toward the apex is

$$5w\cdot c-R^2-4|c|^2-3(w-c)\cdot g-H^2/4.$$

With $d=8/27$, completing the square in $|c|/R$ bounds the expression above by $R^2(-1+3d+9d^2/16)=-5R^2/81$. A farthest rim corner from $c$ has $w\cdot c\le0$, as zero is inside the polygon. It is strictly unstable. This suffices when the apex is also strictly unstable.

Otherwise the apex has a nonnegative comparison toward some basal corner $u$, so $(p-g)\cdot(u-p)\ge H^2>0$. This implies $|p-g|<|u-g|\le R+|g|$, hence $|c|\le |g|+|p-g|/4<67R/108<R$. If $c=0$, all rim corners are strictly unstable. Otherwise take the two corners bracketing the direction $-c$, choosing either incident arc in an endpoint tie. Both satisfy $w\cdot c\le0$. Their shared chord has an interior foot by the half-length argument. From either corner, the next step around the rim away from $-c$ increases angular distance from that pole to at most $\pi$, because the two consecutive gaps sum to at most $\pi$. That step cannot increase distance from $c$, and hence has strictly negative derivative. Both corners are strictly unstable.

The exact examples exercise an asymmetric base, a base with its circle center outside the polygon, a nonpyramidal roof, and distant overhanging apices. Run `python -B -S check_cyclic_face_overhang.py` with assertions enabled. [Rational examples and checker](check_cyclic_face_overhang.py)
