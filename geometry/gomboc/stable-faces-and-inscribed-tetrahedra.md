# A solid with only one stable face leaves more than one fifteenth of its volume outside every tetrahedron

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2026. External mathematical review is pending.

**Theorem.** If a full-dimensional convex polyhedron of uniform density has only one strictly stable face about its volume centroid, every inscribed tetrahedron occupies strictly less than $14/15$ of its volume. Equivalently, if four points enclose at least $14/15$ of the volume, the solid can rest stably on at least two different faces. The number of unstable corners is unrestricted.

For comparison, a separate theorem bounds the tetrahedron fraction using the number of unstable corners. The two results apply to different equilibrium conditions. [Unstable-corner theorem](tetrahedral-volume-sections.md) · [Exact stable-face certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-stable-faces-tetrahedral-volume.zip)

## Four points in the polar of the solid

Let $T\subset P$ be the inscribed tetrahedron, and suppose that $\operatorname{vol}(P)/\operatorname{vol}(T)-1\le E=1/14$. Let $\lambda_i$ be its four barycentric coordinates, $g$ the physical volume centroid, $g_i=\lambda_i(g)$, and $b_i=-\min_{x\in P}\lambda_i(x)$. Each $b_i$ is nonnegative. The sharp inscribed-simplex centroid bound gives $(1-E)/4\le g_i\le(1+E)/4$. We also have $g_i\ge(1-3b_i)/4$. Indeed, the height $\lambda_i+b_i$ starts at zero and reaches a maximum $H\ge1+b_i$. Homothety of $P$ about a maximizing point places at least $(1-t)^3$ of the volume at heights $\ge tH$, giving mean height at least $H/4$. [Inscribed-simplex centroid bound](ten-percent-centroid.md)

The four outward extents share a volume budget

$$
\sum_i b_i\le E.
$$

To prove it, choose $x_i\in P$ attaining $\lambda_i(x_i)=-b_i$ for each positive $b_i$. The pyramid from the opposite face of $T$ to $x_i$ has volume $b_i\operatorname{vol}(T)$. Each interior point of this pyramid has the form $y=(1-t)a+t x_i$ with $0<t<1$ and $a$ interior to that triangular face. Then $-\lambda_i(y)/b_i=t$ whereas $-\lambda_j(y)/b_j<t$ for every other positive $b_j$, because $\lambda_j(a)>0$. The pyramids have disjoint interiors and lie outside $T$ except at their bases. Summing their volumes proves the budget.

Take the physical centroid as origin. Denote the four polar vertices of $T$ by $q_i$, so $\lambda_i(x)=g_i(1-q_i\cdot x)$. The outer tetrahedron $K=T^\circ$ contains $Q=P^\circ$. On the ray towards $q_i$, $Q$ contains

$$
w_i=\frac{g_i}{g_i+b_i}q_i,
$$

because $\max_{x\in P}q_i\cdot x=1+b_i/g_i$. Also $\sum_i g_iq_i=0$, so the physical origin in the polar tetrahedron has the original centroid's four barycentric coordinates $g_i$.

Put $K$ in the chart with vertices $v_0=(1,1,1)$, $v_1=(1,-1,-1)$, $v_2=(-1,1,-1)$, $v_3=(-1,-1,1)$. Write $p$ for the physical origin in that chart. The positive definite symmetric matrix $M$ of the physical squared distance can be scaled to trace one. Number the vertices by nonincreasing physical distance from $p$, resolving ties arbitrarily. Since the four deviations $g_i-1/4$ sum to zero and each is in $[-E/4,E/4]$, $p$ lies in the convex hull of the six points $\pm E e_j$. These are the images of the six extremes of the barycentric box section, with two high and two low coordinates.

Consider each of the 24 orders of nonincreasing $b_i$. If the one-based rank of $i$ is $k$, set $B_i=E/k$, $L_i=\max((1-E)/4,(1-3B_i)/4)$ and $\tau_i=L_i/(L_i+B_i)$. The shared budget gives $b_i\le B_i$, hence $g_i/(g_i+b_i)\ge\tau_i$. For vertices $i,j$ on opposite sides of a proposed cut, put $s=\min(\tau_i,\tau_j)$ and $v=v_{\max(i,j)}$. Each polar witness is at least the distance $s\lVert v-p\rVert_M$ from $p$.

## A disk separating two radial witnesses

Partition the four vertices into two nonempty groups. On each tetrahedral edge joining the groups choose one interior marker. In a one-against-three partition the three markers span a triangle. In a two-against-two partition the four markers form a simple boundary quadrilateral by joining consecutive markers in their common tetrahedral face. Triangulate the quadrilateral by one diagonal. Its opposite markers lie on disjoint edges, so that diagonal is in the interior of the tetrahedron except at its endpoints. When the markers are noncoplanar the two triangles meet only along this diagonal. Coplanar markers give the convex quadrilateral section of the tetrahedron. In both cases the disk separates the two vertex groups. This can also be seen by cutting the tetrahedron along the disk. Its boundary is a simple closed curve on the tetrahedral surface, and the original vertices within either group remain connected by uncut edges.

If every marker has radius less than $s\lVert v-p\rVert_M$, so does every point on the disk, by convexity on each triangle. The segment from $v_i$ towards $p$ ending at the actual radial witness $w_i$ has radius at least that of $w_i$, so the witness remains on the same side as $v_i$. The other witness lies on the opposite side. The maximum radius on each closed part of $Q$ therefore occurs strictly away from the disk. Each such maximum is a strictly unstable polar vertex. Indeed, along every incident edge any nonnegative initial squared-radius derivative would yield an immediate strict increase. A strictly unstable vertex $q$ of $P^\circ$ gives a strictly stable face of $P$ because $q/\lVert q\rVert^2$ belongs to the relative interior of its polar face. This produces the two distinct stable faces.

## Exact verification over all tetrahedron shapes

The integer certificate uses markers at fractional edge positions $1/8,2/8,\ldots,7/8$. Write $h=Mp$. For each candidate marker $z$, the difference of its squared radius from the squared witness threshold has the upper bound

$$
z^\mathsf T Mz-s^2v^\mathsf TMv-2(z-s^2v)\cdot h+(1-s^2)E^2\operatorname{tr}M.
$$

This uses $p^\mathsf T Mp\le E^2\operatorname{tr}M$. If no disk succeeds for a particular pair of witnesses, some crossing edge must have a nonnegative upper bound at every one of its seven markers. Otherwise one can choose a successful marker independently on each crossing edge. The proof branches on that necessary edge choice.

The checker also uses the given radius order, $u^\mathsf T Mu\ge0$, and $|2u\cdot h|\le E(k\,u^\mathsf T Mu+\operatorname{tr}M/k)$ for positive $k$, by Cauchy–Schwarz. In some branches it compares $u\cdot h$ with the six numbers $u^\mathsf TM(\pm E e_j)$. At least one of those numbers is as large since $p$ belongs to their convex hull before the linear map. Every terminal branch supplies a positive rational sum of the corresponding inequalities giving $-\operatorname{tr}M\ge0$.

Extract the archive and run **python -B -S replay.py** with Python 3. It rebuilds all 24 extent orders, 1,150 branching nodes and 2,620 terminal contradictions using integer and rational arithmetic. The archived proof and verifier require only the Python standard library. [Download the proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-stable-faces-tetrahedral-volume.zip)
