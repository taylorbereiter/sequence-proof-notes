# Strict covariance bounds outside pyramids

Research directed by Taylor Bereiter (@taylorbereiter). Proof with OpenAI Codex. December 1, 2026. Research note awaiting external mathematical review.

Let $P$ be a three-dimensional convex polyhedron, let $X$ be uniform on its volume, and suppose $\mathbb E X=0$. If its volume covariance is the identity, then every vertex $a$ satisfies $|a|\le\sqrt{15}$. Equality at a vertex forces $P$ to be a pyramid with apex $a$.

Triangulate every facet that omits $a$. Coning those triangles to $a$ decomposes $P$ up to sets of volume zero. Choose one tetrahedron with probability proportional to its volume, and draw $Y$ uniformly on its triangular base. Independently draw $T$ with density $3t^2$ on $0<t<1$. The point $(1-T)a+TY$ is uniform in the selected tetrahedron, by the quadratic scaling of parallel cross-section area. The mixture therefore has the distribution of $X$.

The mean-zero condition and $\mathbb E T=3/4$ give $\mathbb EY=-a/3$. For any unit vector $u$, conditional variance with respect to $T$ gives

$$\operatorname{Var}(u\cdot X)=\frac{(u\cdot a)^2}{15} +\frac35\operatorname{Var}(u\cdot Y).$$

Here $\mathbb E T^2=3/5$ and $\operatorname{Var}(T)=3/80$. Isotropy makes the left side one. Take $u=a/|a|$. If $|a|=\sqrt{15}$, then $u\cdot Y$ is constant almost surely. Each triangular base has positive selection probability, so each entire triangle lies in the same plane perpendicular to $u$. All nonincident facets consequently form one supporting facet. The fan decomposition now expresses $P$ as the convex hull of that facet and $a$, a pyramid.

For a nonpyramid in isotropic position the outer radius is thus strictly below $\sqrt{15}$. Its inner radius is at least $\sqrt{5/3}$ by Theorem 4.1 of Kannan, Lovász and Simonovits. The ratio of its centered radii is strictly below three. [Original theorem, p. 552](https://www.renyi.hu/~miki/KannanLovSimIso.pdf#page=12).

Whitening preserves the face lattice. The [homogeneous pyramid dichotomy](pyramids.pdf) implies that any homogeneous polyhedron with one stable face and one unstable vertex is a nonpyramid. The [covariance bounds](affine-spectral-covariance.md) therefore sharpen to

$$d_1/d_2<3,\qquad d_2/d_3<3,\qquad \kappa(P)/3<d_1/d_3<9,\qquad \kappa(P)<27.$$

These strict inequalities follow for any proposed seventeen-edge solution even independently of the pyramid dichotomy, since a pyramid over a $k$-gon has $2k$ edges. A lower bound $\kappa(P)>9/2$ then requires $3/2<d_1/d_3<9$.

## Reproducing the covariance test

Run `python -B check_volume_covariance.py planes.json` alongside `all_pairs_verify.py`, supplying integer halfspaces with positive offsets. The checker decomposes the body into tetrahedra and calculates the volume covariance using rational arithmetic. It encloses the three eigenvalues after normalizing by their sum. Its output records each ratio as `[lower, upper, scale]`, meaning $\mathrm{lower}/\mathrm{scale}\le d_i/d_j <\mathrm{upper}/\mathrm{scale}$. The published 278-edge example with canonical geometry digest `45a447aae02c70ffc4eec0ca192e8496d75e6e30e6e45b4655aed892d6ddba1d` gives

| Ratio | Lower bound | Strict upper bound |
| --- | ---: | ---: |
| $d_1/d_2$ | 1.35885250 | 1.35885251 |
| $d_2/d_3$ | 1.20293136 | 1.20293137 |
| $d_1/d_3$ | 1.63460629 | 1.63460630 |

For a tetrahedron with one vertex at zero and other vertices $a,b,c$, put $s=a+b+c$. Its uniform mean is $s/4$, and its raw second moment is $(ss^{\mathsf T}+aa^{\mathsf T}+bb^{\mathsf T}+cc^{\mathsf T})/20$. After summing by volume weights and subtracting the outer product of the mean, the checker rounds each entry of the trace-normalized covariance down to a dyadic grid. The error in spectral norm is at most three grid units by the row-sum bound. Descartes' rule counts the positive roots of the translated real-rooted characteristic polynomial exactly, so integer bisection encloses each eigenvalue of the rounded symmetric matrix. Adding the three-unit perturbation bound and taking outward integer square roots gives the displayed enclosures. [Covariance checker](check_volume_covariance.py).
