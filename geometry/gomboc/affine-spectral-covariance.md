# Covariance bounds for a homogeneous self-righting polyhedron

Research directed by Taylor Bereiter (@taylorbereiter). Proof and computation with OpenAI Codex. December 1, 2026. Research note awaiting external mathematical review.

Let $P$ be a full-dimensional convex polyhedron, uniformly filled, with its volume centroid at the origin. The eigenvalues of its volume covariance matrix have square roots $d_1\ge d_2\ge d_3>0$. These are the standard deviations of one coordinate of a uniformly chosen point along the three principal axes.

**Theorem.** If $P$ has only one unstable vertex, then $d_1/d_2\le3$. If it has only one stable face, then $d_2/d_3\le3$. If both conditions hold, $d_1/d_3\le9$. More precisely, writing $\kappa(P)=R(P)/r(P)$ for the radii of the smallest enclosing and largest enclosed balls centered at the origin gives

$$\frac{\kappa(P)}{3}\le\frac{d_1}{d_3}\le9.$$

In particular, a proposed homogeneous one-stable, one-unstable solid required to have $\kappa(P)>9/2$ must satisfy $3/2<d_1/d_3\le9$. Covariance gives a necessary test of a proposed geometry. Passing it leaves the equilibrium counts to be checked.

## A plane-section bound for affine images

Let $K$ be any convex polyhedron with $0$ in its interior. Take an invertible linear map $A$ with singular values $s_1\ge s_2\ge s_3>0$ and a unit right singular vector $u$ for $s_1$. Write $h_K(u)=\max_{x\in K}u\cdot x$ and $M=\max_{x\in K\cap u^\perp}|x|$. If $AK$ has just one strict unstable vertex about $0$, then

$$\frac{s_1}{s_2}\ \le\ \frac{M}{\min(h_K(u),h_K(-u))}\ \le\ \kappa(K).$$

Indeed the image of the cutting section has radius at most $s_2M$. In each closed half, choose a point attaining its supporting height along $u$ or $-u$. Its image has radius at least $s_1 h_K(\pm u)$. If both of those numbers exceed $s_2M$, each half has a maximizer of the squared radius strictly away from the section. Each maximizer is an original vertex by strict convexity of the squared radius. Along every incident edge with nonzero direction $e$ pointing into the body, the derivative of $|x+te|^2$ at $t=0$ must be strictly negative. A nonnegative derivative would give an increase for every sufficiently small $t>0$. Thus each half contributes a distinct strictly unstable vertex, a contradiction. The last inequality follows from $M\le R(K)$ and $h_K(\pm u)\ge r(K)$.

Apply this bound to the polar $K^\circ=\{q:q\cdot x\le1\text{ for }x\in K\}$ and $A^{-\mathsf T}$. Its two largest singular values are $1/s_3$ and $1/s_2$. A strict unstable polar vertex $q$ corresponds to a strictly stable original face. In fact strict descent toward every adjacent polar vertex puts $q/|q|^2$ in the relative interior of its corresponding face. To see this, the incident edge directions generate the full feasible cone at $q$, so $q\cdot(q'-q)<0$ holds at every other polar vertex $q'$. The point $q/|q|^2$ then satisfies the corresponding facet inequality strictly for all $q'\ne q$. The converse follows from the same inequalities. The two polar bodies have the same centered radius ratio. Therefore one stable face of $AK$ gives $s_2/s_3\le\kappa(K)$. This argument measures the polar about the original polarity center.

Together the inequalities give $s_1/s_3\le\kappa(K)^2$ for every affine image having one stable and one unstable equilibrium, with the reference point transformed along with the body. Translations have no effect on the result.

## Whitening and covariance

Let $C$ be the volume covariance of $P$. Set $K=C^{-1/2}P$. The mean of the uniform distribution on $K$ is zero and its covariance is the identity. Theorem 4.1 of Kannan, Lovász and Simonovits gives $\sqrt{5/3}\,B\subseteq K\subseteq\sqrt{15}\,B$ in dimension three, hence $\kappa(K)\le3$. [*Isoperimetric Problems for Convex Bodies and a Localization Lemma*, Discrete & Computational Geometry 13 (1995), p. 552](https://www.renyi.hu/~miki/KannanLovSimIso.pdf#page=12).

Now $P=C^{1/2}K$, and the singular values of $C^{1/2}$ are exactly $d_1,d_2,d_3$. The plane-section result gives the two adjacent bounds and their product. Also $R(P)\le d_1R(K)$ and $r(P)\ge d_3r(K)$, implying $\kappa(P)\le3d_1/d_3$. This proves the stated lower bound. The same argument gives $\kappa(P)\le27$ under both equilibrium assumptions.

The covariance is intrinsic to the physical shape up to translations, rotations and uniform scale. General affine transformations can change its eigenvalue ratios and the equilibrium counts. Whitening is used here solely to prove the bounds for the original physical shape.
