# A forced pair of polar opposition coefficients

Research directed by Taylor Bereiter. Proof development and exact checks with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Let a homogeneous convex three-dimensional polytope have its volume centroid at the origin and normalized facet normals $r_i$, so that $r_i\cdot x\le1$. An opposition row for a facet $h$ has $w_i\ge0$, $\sum_{i\ne h}w_i=3$, and $r_h+\sum_{i\ne h}w_i r_i=0$.

**Proposition.** A uniform upper bound on $w_i+w_j$ for all pairs in some choice of row for each polytope must be at least $7-2\sqrt6=2.1010205144\ldots$. This obstruction applies even when $h$ must be the uniquely farthest polar vertex and the polytope must have ten vertices, nine faces and seventeen edges. No optimality over that class is asserted.

## A prism attaining the obstruction

Let $D=\{y,z\ge0:y+z\le1\}$. Over this triangle put the solid
$$
0\le t\le c+(1-c)(y+z),\qquad c>0.
$$
The three vertical sides, floor and roof give five faces. Choose the side $h$ at $y+z=1$. Write $Y,Y,Q$ for the coordinates of the volume centroid. Integrating the height, its first horizontal moments and half its square gives
$$
Y=\frac{c+3}{4(c+2)},\qquad Q=\frac{c^2+2c+3}{4(c+2)}.
$$
After centering, the five polar vertices are
$$
r_h=\frac{(1,1,0)}{1-2Y},\quad
r_y=\frac{(-1,0,0)}Y,\quad r_z=\frac{(0,-1,0)}Y,\quad
r_f=\frac{(0,0,-1)}Q,\quad r_s=\frac{(c-1,c-1,1)}Q.
$$
The floor and roof denominators coincide since $c-2(c-1)Y-Q=Q$.
Taking the vertical component of the opposition equation shows that floor and roof weights agree, say $u$. Subtracting the horizontal components shows that the other two weights agree, say $w$. Their values are forced by
$$
2u+2w=3,\qquad \frac1{1-2Y}-\frac wY+\frac{(c-1)u}{Q}=0.
$$
Consequently both the canonical geometric row and every other admissible row satisfy
$$
w_y+w_z=R(c)=\frac{(c+3)(2c+1)}{(c+1)(c+2)}.
$$
For $c=3$ this is exactly $21/10$. The identity
$$
(7-2\sqrt6)-R(c)
=\frac{(5-2\sqrt6)(c-1-\sqrt6)^2}{(c+1)(c+2)}
$$
proves that this prism family attains its maximum at $c=1+\sqrt6$.

For $c>1$ choose $v=(1,1,1-c)$. The absolute projections on $v$ of the source, each of the other vertical sides, and each of the floor and roof are, respectively,
$$
\frac{4(c+2)}{c+1},\qquad
\frac{4(c+2)}{c+3},\qquad
\frac{4(c-1)(c+2)}{c^2+2c+3}.
$$
The first is strictly largest. Stretching the polar along $v$ by a sufficiently large factor makes $r_h$ its uniquely farthest vertex. The inverse transpose linear change of the original body preserves all opposition equations and keeps its uniform volume centroid at the origin.

## Exactly seventeen edges

Replace the floor by
$$
t\ge\varepsilon\sum_{j=1}^4\max\{0,y-j(y+z)/5\}
$$
for positive $\varepsilon$ sufficiently small. Over $D$ this is a convex piecewise-linear function with five distinct triangular facets, meeting at $(y,z)=(0,0)$. Their other vertices lie at $(j/5,1-j/5)$ for $j=0,\ldots,5$. The roof stays strictly above the floor. There are seven floor vertices and three roof vertices. The five floor facets, three vertical sides and one roof give nine facets, hence seventeen edges. The source remains $y+z=1$. All these solids have the same combinatorial type.

As $\varepsilon\downarrow0$, their centroids converge to $(Y,Y,Q)$. The five normalized floor normals all tend to $r_f$, while the other four normals converge to those of the original prism. Any sequence of opposition rows has a convergent subsequence since all coefficients lie in $[0,3]$. Combine the limiting coefficients of the five floor facets. The result is an admissible opposition row of the original prism, whose two side coefficients have the forced sum $R(c)$. This proves that the minimum over all rows for the perturbed solid tends to $R(c)$. Existence of a row follows, for example, from the geometric weights $3b_i(1-r_h\cdot c_i)$, with $b_i$ the facet-pyramid volume fraction and $c_i$ the area centroid. The strict projection gap persists for small $\varepsilon$, so this construction also supplies the claimed farthest-source condition.

For the rational solid $c=7/2,\ \varepsilon=1/10000$, the complete interval of possible sums is
$$
\left[\frac{64997225002}{30936412509},\
       \frac{129995100011}{61872825018}\right].
$$
Every representation has a sum exceeding $21/10$. The checker integrates each of the five regions exactly, computes their centered polar vertices, and enumerates all independent four-column choices among the eight nonsource facets. A linear objective on the nonnegative solution set attains its extremes at such basic solutions. Any extreme point with fewer than four positive coordinates extends to a four-column basis with some zero coefficients. The nonnegative row set is convex, so it fills the interval between the two extrema.

In the project's zero-based ten-vertex atlas this is map **186**. Its source is the octagonal facet 3 and its two target facets are the quadrilaterals 4 and 7. Label the three roof vertices above $(0,0),(1,0),(0,1)$ by $0,1,2$, the floor vertex at the origin by $3$, and the six floor vertices on $y+z=1$ in order of increasing $y$ by $4,\ldots,9$. The map from these coordinates to the stored atlas vertex labels is $(8,6,7,9,2,1,0,3,4,5)$. The checker verifies all nine true facet cycles under that bijection.

## A second realization by simplex truncation

Intersect the positive octant with $x+y+z\le1$ and $x/a+(y+z)/b\ge1$, where $0<a,b<1$, and take the facet $x=0$ as source. Put $k=ab^2$. Subtracting the removed tetrahedron gives centroid $(X,Y,Y)$ with $X=(1-ka)/(4(1-k))$ and $Y=(1-kb)/(4(1-k))$. If $S=X+2Y$ and $B=X/a+2Y/b$, the other four normals are $-e_y/Y,-e_z/Y,(1,1,1)/(1-S)$ and $(-1/a,-1/b,-1/b)/(B-1)$. Solving the four row equations gives
$$
w_y+w_z=\frac{2(1-ab^3)(1-a^2b)}{(1-ab)(1+ab)(1-ab^2)}.
$$
At $(a,b)=(7/8,23/24)$ it is $20796014/9903415$. Taking $a=1-c\varepsilon,\ b=1-\varepsilon$ gives the same $R(c)$ in the limit.

Run the standalone exact checks with the following command in this directory.

    python -B -S polar_pair_prism.py
