# How pyramids constrain the sum of two face weights

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. Computational research note awaiting external mathematical review.

In the three-dimensional opposition identity, nonnegative weights on the other face normals sum to three and balance the chosen normal about the volume centroid. **Any universal upper bound on the sum of two of those weights must be at least $9-4\sqrt3=2.07179676\ldots$.** This remains true when the weights may be chosen optimally for each input. The example is a pyramid over a trapezoid. The optimal pair bound for all three-dimensional polytopes and the bound for the prize class are separate open questions in this argument. [Three-dimensional definitions and single-weight theorem](sharp-polar-coefficients.pdf)

## Lifting a polygon into a pyramid

Let $K=\{x\in\mathbb R^2:n_j\cdot x\le1\}$ be a polygon with its area centroid at the origin. Put $K$ in the plane $z=-1$ and take the apex $(0,0,3)$. The volume centroid of the pyramid is the origin, by integration of its similar sections. Its normalized base normal is $(0,0,-1)$ and its side normals are $(4n_j/3,1/3)$. Choose any side $h$. The vertical component of the opposition equation gives

$$
\frac13+\frac{3-w_{\rm base}}3-w_{\rm base}=0.
$$

Thus the base weight is exactly one. The horizontal components say precisely that $n_h+\sum_{j\ne h}w_j n_j=0$, with the remaining weights summing to two. Conversely every such planar representation lifts. Any pyramid with an arbitrary apex can be brought into these coordinates by an affine change, which preserves the volume centroid and the linear equation on normalized normals.

## The largest forced opposite weight in the planar example

Use the trapezoid $x,y\ge0$, $a\le x+y\le1$, with $0<a<1$. Write $z$ for its area centroid in these original coordinates. Since the length of the section $x+y=s$ is proportional to $s$, its mean coordinate sum is $m=2(1-a^3)/(3(1-a^2))$. Move the origin to $z$. Evaluating the normalized normals on the vector $z$ gives $-1$ on both coordinate sides, $m/(1-m)$ on the upper edge and $-m/(m-a)$ on the lower edge. Choose the lower edge as $h$. Dotting the planar opposition equation with $z$ forces the weight $w$ of the upper edge to satisfy

$$
-\frac m{m-a}+w\frac m{1-m}-(2-w)=0,\qquad
w=(1-m)\left(2+\frac m{m-a}\right)
=\frac{2(2a+1)}{(1+a)(2+a)}.
$$

The derivative has the sign of $1-2a-2a^2$. At $a=(\sqrt3-1)/2$ this weight attains $8-4\sqrt3$. Together with the forced base weight of one, this proves the three-dimensional lower bound. Taking $a=1/3$ gives the simpler rational example with pair sum $29/14$.

## The corresponding sharp planar upper bound

For every centered polygon a choice exists with each weight at most $8-4\sqrt3$. Here are the changes to the three-dimensional proof linked above. If $b_i$ is the area fraction of the triangle from the origin over edge $i$, $c_i$ its edge midpoint and $f_h(x)=1-n_h\cdot x$, the geometric weights are $2b_if_h(c_i)$. Triangular area centroids and the divergence theorem give their sum and opposition equation. The boundary-slab argument is the same in dimension two, with localization density $\ell(t)$ on each interval. [Kannan, Lovász and Simonovits, Corollary 2.2](https://www.renyi.hu/~miki/KannanLovSimIso.pdf)

Write $I(g)=\int_0^1 g(t)\ell(t)\,dt$ and $I_r(g)=\int_0^r g(t)\ell(t)\,dt$. As in the three-dimensional proof, it suffices to bound $I(t) I_r(1-t)/(rI(1) I(1-t))$ for $0<r<1$. For a decreasing affine $\ell$ scaled to endpoints $1,a$, the average $I_r(1-t)/r$ is at most one. The other factor is $2(2a+1)/((1+a)(2+a))$.

For an increasing affine density $\ell=L+Mt$, $L,M\ge0$, the difference $I(1)I(1-t)-I(t)I_r(1-t)/r$ is

$$
L^2\frac r4+LM\frac{1-r+2r^2}{12}
+M^2\frac{3(1-r)^2+r^2}{36}\ \ge\ 0.
$$

Thus the ratio on increasing needles is at most one. This proves the planar upper bound and, with the trapezoid, its sharpness. For pyramids it also gives a sharp uniform bound on a pair consisting of the base weight and one other weight when the chosen face is a side. [Exact algebra checks](check_pyramid_pair_weights.py)
