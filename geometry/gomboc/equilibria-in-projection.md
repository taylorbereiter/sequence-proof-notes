# What every planar shadow tells us about a seventeen-edge candidate

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2, 2026. Research note awaiting external review.

**Every planar shadow of any uniform convex polyhedron with at most ten corners has at least two strictly unstable corners about the projected center of mass.** Here a shadow means an orthogonal projection. The reference point is the projection of the three-dimensional center of mass. Therefore any 17-edge prize candidate has at least two such corners in *every* view, even though it has exactly one unstable corner in space. This supplies a condition on every unrestricted search branch.

The planar proof uses only the polygon's vertex count, the inclusion of its reflection scaled by one third about the projected centroid, and the sharp comparison with its area centroid. Every projection of a uniform three-dimensional convex body meets the two centroid conditions. A shadow of a body with at most ten vertices has at most ten true corners. A farthest corner is always strictly unstable. The planar certificates exclude exactly one such corner for three through ten corners. The earlier edge and vertex bounds give ten vertices for any 17-edge prize candidate. [Planar theorem and exact certificates](prismatoid-eleven-corner-outline.md) · [Centroid transfer](prismatoid-ten-corner-outline.md) · [Seventeen-edge vertex theorem](small-face-seventeen.md)

## Every ascent tree must lose a step in every view

Place the volume centroid at zero. If a solid with at most ten vertices has a single strictly unstable vertex $a$, select at each other vertex $x$ any neighboring vertex $y$ with $x\cdot(y-x)\ge0$. Each step strictly increases the endpoint radius, and every vertex has a path to $a$. Write $n$ for any unit viewing direction and $\pi_n$ for perpendicular projection onto its orthogonal plane. At least one selected edge must satisfy

$$
(\pi_n x)\cdot\pi_n(y-x)<0,
\qquad\text{or equivalently}\qquad
(n\cdot x)(n\cdot(y-x))>x\cdot(y-x).
$$

Indeed, choose a strictly unstable shadow corner different from $\pi_n a$. At least one original vertex projects to it. Follow the selected path from that vertex to $a$ and take the first step that leaves its projected point. Strict planar instability makes the displayed projected dot product negative. This also covers views along edges, for which the first several vertices might project to the same point. The viewing directions satisfying the second strict inequality for the individual uphill edges must therefore cover the entire sphere. One missed viewing direction certifies an impossible tree. If the projected root is interior, at least two different edges must reverse, since the starting projected peak can be chosen in two different fibers.

For a numerical consequence, write $c=x\cdot(y-x)/(|x|\,|y-x|)$ for each such edge. All $c$ lie in $[0,1]$. With $N$ vertices the $N-1$ selected edges must satisfy

$$
\sum_{\text{edges}}\min\left\{\frac{1-c}{2},\;1-\sqrt{\frac{2c}{1+c}}\right\}\ \ge 1 .
$$

To see this, take the unit vectors $u=x/|x|$ and $v=(y-x)/|y-x|$. For $c<1$ write $s,t$ for the unit vectors in the directions $u+v$ and $u-v$. They are perpendicular. The reversal condition is

$$
(1+c)(n\cdot s)^2-(1-c)(n\cdot t)^2>2c .
$$

In particular the reversing directions occupy at most the fraction $1-\sqrt{2c/(1+c)}$ of the sphere. For the other bound let $\phi$ denote azimuth around $s$, with zero in direction $t$. For a uniformly chosen $n$, conditional on $\phi$, the variable $|n\cdot s|$ is uniform on $[0,1]$. The conditional reversal probability is

$$
1-\sqrt{1-\frac{1-c}{1+c+(1-c)\cos^2\phi}} .
$$

The denominator is at least $1+\cos^2\phi$. The increasing convex function $F(z)=1-\sqrt{1-z}$ vanishes at zero and satisfies $F((1-c)z)\le(1-c)F(z)$. Thus the reversal probability is at most $1-c$ times its value at $c=0$, keeping $\phi$ fixed. Upon averaging, the probability at $c=0$ is one half, since the signs of the projections onto the original orthogonal axes $u,v$ agree on half the sphere. For $c=1$ the reversal is impossible. Summing these bounds over the covering gives the inequality.

In fact the right side can be raised to $2-\sqrt{1-(r/R)^2}$, where $r$ is the radius of the ball centered at the mass centroid and tangent to the nearest face, and $R=|a|$. The shadow contains a disk of radius $r$ centered at the projected centroid. For directions $n$ with $|\pi_n a|<r$ the projected root is interior, so the covering has multiplicity at least two. These directions occupy the fraction $1-\sqrt{1-(r/R)^2}$ of the sphere.

## A resting face can be certified from its outline

There is also a test at **every** edge count. Project the entire solid perpendicularly onto the plane of a face $F$ and call the resulting polygon $Q$. For every edge of $F$, measure the area of $Q$ on the exterior side of the edge line. **If every one of those exterior pieces has less than one quarter of the area of $Q$, the face is strictly stable.** In particular, a face occupying **more than three quarters of its shadow** is strictly stable. Two faces passing the test exclude a solid from the prize class.

Stephen and Zhang proved that either side of every line through the projected centroid of a three-dimensional convex body contains at least a quarter of its projection area. If the centroid foot were on or outside an edge of $F$, its exterior piece would contain such a half-shadow. Thus the foot is strictly inside each edge. Each exterior piece is contained in $Q$ outside $F$, which proves the area-share consequence. This application uses the known projection inequality. [Stephen and Zhang, Grünbaum’s inequality for projections](https://www.sciencedirect.com/science/article/pii/S0022123616302658) · [Explicit constants in equation (5) of Stephen and Yaskin](https://arxiv.org/pdf/1809.05775)

The three-quarter threshold is sharp even when $F$ must be a true facet. Let $0<d<1/2$, put $t=1/2-d$, and take the solid defined by

$$
0\le x\le1,\quad 0\le y\le1-x,\qquad
\max(0,d(x-t))\le z\le x .
$$

Its bottom face $z=0$ occupies the fraction $1-(1-t)^2$ of the triangular footprint. That fraction tends to $3/4$ from below as $d$ tends to zero. Put $s=1-t$. Integration of the fiber lengths gives volume $V=1/6-ds^3/6$ and first moment $M_x=1/12-d(ts^3/6+s^4/12)$. In particular $M_x-tV=d(2-s^4)/12>0$. The centroid foot is beyond the edge $x=t$ and the face is not stable. Its largest exterior piece has area fraction $s^2$, approaching $1/4$ from above. Thus both constants are sharp for deciding stability from the indicated areas.

The exact checker projects rational vertices, clips the outline against each edge line and compares polygon areas. On the 25 integer examples from the earlier atlas it checks 225 facets. The total-area test already forces two resting faces in five examples. The exterior-piece test finds at least two in eight examples, the particular realizations numbered 104, 105, 298, 300, 377, 398, 468 and 533. This application concerns the listed coordinates. Changing their geometry can change which faces pass. [Checker](facet_shadow_test.py) · [Example coordinates and hull verification](one-exception-volume-classification.md)

Run the checker on its own for the sharpness examples. With the earlier 25-example archive extracted, pass its directory after the option **--atlas** to replay all 225 faces. Alternatively supply a JSON document with **vertices** as rational triples and **faces** as cycles of zero-based indices. Each result gives the face-area fraction and the largest exterior-piece fraction.
