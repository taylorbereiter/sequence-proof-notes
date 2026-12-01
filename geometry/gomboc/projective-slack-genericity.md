# Separating all vertex–facet slacks by a small projective change

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2, 2026. Research note pending external review.

Let a solid convex three-dimensional polytope have uniform volume centroid at the origin, vertices $x_i$, and irredundant facet equations $q_f\cdot x\le1$. Write $B_{if}=1-q_f\cdot x_i$ for its dimensionless centered slacks. Incidences have zero slack. The largest slack equals $1+s$, where $s$ is the least factor such that $-P\subset sP$.

**Theorem.** Except for a tetrahedron, every three-dimensional convex polytope has arbitrarily close projective images in which all positive centered slacks are pairwise distinct. The centroid is recomputed from the solid after each change. A particular positive slack is constant in an open family of projective changes precisely when the polytope is a pyramid, its marked vertex is the apex and its marked facet is the base. This constant equals four.

### The centroid formula

Put $z_i=(1,x_i)$, $d_f=(-1,q_f)$, $a=(a_0,b)$, $\ell_i=a\cdot z_i$, and

$$J(a)=\int_P(a_0+b\cdot x)^{-4}\,dx.$$

Take $a_0=1$ and $b$ near zero. The projective map $T_b(x)=x/(1+b\cdot x)$ has Jacobian $(1+b\cdot x)^{-4}$. If its image has volume centroid $g$, the transformed uncentered facet inequality is $(q_f+b)\cdot x'\le1$. Directional differentiation in the **four-dimensional** variable $a$ gives

$$1-(q_f+b)\cdot g=\frac{d_f\cdot\nabla J}{4J},\qquad B_{if}(b)=\frac{4J B_{if}}{\ell_i(d_f\cdot\nabla J)}.$$

Indeed the first numerator before division by $J$ integrates $(1-q_f\cdot x)(1+b\cdot x)^{-5}$. For the second formula, evaluate the uncentered new slack at $T_b(x_i)$ and divide by the new support at $g$.

### Possible symmetries of the volume formula

Triangulate $P$ into tetrahedra with its original vertices. The contribution of a tetrahedron $S$ to $J$ is $\operatorname{vol}(S)/\prod_{i\in S}\ell_i$. At $a_0=1$ this follows by applying the image-volume determinant to the four homogeneous vertex vectors. Homogeneity extends the identity. Thus the only possible poles of this rational function are the hyperplanes $\ell_i=0$. Every one is a genuine pole. Choose a supporting plane that exposes just vertex $i$, and approach its affine form $a$ with $\ell_i\downarrow0$ and all other $\ell_j$ bounded away from zero. The summands are positive, and at least one diverges.

Suppose $(Aa)\cdot\nabla J=0$ as an identity for a constant real matrix $A$. Its flow then preserves the rational function $J$. Thus $e^{tA}$ preserves its finite union of polar hyperplanes. The action is continuous, so it fixes each hyperplane separately. Consequently each $z_i$ is an eigenvector of $A^T$. The vertices affinely span space, so these eigenvectors span $\mathbb R^4$.

### Pairwise distinction

If positive slacks $(i,f)$ and $(j,h)$ agree for every $b$ near zero, the centroid formula and homogeneity give the preceding differential identity for

$$A=B_{if}d_h z_j^T-B_{jh}d_f z_i^T.$$

When $i\ne j$ and $f\ne h$, the two column vectors are independent and the two row vectors are independent. Hence $A$ has rank two. Its transpose has a two-dimensional zero eigenspace, and its other eigenspaces have total dimension two. Any one-dimensional subspace contains at most one normalized vertex $(1,x)$, and a two-dimensional subspace contains at most two extreme vertices because their normalized positions are collinear. This permits at most four vertices in total.

If just one index differs, the matrix is nonzero with rank one. Its trace vanishes since $z_i\cdot d_f=-B_{if}$. A nonzero traceless rank-one matrix squares to zero, contradicting the spanning eigenvectors. For more than four vertices this rules out every putative identity. The equalities have closed zero sets with empty interior because the functions are rational and regular near zero. Avoid their finite union. A tetrahedron does have its four positive slacks all equal four, since its centroid divides each vertex-to-opposite-plane height in the ratio three to one.

### Constant individual slacks

Suppose $B_{if}(b)=c$ on an open set. Euler's formula $a\cdot\nabla J=-4J$ gives invariance under the matrix $A=B_{if}I+c d_f z_i^T$. Its transpose has exactly two eigenspaces, $\operatorname{span}(z_i)$ and $d_f^\perp$, because $z_i\cdot d_f=-B_{if}\ne0$. All remaining vertices consequently belong to $f$. Conversely a pyramid remains a pyramid under every sufficiently small projectivity. Its uniform centroid lies one quarter of the way from the base plane to the apex, giving slack four for the apex–base pair.

### Consequences for minimizing the edge count

Suppose a realization has a strict, nondegenerate equilibrium certificate. Small projective changes preserve its incidence and those strict signs. Thus in a minimal-edge search one can impose that all positive centered slacks be distinct. Write $(i,f)$ for the unique maximizing pair and $s=B_{if}-1$. Then $-x_i/s$ lies in the relative interior of $f$, and $-q_f/s$ lies in the relative interior of the polar facet dual to $x_i$. Indeed any additional active facet or vertex would have exactly the same maximal slack.

For any nonpyramidal polytope we can also avoid the stationary loci of all positive slacks. Each is nonconstant, and its rational gradient cannot vanish on an open set. Consequently arbitrarily close realizations of a given strict equilibrium pattern admit a small interval of asymmetry factors, with unchanged maximizing labels and unchanged equilibrium count. This reduces the generality required of an impossibility proof. It gives no edge bound on its own.

The companion checker computes rational image vertices and true tetrahedral mass centroids in two controls. The rational projective parameter $(2,3,7)/101$ separates all 24 positive slacks of a cube. On a tetrahedron the four slacks are all four. Run `python -B -S projective_slack_genericity.py` in this directory. [Exact checker](projective_slack_genericity.py) · [How opposed contacts enter the edge-count problem](affine-symmetry-edge-bounds.md)
