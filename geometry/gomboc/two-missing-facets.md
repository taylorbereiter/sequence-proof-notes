# Opposition rows at a vertex missing two facets

Research directed by Taylor Bereiter. Proof development and verification with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Let $P=\{x:r_i\cdot x\le1\}$ be a full-dimensional convex polyhedron with uniform volume centroid at the origin. Suppose a vertex $A$ belongs to every facet except $g,h$, and define $a=1-r_g\cdot A$ and $b=1-r_h\cdot A$. For each source $t$, let any nonnegative opposition row $w_{ti}$ satisfy $w_{tt}=0,\ \sum_iw_{ti}=3,\ r_t+\sum_iw_{ti}r_i=0$. The rows may be chosen independently.

**Proposition.** Consider the nine-row array in the nine-facet application, or all rows for an arbitrary number of facets. Put $L_{ti}=w_{ti}+\mathbf1_{i=t}$. Every one of the points $(L_{tg},L_{th})$ lies on the same line
$$
a L_{tg}+b L_{th}=4,\qquad a,b>0,\qquad a+b>4.
$$
In particular $w_{gh}<1$ and $w_{hg}<1$. Each of the other source rows has $\min(w_{tg},w_{th})<1$.

To prove the line equation, dot $r_t+\sum_iw_{ti}r_i=0$ with $A$. All incident facet normals have dot product $1$ with $A$. Positivity of $a,b$ follows because $A$ misses both supporting facets.

Let $\beta_i$ be the fractional volume of the pyramid with apex the volume centroid and base facet $i$. These pyramids partition $P$, so $\sum_i\beta_i=1$. Also $\sum_i\beta_i r_i=0$ by the divergence theorem applied to a constant vector field.

Here is a direct proof that $\beta_i\le1/4$. For a facet of area $B$, put $D=3V/B$, and write $A(s)$ for the area of the parallel section a distance $s$ inward. The maximum depth is at most $D$, since the pyramid from a deepest vertex to the facet lies inside the body. Compare $A(s)$ with $A_0(s)=B(1-s/D)^2$ on $[0,D]$, extending $A$ by zero beyond its support. These functions have the same integral $V$. By Brunn–Minkowski, $\sqrt{A(s)}$ is concave on its support and $\sqrt{A(0)}=\sqrt B$. Its secant slopes from zero are nonincreasing. Thus $A(s)-A_0(s)$ can change sign only from positive to negative as $s$ increases. The equal integrals then give $\int s A(s)\,ds\le\int s A_0(s)\,ds=VD/4$: subtract the crossing depth times the equal totals. Hence the centroid depth is at most $D/4$, proving $\beta_i\le B(D/4)/(3V)=1/4$.

For a body that is not a pyramid on the facet under consideration, a deepest vertex and that facet span a proper full-dimensional subset of $P$. Its volume is strictly smaller than $V$, so the maximum depth is strictly below $D$. The comparison section $A_0$ then has positive mass beyond the deepest physical section. Its centroid depth is strictly greater, giving $\beta_i<1/4$. Neither $g$ nor $h$ can be the base of a pyramid: the vertex $A$ off the base would have to be its unique apex, incident with every other facet, contrary to the other missing facet. Thus $\beta_g,\beta_h<1/4$.

Dotting $\sum_i\beta_i r_i=0$ with $A$ gives $1=\beta_g a+\beta_h b<(a+b)/4$. For $t=g,h$ the common-line equation gives $w_{gh}=(4-a)/b<1,\ w_{hg}=(4-b)/a<1$. For every other row, having both coordinates at least one would give a left side at least $a+b>4$.

## Several rows at once

For any rows $s,t$, the differences $L_{tg}-L_{sg}$ and $L_{th}-L_{sh}$ have opposite signs or both vanish. For any three rows the determinant with row vectors $(L_{tg},L_{th},1)$ is zero. The point $(4\beta_g,4\beta_h)$ also lies on this line. All statements use the same physical values $a,b$.

Write $p=w_{gh},\ q=w_{hg}$. The two row points $(1,p),(q,1)$ are distinct since $p,q<1$. The same line has the equation
$$
(1-p)L_{tg}+(1-q)L_{th}=1-pq.
$$
The coefficients $1-p,1-q$ are strictly positive.

## Sharpness within each fixed type

For either ordered choice $h,g$, the supremum of $w_{hg}$ over the original combinatorial type equals one. To see this, choose affine coordinates $(x,y,z)$ putting $g$ at $z=0$ and $P$ in $z\ge0$. Apply the invertible projective map
$$
 (x,y,z)\longmapsto
 \left(\frac{x}{1+nz},\,\frac{y}{1+nz},\,\frac{nz}{1+nz}\right),\qquad n>0 .
$$
Its denominator is positive on $P$, so the transformed polyhedron has the same face lattice. All vertices of $g$ stay in place, while every vertex off $g$ tends to $e=(0,0,1)$. The transformed polytopes converge to the nondegenerate pyramid on $g$ with apex $e$. Their volume centroids converge to its centroid at height $1/4$, while the image of $A$ has height tending to 1. Thus the normalized facet slack $a$ of $g$ at $A$ tends to 4.

The other facet $h$ has at least one vertex $v$ off $g$. The image of $v$ tends to $e$ too. After centering, the polytopes contain a common positive-radius ball for all sufficiently large $n$, since their support functions converge uniformly to those of a full-dimensional pyramid whose centroid is interior. Their normalized facet normals are consequently uniformly bounded. The slack $b$ equals the dot product of the normalized normal of $h$ with the vector from the image of $A$ to that of $v$, so $b\to0$. Hence $w_{hg}=(4-b)/a\to1$. Interchanging $g$ and $h$ proves sharpness for $w_{gh}$ on the same combinatorial type. The unmodified, strict inequalities hold at every finite $n$.

**Simultaneous sharpness when the facets share an edge.** All three atlas types below have this property. Choose affine coordinates $(x,y,z)$ in which $y,z$ are nonnegative inward slacks of $g,h$ and $x$ varies along their common edge $E$. Use instead
$$
 (x,y,z)\ \longmapsto
 \frac{(x,ny,nz)}{1+n(y+z)} .
$$
The endpoints of $E$ stay fixed on the $x$-axis. Every vertex off $E$ tends to $(0,p,1-p)$, where $p=y/(y+z)$. Vertices belonging to $g$ alone or $h$ alone give the two endpoints of this second segment. Thus the limiting body is a nondegenerate tetrahedron with these four vertices. Its centroid has $y=z=1/4$. At $A$ the ratio $p$ lies strictly between zero and one because $A$ misses both facets. The two normalized slacks at the transformed $A$ therefore tend to $4p$ and $4(1-p)$. Substitution into $w_{gh}=(4-a)/b,\ w_{hg}=(4-b)/a$ shows that **both** coefficients approach one along this single sequence. In particular, their sum and product have sharp suprema two and one, respectively, on each of the three types.

## Complete seventeen-edge census

The exact atlas of all 633 ten-vertex, nine-face, seventeen-edge types has three such apexes, with one apex in each listed type. All facet numbers are zero-based in the ten-vertex atlas.

| Type | Apex vertex | Nonincident facets | Sizes | Sources on the unshifted line |
| --- | --- | --- | --- | --- |
| 149 | 9 | 3, 6 | 6, 5 | 0, 1, 2, 4, 5, 7, 8 |
| 175 | 9 | 1, 4 | 4, 7 | 0, 2, 3, 5, 6, 7, 8 |
| 186 | 9 | 3, 8 | 8, 3 | 0, 1, 2, 4, 5, 6, 7 |

In each case the two nonincident facets share an edge. Across the 633 types, 257 have maximum vertex valence four, 333 have maximum five, 40 have maximum six, and three have maximum seven. The checker compares all 56,970 primal facet–vertex incidence flags with independently stored polar incidences from the frozen nine-vertex atlas. It also recomputes every primal valence from the graph edges.

    python -B -S check_two_missing_facets.py

The archive includes the incidence data, recorded census and checker. [Reproduce the census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-missing-facets.zip)
