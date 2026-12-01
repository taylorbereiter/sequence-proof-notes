# How far can a centroid move when part of a convex body is removed?

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Research preprint awaiting external mathematical review.

Let $P$ be a uniformly filled convex body in any dimension, centered at its volume centroid. Remove a fraction $M<1$ of its volume and let $g$ be the centroid of the retained material. The removed region can have any measurable shape. If $R$ is the greatest distance in $P$ from its original centroid, then

$$|g|\le MR.\tag{1}$$

An affine-invariant form is $g\in M\operatorname{conv}(P\cup(-P))$. In a specified direction, when both supporting heights are known, a frustum with those heights gives the exact best upper bound on the retained centroid, as described below. This is a statement about possible centroids of fixed-mass subsets. The Ulam floating body literature studies these fixed-mass centroids through its boundary cap centroids. [Huang, Slomka and Werner, *Ulam Floating Bodies*](https://doi.org/10.1112/jlms.12226)

## The one-dimensional extremal comparison

Let $X$ be a linear projection of a uniform point in $P$. Normalize its support to $[0,1]$ and write $d$ for the dimension of $P$. For $d\ge2$ its density $f$ has $f^{1/(d-1)}$ concave on its support by Brunn’s section theorem. For $d=1$ the projected density on the interval is already uniform. [Brunn’s principle, Theorem A of Marín Sola and Yepes Nicolás](https://webs.um.es/jesus.yepes/publicaciones_files/paper_grunbaum.pdf)

Choose $a,b\ge0$, not both zero, so that the normalized density $g_0(x)\propto (a(1-x)+bx)^{d-1}$ has the same mean as $f$. Such a choice always exists. Shrinking the body toward its top endpoint by a factor $s$ gives at least $s^d$ of the volume above $1-s$. Integrating, and repeating at the bottom endpoint, puts the mean between $1/(d+1)$ and $d/(d+1)$. The family with $(a,b)=(1-\lambda,\lambda)$ has these two endpoint means and varies continuously.

The set where $f>g_0$ is an interval because $f^{1/(d-1)}-g_0^{1/(d-1)}$ is concave. If the two densities differ on a set of positive measure, equality of their integrals and first moments forces negative differences on both sides of this interval. For a convex function $\phi$, subtract its secant line through the two interval endpoints. The result is nonpositive inside and nonnegative outside. Multiplying by $f-g_0$ and integrating proves

$$\mathbb E[\phi(X)]\le\int_0^1 \phi(x)g_0(x)\,dx.$$

The same proof works on any enclosing interval for which the comparator exists. Zeros outside the true support introduce no additional positive interval. The inequality is known as convex order.

Write $m=1-M$ and let $q$ be the comparator’s $M$-quantile. For any retained region $A$ of volume fraction $m$, normalized integrals satisfy

$$\int_A X\le mq+\mathbb E[(X-q)_+]\le mq+\int (x-q)_+g_0(x)\,dx=\int_q^1 xg_0(x)\,dx.$$

Dividing by $m$ gives the claimed extremum. It is attained by a frustum whose parallel sections are copies of one fixed $(d-1)$-dimensional convex body scaled by the affine factor $a(1-x)+bx$, retaining its top slab above $q$. The frustum and slab work for every retained fraction.

## The affine displacement bound and missing mass

In a direction $u$ let $H=\max_{x\in P}|u\cdot x|$. On $[-H,H]$ we can use the uniform comparator, whose mean is zero. Its top fraction $1-M$ has centroid $MH$. Hence $u\cdot g\le MH$ for every $u$, proving the affine inclusion and (1). Cylinders realize equality in the axial bound using $H$. Thin cylinders approach equality for the circumradius version.

For a homogeneous solid with a unique strictly unstable corner $p$, choose any uphill tree to that corner and set $L(x)=p\cdot x/|p|^2$. The hull of all vertices through the first, second or third tree level has mean $L$ at least $1/4$, $5/32$ or $1/16$, respectively, if it is full-dimensional. This follows by triangulating from $p$ and bounding its other three vertex projections by their angular depth estimates. Thus **more than 25%, 15.625% or 6.25%**, respectively, of the entire volume lies outside these hulls, with any finite number of corners. To see strictness, the negative support is greater than $-1$ for a finite tree and the positive support at $1$ consists of the single corner $p$. The projected density is strictly below the uniform density near both ends of $[-1,1]$. The secant argument is then strict for the hinge at every interior quantile. The earlier distinct-tetrahedron estimate gives stronger bounds when the solid has ten corners. [Angular proof and ten-corner bounds](shallow-hull-tetrahedra.md)

For connected sets of seven or eight corners the earlier displacement certificates provide $D_7=432$ and $D_8=11025$. Let $K$ be the hull of the chosen corners. When the unstable corner belongs to $K$, the existing estimate $\sqrt{3D_n}\,|g_K|>2(R-|g_K|)$ and (1) give $M>2/(2+\sqrt{3D_n})$. When the unstable corner need not belong to $K$, the same width argument as in the earlier paper gives $M>4(1-M^{1/3})/(3\sqrt{2D_n})$. Lower-dimensional hulls leave the full volume outside. [Exact displacement theorem and width argument](connected-core-volume.md)

| Corners in the connected set | Missing volume | If the unstable corner is selected |
|---:|---:|---:|
| 7 | More than 3.1% | More than $1/19$, about 5.26% |
| 8 | More than 0.724% | More than 1.0875% |

The verifier checks these roundings exactly. It also integrates the squared-affine density for an asymmetric enclosing interval in dimension three and checks independent ten-corner bounds of 40%, 29.7% and 15.6% for the first three tree levels. Run `python -B -S e17dual_trimmed_centroid.py` from the extracted archive. [Exact arithmetic and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-retained-centroid-frustum.zip)
