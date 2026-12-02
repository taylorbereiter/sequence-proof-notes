# Prescribing an unstable corner, a stable face and their radius ratio

Research directed by Taylor Bereiter. Proof development and exact computation by OpenAI Codex. December 2, 2026. Research note awaiting external mathematical review.

Let a three-dimensional convex polyhedron have its reference point at the origin in its interior. Write \(x_i\) for its vertices and \(q_h\cdot x\le1\) for the irredundant facet inequalities. For a homogeneous solid use its volume centroid as origin. Fix a vertex \(v\) and a face \(F\) with covector \(q\). An affine deformation corresponds to a positive definite metric on these coordinates.

**Theorem.** Let \(s=q\cdot v\), choose \(\lambda>0\) with \(\lambda s^2<1\), and define

\[
L=\min_{h\ni v,\,x_i\in F}q_h\cdot x_i,\qquad
H=\max_{h\ni v,\,x_i\in F}q_h\cdot x_i.
\]

There is a metric in which the designated vertex is strictly unstable, the perpendicular foot lies strictly inside the designated face, and the squared distance to that face divided by the squared radius of the vertex is \(\lambda\), **if and only if**

\[
L<\lambda s<H.
\]

This tests two local equilibrium positions. Other vertices or faces can also carry equilibria. In a prize solid the two marked features must also be the unique farthest vertex and unique nearest face. For a seventeen-edge candidate the known radius bounds give \(4/1681<\lambda<2500/67081\). The volume-centroid inclusion \(-P\subseteq3P\) implies \(-3\le s\le1\), so the theorem covers the entire required interval on every layout. [Radius bounds](ordered-radius-floor.md) · [Centroid inclusion and polarity](centered-asymmetry.md)

## Proof and reconstruction

Scale the metric \(M\) to give \(v\) unit squared radius. Put \(p=Mv\) and let \(z\) be the perpendicular foot on the face. Strictness means that \(p\) lies in the relative interior of the polar polygon \(Q_v=\operatorname{conv}\{q_h:h\ni v\}\), and \(z\) lies in the relative interior of \(F\). The contact equations are

\[
p\cdot v=q\cdot z=1,\qquad Mv=p,\qquad Mz=\lambda q.
\]

Symmetry gives \(p\cdot z=\lambda s\). The values of \(p\cdot z\) for pairs of interior points fill exactly the open interval \((L,H)\). Each such value is a positively weighted average of all corner-pair values. The two extremes are different because the direction planes of two two-dimensional polygons in three dimensions cannot be orthogonal. Interior points approach the extrema, and the parameter domain is connected.

Conversely, choose interior \(p,z\) giving the required value. Form the two-column matrices \(X=[v,z]\), \(Y=[p,\lambda q]\) and \(G=X^TY\). Its diagonal entries are \(1,\lambda\), its off-diagonal entries are \(\lambda s\), and it is positive definite. Let

\[
n=v\times z,\qquad k=\frac{p\times(\lambda q)}{n\cdot[p\times(\lambda q)]}.
\]

The denominator equals \(\det G>0\). Every admissible metric with those two contact points and this normalization has the form

\[
M=M_0+\tau nn^T,\quad M_0=YG^{-1}Y^T,\qquad
M^{-1}=K_0+\tau^{-1}kk^T,\quad K_0=XG^{-1}X^T,
\qquad \tau>0.
\]

Indeed \(M_0X=Y\). Any symmetric difference annihilating both columns of \(X\) is a multiple of \(nn^T\). The positive parameter fills the one missing direction of the rank-two positive semidefinite form, since \(k\) spans its kernel and \(n\cdot k=1\). The inverse formula may be checked on \(p,\lambda q,n\), which form a basis. For rational data a rational pair of interior contact points can be constructed whenever the strict interval test passes. Take rational interior pairs on opposite sides of the target and connect them by first moving one component and then the other. On each segment the scalar product is linear.

## Fixing the two global extreme features

For fixed \(p,z,\lambda\), the designated vertex is uniquely farthest and the designated face uniquely nearest exactly for those positive \(\tau\) satisfying the following strict inequalities for every other vertex and face respectively:

\[
x_i^TM_0x_i+\tau(n\cdot x_i)^2<1,\qquad
\lambda q_h^TK_0q_h+\frac{\lambda(k\cdot q_h)^2}{\tau}<1 .
\]

Their intersection is a single open interval, possibly empty or unbounded. Inside it, all adjacent vertex and polar-face comparisons are linear in \(\tau\) after multiplying inverse-metric comparisons by \(\tau\). Thus all additional local equilibria can also be checked along the remaining scalar parameter.

## Exact checks

On the integer reference solids for the 549 open seventeen-edge layouts, 13,489 of 49,410 marked pairs fail the local interval test for every possible affine metric in the required radius range. These include 7,926 incident and 5,563 nonincident corner–face pairs. Each layout uses one reference geometry and its affine images in these counts. No complete layout is excluded. The underlying starting solids already had an independent affine obstruction to a unique unstable corner. [Volume chart atlas](chain-chart-atlas.md) · [Earlier affine obstruction on these reference shapes](affine-peak-atlas.md)

The replay constructs both strict contacts at a prescribed rational radius ratio on every specimen, checks the inverse metric by multiplication, and independently recovers a known metric and its two unique global extreme features on all 549 specimens. Extract the archive and run `python -B -S contact_metric_check.py`. [Code, input data and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-prescribed-contacts.zip)
