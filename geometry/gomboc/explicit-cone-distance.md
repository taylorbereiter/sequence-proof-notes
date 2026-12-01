# An explicit distance from every cone

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. External mathematical review is pending.

**Theorem.** Let $P$ be a uniform-density convex three-polyhedron with a unique strictly stable face and a unique strictly unstable vertex. For every solid cone $K$ over a compact convex planar base of positive area,

$$d_H(P,K)>10^{-14}\,\operatorname{diam}K.$$

Here a cone is the convex hull of its base and one point off the base plane. Consequently, if $P\subset K$, then $\operatorname{vol}(P)<(1-10^{-42})\operatorname{vol}(K)$. This volume restriction survives every invertible affine change of the starting construction, since volume fractions and membership in the family of cones are affine invariant. The constants are conservative. [Qualitative separation theorem and geometric background](uniform-cone-separation.md)

## Controlling the centering error

Scale to $\operatorname{diam}K=1$. Suppose $e=d_H(P,K)\le10^{-14}$ and place the volume centroid of $P$ at zero. Its diameter belongs to $[1-2e,1+2e]$. The previously proved bound of 27 on its centered outer-to-inner radius ratio gives an inscribed centered ball of radius at least $(1-2e)/54$. The supporting-plane description then places the ball of radius $1/56$ about zero inside $K$. Both bodies lie in the ball of radius two. [Radius-ratio proof](affine-spectral-covariance.md)

Support functions differ by at most $e$, so $(1-56e)K\subset P\subset(1+56e)K$. The symmetric difference has volume at most $[(1+56e)^3-(1-56e)^3]\operatorname{vol}K\le337e\operatorname{vol}K$. Subtracting the two integrals of $x$ shows that the centroid $C$ of $K$ has length at most $674e$. The ball of radius $r=1/60$ centered at $C$ thus lies inside $K$. The Hausdorff distance after centering the bodies separately is at most $675e$. Another support-function sandwich gives $(1-40500e)(K-C)\subset P\subset(1+40500e)(K-C)$. The radial functions on the unit sphere differ by at most $40500e$, since the centered outer radius of $K$ is at most one. Their squares differ by at most $82000e$.

A patch of directions on which the squared radius attains a value exceeding every boundary value by more than $164000e$ continues to trap a local radial maximum on $P$. The corresponding statement holds for a minimum. Two such patches with disjoint interiors give distinct extrema. On a convex polyhedron every local radial maximum is a strictly unstable vertex and every local radial minimum is the interior foot on a strictly stable facet. For the latter assertion, a spherical cap from the inside ball around the centroid locally touches the boundary, so every supporting plane there has the same tangent plane. The maximum assertion follows from strict convexity of squared distance along segments. [Extremum and patch argument](uniform-cone-separation.md)

## Two quantitative gaps on the cone

Use horizontal coordinates with the base $B$ in $z=0$ and its area centroid at the origin. Write the apex as $A=(t,H)$ and the cone centroid as $C=(t/4,H/4)$. Then $2r\le H\le1$. In every horizontal direction the base has width at least $2r$ because its homothetic section at the height of $C$ contains a disk of radius $r$. Planar centroid opposition gives $-B/2\subset B$ and also $-B^\circ/2\subset B^\circ$. Thus $B$ contains the centered disk of radius $2r/3$. [Centroid opposition and cone formulas](uniform-cone-separation.md)

**Interior base projection.** Suppose $t/4\in (3/4)B$. The horizontal distance from $t/4$ to the rim is at least $r/6$. The squared-radius gap between the rim and the base foot is at least $r^2/36$.

For $w\in B^\circ$ put $p=w\cdot t$, $D(w)=H^2|w|^2+(1-p)^2$ and $D_*=\max D(w)$. The lateral supporting inequalities are $w\cdot x+(1-p)z/H\le1$. Their nearest-plane distance from $C$ is $m=3H/(4\sqrt{D_*})\ge r$. Given any rim point, choose $w$ so that its lateral plane contains the point. If $D_*-D(w)\ge3/8$, the squared radius of this rim point exceeds or equals

$$m^2+\frac{27H^2}{128D_*^2}\ \ge\ m^2+\frac{2r^4}{3H^2}.$$

Otherwise $D(w)-D(-w/2)\ge-3/8$, which gives $H^2|w|^2+p^2-4p\ge-1/2$. Our interior assumption gives $p\le3$. The perpendicular foot $Q$ to this plane satisfies

$$Q_z=\frac{H}{4D(w)}\bigl(H^2|w|^2+p^2-4p+4-p\bigr)\ \ge\ \frac{H}{8D_*}\ \ge\ \frac{2r^2}{9H}.$$

For a maximizing $w$ this foot belongs to the cone, since the centered ball of radius $m$ obeys all lateral halfspaces and the foot has $z>0$. The lateral minimum is therefore $m$. For each rim point in the second case, Pythagoras in its supporting plane puts its squared radius at least $m^2+4r^4/(81H^2)$. The base and the lateral surface give separate minimum patches.

**Remaining base projections.** Choose a horizontal support direction $y$ with $Y=t_y$ and $a=\max_{b\in B}b_y>0$ such that $Y\ge3a$. Such a direction exists outside $(3/4)B$. For a base point $b$ put $M^2=\max_{d\in B}|(d,0)-C|^2$ and $S=M^2-|(b,0)-C|^2$. Comparing with $-b/2$ gives $b\cdot t-|b|^2\le4S/3$. Hence

$$((b,0)-C)\cdot(A-(b,0))=\tfrac34 b\cdot(t-b)-\tfrac14|b-t|^2-\tfrac14H^2\le S-H^2/4.$$

At fraction $s=H^2/4$ of the way from the base towards the apex, every squared radius is at most $M^2-(1-2s)S-sH^2/2+s^2\le M^2-H^4/16$. Here $|A-(b,0)|\le1$. This gives a maximum patch below that section.

If $t\cdot(d-t)\le2H^2/3$ for every base point $d$, then $(A-C)\cdot((d,0)-A)\le-H^2/4$. At fraction $s=H^2/4$ from the apex toward the base, squared radius has dropped from its apex value by at least $H^4/16$. The two caps have disjoint interiors since $s\le1/4$.

Otherwise take $d$ violating that inequality and orient the other horizontal coordinate so that $T=t_x\ge0$. Write $J=\sqrt{Y^2+H^2}$. Since $d_y\le a\le Y/3$, we have $T(d_x-T)>(2/3)J^2$. In particular $T>0$ and $L=\max_{b\in B}b_x>T+2J^2/(3T)$. Centroid opposition gives $\min b_x\le-L/2$ and $\min b_y\ge-2a$. Every point of the cone satisfies $|y-C_y|\le11Y/12$ and $|z-C_z|\le3H/4$. On the section $x=C_x$ the squared radius is at most $(11J/12)^2$. On opposite sides, base points have radius at least $L-T/4>\sqrt2 J$ and $L/2+T/4>J$, by the arithmetic–geometric mean inequality. The two sides therefore give maximum patches, each with squared-radius gap at least $23J^2/144$.

In all cases both squared-radius gaps are at least $4r^4/81>3\times10^{-9}$. This exceeds $164000e$. Persistence produces two stable faces or two unstable vertices on $P$, a contradiction.

## Volume removed

For $P\subset K$, some unit direction has supporting-height difference $d_H(P,K)$. Contracting $K$ about a farthest supporting point in this direction by the factor $d_H(P,K)/\operatorname{diam}K$ puts the image into the closed cap beyond the support of $P$. Its intersection with $P$ has zero volume. The cap fraction is therefore at least the cube of that factor, giving the asserted loss. In particular no sequence of truncations removing a vanishing volume fraction from cones can be converted entirely into qualifying shapes by choosing a different affine map at every step.
