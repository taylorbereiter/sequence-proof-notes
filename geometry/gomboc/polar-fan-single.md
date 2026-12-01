# The sharp single-coefficient obstruction on the seventeen-edge map 186

Research directed by Taylor Bereiter. Proof development and exact checks with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Use the opposition weights and the zero-based atlas labels of the [pair-coefficient construction](polar-pair-prism.md). Let $C_*=\max_{0\le a\le1}3(3a^2+2a+1)/[(a^2+a+1)(a^2+2a+3)]$, the sharp universal constant from the project's polar coefficient theorem.

**Proposition.** Even within the single combinatorial type 186, with ten vertices, nine faces and seventeen edges, the smallest universal cap for individual opposition coefficients is $C_*$. The lower-bound construction proves a supremum over realizations. If the source must be the uniquely farthest polar vertex, a second rational realization of the same type forces a coefficient larger than $11/10$.

## Splitting a triangular source facet

Start with the portion of the positive octant satisfying $\sum_i x_i\le1$ and $\sum_i x_i/a_i\ge1$, with $0<a_i<1$. Its lower triangular facet has normalized centered normal $r_h$, and its upper triangular facet has normal $r_T$. Let $z$ be the volume centroid, $S=\sum z_i$ and $B=\sum z_i/a_i$. In the old centered coordinates,
$$
r_h\cdot z=-B/(B-1),\qquad r_T\cdot z=S/(1-S),\qquad r_i\cdot z=-1
$$
on each of the three coordinate sides. In particular $B>1$.

Set $y=x_2/a_2,\ q=x_3/a_3,\ t=\sum_i x_i/a_i-1$ and replace $t\ge0$ by
$$
t\ge\varepsilon \sum_{j=1}^4\max(0,y-j(y+q)/5).
$$
This is a convex polytope. At each ratio $p=y/(y+q)$ its floor is $t=\varepsilon(y+q)\phi(p)$, with $\phi(p)=\sum_{j=1}^4(p-j/5)_+$. The side $x_1=0$ cuts the floor at $y+q=1/(1-\varepsilon\phi(p))$. For all sufficiently small positive $\varepsilon$, the three top vertices remain the coordinate unit vectors. The seven floor vertices are $(a_1,0,0)$ and the six points
$$
\left(0,\frac{a_2p}{1-\varepsilon\phi(p)},\frac{a_3(1-p)}{1-\varepsilon\phi(p)}\right),
\qquad p=0,\frac15,\ldots,1 .
$$
Indeed, each planar floor sector above $j/5\le p\le(j+1)/5$ cuts out a triangle with vertex $(a_1,0,0)$ between the two bounding rays and the side $x_1=0$. Its three vertices tend to points on the original lower triangle, a positive distance from the upper supporting plane. The sectors stay strictly below the upper plane by affinity. The three original upper vertices remain strictly above the new floor for small $\varepsilon$. Thus the nine true facets have precisely the cycles of map 186 supplied in the pair-coefficient check.

Choose any one of the five triangular floor facets as source. As $\varepsilon\downarrow0$, all its floor normals converge to the original $r_h$, and the other four normalized normals converge to the original sides and top. Given a sequence of opposition rows, take a convergent subsequence and let $s\ge0$ be the sum of the coefficients assigned to the other four floor facets. The limiting equation, dotted with $z$, forces
$$
w_T=(1-S)\left(3+\frac{B}{B-1}+\frac{s}{B-1}\right)
    \ \ge\ (1-S)\left(3+\frac{B}{B-1}\right).
$$
Consequently the infimum, over *all* row choices, of the top coefficient has limit inferior at least the old prism's forced coefficient. This argument also allows the chosen source floor triangle to change along the sequence.

Taking $a_i=a$ equal to the maximizing frustum parameter makes the right hand side $C_*$, by the sharp coefficient theorem. That theorem supplies a row with every coefficient at most $C_*$ for every realization. It follows that any smaller cap fails on map 186.

## Uniquely farthest source on the same map

Take $(a_1,a_2,a_3)=(7/11,3/7,5/12)$. In the limiting unperturbed prism the top coefficient is $10070287/9150687>11/10$. Put $v=(9,-8,-8)$. The old lower facet is uniquely farthest for the squared polar norm $\|r\|^2+211(r\cdot v)^2$. This is the squared Euclidean norm after the rational transformation $T=I+vv^T$, because $2+\|v\|^2=211$. Applying $T$ to the polar and its rational inverse transpose to the primal preserves rational coordinates and every coefficient equation.

At $\varepsilon=1/100000$, the same metric has a unique farthest polar vertex at floor sector 2, which is atlas facet **2**. Its opposing top triangle is facet **8**. The smallest possible weight on that triangle is approximately **1.1004941591**. The checker reports its exact rational numerator and denominator. It enumerates the vertices by all triples of planes, checks each facet incidence, computes the uniform volume centroid by a tetrahedron decomposition and minimizes over all basic feasible opposition rows. These constructions impose the farthest-source requirement; they make no assertion of monostability.

Run the exact verification with Python and its standard library in this directory.

    python -B -S polar_fan_single.py
