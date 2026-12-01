# The three incident walls give sharp bounds on a cut corner's volume

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Research note awaiting external review.

Use the uniform volume centroid as origin. For an incident wall $h$ of a simple corner $v$, take the *one* neighbor $a_h$ of $v$ outside that wall. Let $s_h$ be the distance of $a_h$ from the wall divided by the distance of the centroid from the same wall. Equivalently, write the supporting inequality as $q_h\cdot x\le1$ and put $s_h=1-q_h\cdot a_h$. If the tetrahedron cut off at $v$ occupies the fraction $\mu_v$ of the solid, then

$$\frac{s_1s_2s_3}{64}\ \le\ \mu_v,\qquad s_1+s_2+s_3\ \le\ 8+4\mu_v.$$

For every fixed $0<\mu_v<1$ the second bound is sharp as a supremum. A corner with three large relative distances therefore consumes a definite fraction of the solid's mass. For any independent set $I$ of simple corners, even without knowing their individual masses, we have

$$\sum_{v\in I}\prod_{h\ni v}s_h(v)\le64,\qquad
\sum_{v\in I}\sum_{h\ni v}s_h(v)\le8|I|+4.$$

Every one of the 564 open seventeen-edge layouts admits such a set of at least three corners. The second inequality is linear in the scalar products of the corner vectors and normalized wall normals. [Three simultaneous cuts](seventeen-edge-corner-cores.md)

### Orthant volume and the application to corners

In dimension $d$, a set in the positive orthant with barycenter $(1,\ldots,1)$ has volume at most $(d+1)^d/d!$. Berman and Berndtsson state this for convex bodies in Theorem 1.5 and give Klartag's proof from Grünbaum's inequality in Remark 3.2. One can also compare the set with the simplex $D=\{z\ge0:\sum z_i\le L\}$ of equal volume. The integral of $(\sum z_i-L)(\mathbf1_K-\mathbf1_D)$ is nonnegative pointwise before integration. Equal volumes then give $d\ge dL/(d+1)$, proving the bound. [Berman and Berndtsson, Theorem 1.5](https://arxiv.org/pdf/1204.1308#page=5)

Apply the affine coordinate map $z_h=1-q_h\cdot x$ for the $d$ incident walls of a simple vertex. Its independent normals make it invertible. Its image has the required barycenter, while its corner simplex is the coordinate simplex with intercepts $s_1,\ldots,s_d$. Dividing the two volumes gives $\prod_i s_i\le (d+1)^d\mu_v$. To see $s_i\le d+1$, cone any triangulation from the vertex $a_i$. Every resulting simplex has average wall slack at least $s_i/(d+1)$, and the solid has average one. Now apply $\prod_i x_i\ge1-\sum_i(1-x_i)$ to $x_i=s_i/(d+1)\in[0,1]$. This gives $\sum_i s_i\le(d+1)(d-1+\mu_v)$. Independent corners cut off simplices of disjoint interiors, so their volume fractions sum to at most one. Summation proves the stated bounds.

The orthant argument also gives $|P|\,|\det(q_1,\ldots,q_d)|\le(d+1)^d/d!$ for any $d$ polar vectors, by applying the same map. Linear dependence makes the left side zero.

### Sharpness at fixed volume

Set $L=1/\mu>1$, take the simplex with vertices $0,e_1,\ldots,e_d$, and add one vertex $w$ with positive coordinates summing to $L$. The original corner at zero retains all $d$ of its incident edges. The two simplices on opposite sides of the plane $\sum x_i=1$ have volume ratio $1:(L-1)$. The whole centroid has coordinates $c_i=[1+(1-1/L)w_i]/(d+1)$, and $s_i=1/c_i$. As $w$ tends to $L e_d$, the first $d-1$ slacks tend to $d+1$ and the last tends to $(d+1)\mu$. Both the product bound and the sum bound approach equality with the prescribed mass.

### Exact checks

The checker reconstructs supporting planes, integrates rational volume centroids and computes actual cut masses. It checks both inequalities at individual corners, both sums for independent deletions, and the determinant inequality for every triple of supporting planes on its fixtures. [Run the rational checks](check_corner_volume_slacks.py)
