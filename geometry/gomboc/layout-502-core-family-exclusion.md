# A complete two-parameter family with three unstable corners

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

A subsequent proof establishes two unstable corners throughout this family under every invertible affine transformation. The result below additionally identifies three particular unstable corners in the stated original coordinates. [Unrestricted affine-family exclusion](layout-502-unrestricted-affine-family.md)

**Every realization of layout 502 over the specified seven fixed integer corners can balance unstably on corners 6, 7 and 8.** Allow an arbitrary invertible affine transformation whose largest singular value is at most $5/4$ times its smallest. Corners 6 and 8 are still both strictly unstable for every member. Consequently this entire family, including its stated distortions, is excluded from the Gömböc prize. Other seven-corner cores and larger distortions remain open.

## Bounding all three moving corners

Write $K$ for the marked integer bipyramid in the companion note. The complete set of parameters of the fixed-core family is $0<\alpha<56\,244/37\,297$ and $0<u<\infty$. As $u$ ranges over this interval, the scaled corner-1 volume $s$ runs from $6/13$ down to zero and the scaled corner-3 volume $t$ runs from zero up to $13/150$. Let $z_0,z_1,z_3$ denote $\alpha,s,t$ divided by their respective upper bounds. For $i=0,1,3$, the corner is $x_i=x_{h_i}+z_i d_i$, with $h_0=4$, $h_1=7$, $h_3=9$ and fixed rational displacements $d_i$. The proof checks the larger box $[0,1]^3$. Only points on the original two-parameter family need correspond to physical solids. [Coordinates, parameter formulas and facet conditions](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layout-502-realizations.md)

The core is the union of five fixed tetrahedra around its tip-to-tip diagonal. Join it to the three corner tetrahedra specified in the chart. Use six times physical volume as weight, so the weights of the five fixed tetrahedra are constants and the three remaining weights have the form $c_i z_i$ with $c_i>0$. For each of the eight tetrahedra write $w_T$ for its weight. Define the scalar $V=\sum_T w_T$ and the vector $M=\sum_T w_T\sum_{i\in T}x_i$. On the physical family the volume centroid is $g=M/(4V)$. The function $V$ is affine, and $M$ is polynomial of degree at most two.

## Exact verification of the edge signs

For every edge from one of the three marked corners $i$ to a neighboring corner $j$, write $D_i=4Vx_i-M$ and $e=x_j-x_i$. At the edge from 7 to 1 use $e=d_1$, removing the positive factor $z_1$ throughout the physical family. The strict sign $D_i\cdot e<0$ then suffices along each incident edge. Incident edge rays generate the tangent cone, so these signs imply strict unstable equilibrium at $i$.

For a linear transformation $A$ the comparison becomes $D_i^{\mathsf T}G e$ with $G=A^{\mathsf T}A$. For each edge, the checker computes the six coefficient polynomials of this expression in the six independent entries of the symmetric matrix $G$. It converts the polynomials to the tensor Bernstein basis on $[0,1]^3$, with matched degrees in each coordinate. In one variable a monomial $x^h$ has degree-$d$ Bernstein coefficients $\binom{k}{h}/\binom{d}{h}$, zero if $k<h$. The three-variable coefficients are the products of these factors. All basis functions are nonnegative and sum to one.

At each Bernstein index let $m$ be the coefficient of $D_i\cdot e$ and let $L$ be the sum of the absolute values of the six coefficients multiplying the entries of $G$. Every $m$ is strictly negative. For the normalized metric $G=I+E$, every metric deviation having $\max_{i,j}|E_{ij}|<-m/L$ preserves the negative coefficient. Taking the least ratio over all incident edges and indices gives these lower bounds on the admissible entrywise changes.

| Corner | Exact minimum $-m/L$ |
|---|---|
| 6 | $14\,528\,523\,609\,295\,070/62\,486\,593\,198\,510\,063$ |
| 7 | $3\,231\,665\,033\,245\,366/4\,954\,388\,042\,858\,127\,631$ |
| 8 | $4\,562\,559\,118\,716\,964/12\,378\,278\,479\,431\,463$ |

Normalize $G$ by dividing by the midpoint of its largest and smallest eigenvalues. If the singular-value ratio of $A$ is at most $5/4$, the operator norm of $E$ is at most $9/41$. Every matrix entry has absolute value bounded by the operator norm, and $9/41$ lies strictly below both tabulated tolerances for 6 and 8. This proves their strict instability for the whole distorted family, including the distortion endpoint. At $G=I$ all three corners satisfy the strict inequalities.

Run `python -B -S e17dual_502_chart_equilibrium.py` from the extracted archive with assertions enabled. The replayer checks the parameter rectangle and the equilibrium bounds using exact rational arithmetic.

The 25,337-byte archive has SHA-256 `74ca1acbef4716dbddf9ec3ba9bf37bbb53c3261140a1d654c1001731c898f4e`. [Proof and exact replayer](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-502-core-family-exclusion.zip)
