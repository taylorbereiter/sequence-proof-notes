# Shared edge weights on a polyhedron and its polar

Research directed by Taylor Bereiter. Derivation, implementation and exact arithmetic by OpenAI Codex. An additional proof check of the polar product and polygon triangulation was performed with Google Antigravity. December 3, 2026. External mathematical review is pending.

Take a bounded convex three-dimensional polyhedron $P$ with the origin in its interior. Write its actual facets as $q_i\cdot x\le1$, so the $q_i$ are the vertices of the polar $Q$. The positive edge weights below are the classical reciprocal-polytope stresses, here normalized by volume. We use them to restrict which balances can occur on a uniform solid. [Izmestiev, *The Colin de Verdière number and graphs of polytopes*](https://arxiv.org/abs/0704.0349)

### Balancing two neighboring walls

Write $V$ for the volume of $P$, $A_i$ for the area of wall $i$, and $H_i=1/|q_i|$ for its height above the origin. Its pyramid occupies the fraction $b_i=A_iH_i/(3V)$ of the solid. For adjacent walls, let $L_{ij}$ be the length of their common edge and put

$$
w_{ij}=\frac{L_{ij}}{6V|q_i\times q_j|},\qquad k_{ij}=w_{ij}/b_i.
$$

For every point $x$ in wall $i$, the triangle with apex $x$ and base the common edge has area fraction $k_{ij}(1-q_j\cdot x)$ in that wall. Indeed its height is $H_j(1-q_j\cdot x)/\sin\theta_{ij}$, with $\theta_{ij}$ the angle between the outward normals. The triangles partition the wall. Their area fractions therefore sum to one for all $x$ in its plane, by affine continuation. Comparing linear parts and the constant term gives

$$
\sum_{j\sim i}w_{ij}(q_i-q_j)=b_iq_i.
$$

The same $w_{ij}=w_{ji}$ occurs at both ends. This gives a way to constrain two adjacent walls together even when both have more than three sides.

### Omitting any two sides

Suppose $-P/3\subseteq P$. This holds for a uniform three-dimensional solid centered at its volume centroid, and the inclusion gives $-Q/3\subseteq Q$ by polarity. Then for any two different sides $e,f$ of wall $i$,

$$
\sum_{j\sim i,\ j\notin\{e,f\}} w_{ij}\ \ge\ b_i/4.
$$

Here the side labels name the neighboring walls. Mark the two omitted boundary edges of the polygon. In a triangle, match the entire triangle to the unmarked side. In a polygon of four or more sides, choose the endpoint of the first marked edge that is off the second marked edge and has an unmarked adjacent side. Clip off the triangle formed by the marked edge and that adjacent side, and match the triangle to the adjacent side. In the smaller polygon mark the cut diagonal and the second original mark. Induction gives a triangulation with each triangle matched to a distinct unmarked original side. Each triangle has area fraction at most $4k_{ij}$, because $q_j\cdot x\ge-3$ at its opposite vertex. Sum the fractions. In particular at a four-sided wall every pair of its edge weights has sum at least $b_i/4$. [Earlier trivalent restrictions](triangular-wall-shortcuts.md)

### What polarity adds

If the endpoints of the physical edge are $a,b$, its dual edge joins $q_i,q_j$. The perpendicular feet of the origin on these two infinite edge lines are reciprocal vectors. To see this, write $p$ for the physical foot. Both endpoints pair to one with both normals. Thus $p\cdot q_i=p\cdot q_j=1$, and $p$ lies in the span of the normals because it is perpendicular to $a-b$. The point $p/|p|^2$ is in that span and pairs to one with $p$, so it lies on the line of $q_i,q_j$. Its perpendicularity to $q_i-q_j$ identifies it as the other foot. Taking lengths gives

$$
|a\times b|\ |q_i\times q_j|=|a-b|\ |q_i-q_j|,\qquad
w_{ij}(P)w_{ab}(Q)=\frac1{36\operatorname{vol}(P)\operatorname{vol}(Q)}.
$$

In rational coordinates one can avoid square roots altogether. Up to edge orientation,
$6V w_{ij}(q_i-q_j)=a\times b$. The replay tests this formula, the vector balance at every wall and vertex, and the common polar product on all **278 edges** of the published qualifying solid. A centroid-centered square pyramid checks the two-side bound for a nonsimple vertex as well as for a quadrilateral wall. The 278-edge test uses the interior origin supplied in the coordinate file for the origin-independent statements. [Qualifying solid and verifiers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

### Exact tests in the seventeen-edge census

The supplement combines three necessary conditions. Four vertices in cyclic order on the same wall have intersecting diagonals. A vertex and its complete cyclic list of neighbors obey the wall area identities in the polar. Adjacent complete lists must share one edge weight. The verifier rebuilds these conditions for the indicated rooted tree and proves infeasibility by integer positive-definiteness tests. It matches the resulting patterns against actual incidences in the fixed atlas. A proof for a restricted interval on each diagonal excludes a marked assignment only when the union of proved boxes covers the whole parameter square. Every partial proof remains available for inspection. [Earlier quadrilateral identities](ten-arrow-triangular-rest.md) · [Starting census](526-layout-shape-census.md) · [Code, proofs and exact examples](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-polygon-edge-weights.zip)

Of 94,084 starting assignments, **8,263 are excluded** across 523 layouts. The three tests cover 5,326 assignments by diagonal crossings, 3,134 by complete neighbor cycles and 807 by a shared edge weight, with overlaps. The exact replay checks 212 certificates and 4,725 positive-definiteness tests. Twenty complete incidence patterns exclude assignments. Another 119 diagonal patterns have partial certified regions.

One explicit restriction applies to 3,946 marks in the starting census. Suppose the polar tree is a path whose root has a six-step arm and a two-step arm. Label the resting face 0 and the faces along the six-step arm 1 through 6. If vertices 0, 1, 5 and 6 of the polar appear in that cyclic order on a common wall of the polar, the two diagonals meet **strictly past the midpoint on both**, measured from 0 on the 0–5 diagonal and from 1 on the 1–6 diagonal. Three closed half-by-half parameter boxes are infeasible. A crossing in the fourth box is only a necessary condition. The overall project bounds remain **17 through 278 edges**.

The proof archive has SHA-256 `43580665e585d43be25b712dd45c99cc0a8debde782ad95f09223758868adc23`.
