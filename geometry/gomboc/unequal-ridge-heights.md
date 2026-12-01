# Which end of an unequal ridge would have to be taller?

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Choose one side of a convex polygon in the plane $z=0$ and two positive heights $h_-,h_+$. Lift one endpoint to heights $\pm h_-$ and the other to heights $\pm h_+$, leaving every other corner in the plane. Take the convex hull with uniform volume density. Suppose the face over the chosen side is the unique stable face and the body has exactly one unstable corner and no other equilibria, all nondegenerate.

Drop the perpendicular from the volume centroid to the chosen side in the mirror plane. **The taller endpoint must be on the same side of this perpendicular as the unstable corner.** In particular, the corner cannot lie on the perpendicular, and equal heights are impossible. There are quantitative tests on the shorter endpoint as well.

Take the centroid as the origin and the chosen face in $x=r>0$. Its endpoints have planar coordinates $(r,y_-)$ and $(r,y_+)$, with $y_-<0<y_+$. Put $-L=\min x$, let $H$ and $h$ be the larger and smaller heights, and write $y_s,y_t$ for the transverse coordinates of the shorter and taller endpoints. Then $r<L\le3r$ and

$$
H^2\ge r^2\frac{L+r}{L-r}.
$$

Some unraised corner on the same transverse side as the unstable corner must have $|y|>2H$. At least one of the following conditions must also hold:

$$
\frac hH<\frac{L-r}{2r},\qquad
h(H-h)\ge |y_s|(|y_s|+|y_t|).
$$

## Proof

Reflection fixes the unique unstable corner, so it is an unraised corner in the mirror plane. A radial supporting line of the section extends to a supporting plane of the solid. Thus the only planar radial equilibria are the stable foot and the unstable corner, and both boundary arcs joining them increase in radius toward the corner. On a polygonal edge the squared distance is a strictly convex quadratic. A reversal on either arc would give another planar radial equilibrium.

The distance from the centroid to every supporting plane is at least $r$. Indeed the largest centered inscribed ball touches a stable face, which by assumption must be the chosen face. All of the solid lies below the plane $z=H(x+L)/(r+L)$ because that inequality holds at every generating vertex. The plane contains the taller upper endpoint and a leftmost planar vertex. Comparing its distance to $r$ gives $L>r$ and the stated lower bound on $H$. Coning from a leftmost vertex, each tetrahedral centroid has $x\le(3r-L)/4$, so the uniform centroid condition yields $L\le3r$.

At an upper endpoint $v=(r,y_i,h_i)$ which is not strictly unstable, some other vertex $w$ satisfies $v\cdot(w-v)\ge0$. For the taller endpoint no other raised vertex can do this. At the other endpoint its horizontal contribution is $y_i(y_j-y_i)<0$ and its vertical contribution is nonpositive. At its own reflection the vertical contribution is strictly negative. A witnessing planar corner $(x,y,0)$ therefore satisfies

$$
h_i^2\le r(x-r)+y_i(y-y_i)\le r(x-r)+y^2/4.
$$

Here $x<r$, and $y$ has the same sign as $y_i$. In particular $|y|>2h_i$. If the unstable corner has $y$ of the other sign, or $y=0$, the increasing arc from the witness to that corner meets the line $y=0$. Every point on this line in the section has radius at most $L$. Hence $x^2+y^2\le L^2$, giving

$$
h_i^2\le r(x-r)+(L^2-x^2)/4 < (L^2-r^2)/4.
$$

The strict inequality follows from $(r-x)(3r-x)>0$. If $h_i=H$, combining this upper bound with the supporting-plane lower bound gives $L>3r$, a contradiction. This proves the orientation requirement, excludes equal heights, and locates the planar corner with $|y|>2H$.

For the shorter endpoint, the unstable corner is on the other transverse side. If a planar witness exists, the same upper bound divided by the lower bound on $H^2$ gives $h/H<(L-r)/(2r)$. Otherwise only the taller upper endpoint can witness, giving the second inequality by direct dot product. This proves the disjunction.

[Equal-height theorem and exact algebra checks](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-stable-side-ridge-impossibility.zip) · [Uniform-centroid 38-edge example](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-38-edge-mirror-ridge.zip)
