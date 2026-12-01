# A sharp bound on the center of mass after removing a simple corner

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Research note awaiting external review.

Remove a corner at which exactly three edges meet, take the convex hull of the remaining corners and recompute its uniform center of mass. If the old corner is $v$ and the change of center is $u$, the point $v+4u$ lies inside the tetrahedron spanned by the corner and its three neighbors. The factor four is sharp. The same statement holds with factor $d+1$ in dimension $d$.

### Proof in all dimensions

Let $P$ be a full-dimensional convex $d$-polytope, $d\ge2$, and let $v$ be a simple vertex. Suppose the convex hull $K$ of all the other vertices has positive $d$-volume. Write $g_P,g_K$ for the respective volume centroids. Use affine coordinates based at $v=0$ with its neighbors at the standard basis vectors $e_1,\ldots,e_d$. This coordinate change preserves centroids. The tangent cone is the positive orthant. Put $t(x)=\sum_i x_i$, $T=\operatorname{conv}(0,e_1,\ldots,e_d)$ and $\Delta=\operatorname{conv}(e_1,\ldots,e_d)$. Any additional vertex must have $t>1$, since all points of the orthant with $t\le1$ already belong to $T$. We have $P=T\cup K$ and $T\cap K=\Delta$. Indeed, every segment from 0 to a point of $K$ meets $t=1$ in $\Delta$.

For each $i$, triangulate $K$ into simplices based at $e_i$ by coning triangulations of the facets opposite that vertex. Each simplex has average $i$th coordinate at least $1/(d+1)$, since one vertex is $e_i$ and all its vertices are nonnegative. Hence $(g_K)_i\ge1/(d+1)=(g_T)_i$. The identity $g_P=(1-\mu)g_K+\mu g_T$, where $\mu=|T|/|P|$, proves that $g_K-g_P$ is coordinatewise nonnegative.

It remains to bound its coordinate sum. Write $A=|K|$. In the height variable $s=t-1$, write $f(s)$ for the section measure of $K$, using the constant coarea factor so that $\int f=A$. Its value at the base is $B=d|T|$. A cone on the same base with height $H=dA/B$ has the same volume as $K$. The actual maximum height $h$ is at most $H$, since $K$ contains the cone from the base to a highest point. On $[0,h]$, $f^{1/(d-1)}$ is concave. Its difference from the comparison cone's linear profile starts at zero and can change sign at most once from positive to negative. Above $h$ set $f=0$. Equal total volumes then put the first moment of $K$ at most that of the comparison cone. Explicitly, if $s_*$ is a crossing, integrate $(s-s_*)(f-f_{\rm cone})\le0$ and use the equality of the two integrals of density. Identical profiles give equality as well. The section concavity is the classical Brunn–Minkowski consequence for parallel sections. [Marín Sola and Yepes Nicolás, section-volume formulation](https://webs.um.es/jesus.yepes/publicaciones_files/paper_grunbaum.pdf)

The comparison cone has mean height $H/(d+1)$. Thus $t(g_K)\le1+H/(d+1)$. Since $t(g_T)=d/(d+1)$ and $\mu=1/(1+H)$, the shift satisfies

$$0\le(d+1)t(g_K-g_P)=(d+1)\mu\big(t(g_K)-d/(d+1)\big)\le1.$$

Together with the coordinate inequalities this is exactly $(d+1)(g_K-g_P)\in T$ in our coordinates.

### Sharpness

Fix any $z$ in the relative interior of $\Delta$ and any $L>1$. Add $w=Lz$ to the vertices of $T$. The retained body is a simplex on $\Delta$ with apex $w$. All the original edges at zero are still exposed, and $w$ introduces no additional extreme ray there. The two simplices have volume ratio $|K|/|T|=L-1$. Their centroids give $(d+1)(g_K-g_P)=w/L=z$. Thus every interior point of the opposite face is attained, and every larger universal multiplier fails.

### A necessary test for every seventeen-edge candidate

In the ten-vertex, seventeen-edge case, the sum of the vertex degrees is 34. At least six vertices have degree three. Removing any such $v$ leaves a full-dimensional nine-vertex polyhedron with at most seventeen edges. By our earlier nine-vertex results its own centroid has at least two strictly unstable corners. [Edge-count and equilibrium transfer](corner-deletion.md)

For a retained pair $i,k$ to be strictly unstable after deleting $v$, there must be **one common** vector $y$ in $\operatorname{conv}(0,\{a-v:a\text{ neighbors }v\})$ satisfying, for $h=i,k$ and every other retained vertex $j\ne h$,

$$4(x_h-g_P)\cdot(x_j-x_h)<y\cdot(x_j-x_h).$$

Indeed, take $y=4(g_K-g_P)$ and use the strict downhill inequality from each unstable vertex about $g_K$. For fixed candidate coordinates these are strict linear inequalities in three unknowns. At least one of the 36 unordered pairs of retained vertices must pass the simultaneous test for each simple deletion. This applies to internal vertices of a chosen shadow tree as well as leaves. The theorem alone does not eliminate a given face lattice.

[Exact rational examples, including a ten-vertex seventeen-edge polyhedron](check_simple_corner_centroid.py)
