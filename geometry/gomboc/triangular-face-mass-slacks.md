# How the mass above a triangular face constrains its three neighboring planes

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2026. External mathematical review is pending.

Fix a triangular face of any uniform convex three-dimensional polyhedron. The three planes of its neighboring faces and the total volume determine a sharp lower bound on the distance of the center of mass above that triangle. **The solid that places its center of mass lowest is the part of those three walls between the original triangle and a parallel top face.** The walls can narrow, stay parallel in one common direction, or widen as they rise. This gives a constraint on every triangular face in every remaining seventeen-edge prize layout.

Put the volume centroid at the origin. For each vertex $a_i$ of the triangle, let $q_i\cdot x=1$ be the support plane of the true face across the opposite edge. The solid lies on the side $q_i\cdot x\le1$. Write $s_i=1-q_i\cdot a_i$ and let $b$ be the fraction of the solid's volume in the pyramid joining the origin to the triangle. These quantities are positive and invariant under invertible affine transformations.

Two consequences of the sharp estimate are

$$\sum_{i=1}^3\frac1{s_i}+\frac92 b\ \ge\ \frac74,\qquad
  \sum_{i=1}^3 s_i\ \le\ \frac{44+64b}{5}.$$

The first attains equality at every triangular prism, including oblique prisms. The second is strict for every polyhedron other than a tetrahedron. Its left side involves just three vertex-plane comparisons, so this version gives a linear constraint where the physical model includes the pyramid mass and these comparisons. Neither bound requires an equilibrium assumption.

## The exact sectional bound

Take height $t$ to be perpendicular distance above the plane of the triangle. Let $A$ be its area, $d>0$ the centroid height, and $V$ the solid's volume, so $b=Ad/(3V)$. Extend its barycentric coordinates $\lambda_1,\lambda_2,\lambda_3$ affinely through space with sum one. The $i$th neighboring wall has inward slack $\lambda_i-c_i t$, normalized to equal one at $a_i$. Its zero line on the triangular face is the opposite edge. Evaluating at the centroid gives $\lambda_i(0)-c_i d=1/s_i$. Hence, writing $c=\sum c_i$, one has

$$z=cd=1-\sum_i 1/s_i,\qquad u=3cV/A=z/b.$$

At height $t$, the three inequalities restrict the section to a triangle of area $A(1-ct)^2$ whenever $1-ct\ge0$. Indeed, the three nonnegative slacks sum to $1-ct$, and dividing them by this positive sum gives barycentric coordinates on a copy of the base triangle scaled by $1-ct$. The change in each slack along horizontal directions is its original barycentric linear part. If $1-ct<0$, the three inequalities cannot hold at once.

Choose the height $T$ so that filling these entire triangles from $0$ to $T$ has volume $V$. For $c>0$ the original solid lies inside the cone ending at $1/c$, so this fill is possible with $T\le 1/c$. For $c\le0$ the available volume grows without bound. Compared with the filled body, the original solid can only have lost volume below $T$ and gained an equal amount above $T$. Its first height moment, and hence its centroid height, is at least as large. Equality requires the same sections almost everywhere and hence the same closed convex body.

Put $a=1-cT\ge0$. The filled body's volume is $AT(1+a+a^2)/3$. Its centroid height is

$$\frac{T(1+2a+3a^2)}{4(1+a+a^2)}.$$

These follow by integrating the quadratic section areas and their first moments. Also $1-a^3=3cV/A=u$, including the case $c=0$, when $a=1$. Thus the sharp bound in terms of the measured quantities is

$$a=\sqrt[3]{1-z/b},\qquad
   b\ \ge\ G(a)=\frac{3a^2+2a+1}{4(a^2+a+1)^2}.$$

Every value $a\ge0$ occurs at equality in a triangular frustum with top-to-base side ratio $a$, including a tetrahedron for $a=0$, a prism for $a=1$, and a larger top face for $a>1$.

## Two useful forms

Using $z=b(1-a^3)$, the first displayed inequality is equivalent to $b(7+2a^3)\ge3/2$. The bound $b\ge G(a)$ gives it, since

$$(7+2a^3)(3a^2+2a+1)-6(a^2+a+1)^2
 =(a-1)^2(6a^3+10a^2+4a+1).$$

A second inequality is $\sum_i1/s_i+b\ge1$, strict outside tetrahedra. When $c\le0$ this follows from $z\le0$ and $b>0$. When $c>0$ the full containing tetrahedron has volume $A/(3c)$, whence $z=b\,V/(A/(3c))\le b$, with equality precisely if the whole solid is that tetrahedron. For $c>0$ the three walls also make the base triangle the full outline in some parallel view. In this case $\sum_i1/s_i<1$, so at least one of the three matched corners has $q_i\cdot a_i<-2$. For $c=0$ the corresponding weak conclusion is $\min_iq_i\cdot a_i\le-2$. [Equivalence with a triangular parallel outline](https://github.com/taylorbereiter/sequence-proof-notes/blob/3e65d9a/geometry/gomboc/triangular-parallel-shadows.md)

To obtain the linear bound in the $s_i$, note $s_i\le4$. For any nonnegative affine function with maximum $H$ on the solid, a homothety about a maximizing point shows the volume fraction at level at least $tH$ is at least $(1-t)^3$ for $0\le t\le1$. Integration gives a mean of at least $H/4$. Apply this to $1-q_i\cdot x$, whose mean is one. We also use the centered single-facet pyramid bound $b\le1/4$. [Single-facet cone-volume bound and its use here](https://github.com/taylorbereiter/sequence-proof-notes/blob/39fca57/geometry/gomboc/nine-face-pyramid-masses.md)

Let $x=\sum_i s_i-8$. If $x\le0$ the desired inequality is strict. For $x>0$, convexity gives $\sum_i 1/s_i\le 1/2+1/x$. At fixed sum the largest reciprocal sum is achieved by taking two coordinates equal to four and the remaining one equal to $x$. Together the two reciprocal bounds give

$$
\sum_i s_i\ \le\
\begin{cases}
8+1/(5/4-9b/2),&0\le b\le3/14,\\
8+1/(1/2-b),&3/14\le b\le1/4.
\end{cases}
$$

Both expressions are convex on the indicated intervals. At the three endpoints their values are $44/5$, $23/2$, and $12$, respectively. The line $(44+64b)/5$ agrees at the outer endpoints and is strictly above the middle value. Convexity proves the claimed linear estimate. Since $b>0$ and the second reciprocal bound is strict for non-tetrahedra, equality occurs only for the tetrahedron, whose three slacks all equal four.

Every remaining ten-corner, seventeen-edge layout has at least three triangular faces. The bound therefore supplies coupled inequalities on the face masses and true vertex-plane slacks throughout the remaining atlas. The number of completely excluded layouts is unchanged by this analytic theorem alone. [Seventeen-edge face census](https://github.com/taylorbereiter/sequence-proof-notes/blob/38cfc4d/geometry/gomboc/prism-cube-seventeen.md)

Run **python -B -S check_triangular_face_mass.py** for seven exact equality examples. Add the path to **seventeen-edge-affine-peak-atlas.zip** to independently check every numerical bound on all 2,307 triangular faces of the original coordinate atlas. This covers 1,491 triangles with $z<0$, twelve with $z=0$, and 804 with $z>0$. [Exact rational checker](check_triangular_face_mass.py) · [Coordinate atlas](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-affine-peak-atlas.zip)
