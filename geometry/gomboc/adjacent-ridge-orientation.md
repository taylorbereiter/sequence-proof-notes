# An orientation restriction when the resting face is next to the raised side

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Let $K$ be a convex polygon in the plane $z=0$. Lift both endpoints of one side equally to heights $\pm H$, for $H>0$, and take the convex hull with $K$. Give the solid uniform density. Suppose it has exactly one stable face, one unstable corner and no other equilibria, with both equilibria nondegenerate. The [equal-height theorem](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-stable-side-ridge-impossibility.zip) excludes resting on the face over the raised side itself. Here the proposed resting face is over an adjacent side.

Place the centroid at the origin and the stable face in the plane $x=r$, with $r>0$ and $x\le r$ throughout the body. Write $-L=\min x$. Orient the $y$-axis so that the corner shared by the stable and raised sides has $y>0$. If the unstable corner lies in $y\le0$, then

$$
\frac Lr\ \ge\ \frac{1+\sqrt{17}}{2}\ =\ 2.56155\ldots .
$$

Thus a shallower outline can only have its unstable corner on the raised endpoints' side of the perpendicular from the centroid to the resting face. In the archived 41-edge example this ratio is between 1.7418 and 1.7419, and the unique unstable corner of its mirror section has negative $y$. The projected volume centroid is independent of the common positive height because changing that height is a linear map fixing the mirror plane. No common height on this outline and raised edge can qualify. The solid at its recorded height has one stable face, two saddle edges and three unstable corners.

## Proof

Write $B=(r,b)$ for the shared planar endpoint, with $b>0$, and $A=(a,y)$ for the far endpoint of the raised side. Then $a<r$. Neither endpoint can be the unique unstable corner, since their lifts are exchanged by reflection. The mirror section of a qualifying solid has only the stable foot and the unstable corner as radial equilibria. Each boundary arc from the stable foot to that corner increases in radius. This follows by extending any radial supporting line to a radial supporting plane of the solid. Along the arc through $B$, the edge $B\to A$ must be nondecreasing at $B$. Consequently

$$
B\cdot(A-B)\ge0,\qquad y\ge b+\frac{r(r-a)}b\ge 2\sqrt{r(r-a)},\qquad |A|\ge 2r-a .
$$

The upper vertex above $A$ must have another vertex $w$ with a nonnegative radial dot product in the direction from that upper vertex to $w$. The upper vertex above $B$ cannot serve, because $A\cdot(B-A)=-B\cdot(A-B)-|A-B|^2<0$. Reflection makes this comparison still smaller for the lower vertex above $B$. The reflection of the upper vertex above $A$ also gives a negative comparison. Thus $w=(x_w,y_w,0)$ is planar and

$$
H^2\le A\cdot(w_{xy}-A).
$$

In fact $y_w>0$. For $a\ge0$, the horizontal gain $a(x_w-a)\le a(r-a)<y^2$. For $a<0$ it is at most $(-a)(L+a)\le L^2/4\le 9r^2/4<y^2$. Here $L\le3r$ follows by coning the volume from a leftmost vertex, since the mean $x$ in every such tetrahedron is at most $(3r-L)/4$. In both cases a nonpositive $y_w$ would violate the displayed shadow inequality.

Suppose the unstable corner has $y\le0$. The increasing section arc from $w$ to that corner crosses $y=0$, at radius at most $\max(L,r)$. The dot product inequality gives $|w_{xy}|>|A|\ge2r-a>r$. It follows that $L>r$, $|w_{xy}|\le L$, and $a>-L$. The last claim holds because $a=-L$ would give $|A|\ge2r+L$. By Cauchy's inequality,

$$
H^2\le |A|(L-|A|).
$$

The plane $z=H(x+L)/(a+L)$ supports the body. It contains the upper vertex above $A$ and a leftmost planar vertex. The upper vertex above $B$ lies below it because $r>a$. The centered ball of radius $r$ lies inside the solid, since the unique stable face realizes the minimum supporting-plane distance. The distance to this supporting plane gives

$$
H^2\ge r^2\frac{(L+a)^2}{L^2-r^2}.
$$

Put $l=L/r$ and $q=(L-|A|)/r>0$. We have $L+a\ge 2r+L-|A|=r(q+2)$. Combining the last two bounds yields $(l^2-1)q(l-q)\ge(q+2)^2$. After rearrangement and division by $q$, this requires

$$
l^3-l-4\ge l^2q+4/q\ge4l.
$$

Hence $(l+1)(l^2-l-4)\ge0$, giving the claimed threshold.

[Exact 41-edge coordinates, centroid, equilibrium checks and orientation test](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-adjacent-ridge-orientation.zip)
