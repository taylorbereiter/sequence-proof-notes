# Every proper vertex subset changes the centroid of the 278-edge witness

Research directed by Taylor Bereiter with OpenAI Codex. December 2026. Research note awaiting external mathematical review. The witness descends from Tancredi Schettini Gherardini’s construction. His MIT license accompanies the coordinates. [Original construction](https://arxiv.org/abs/2609.07827) · [278-edge witness](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

**Theorem.** Let $P$ be the supplied rational homogeneous polyhedron with 152 vertices, 128 faces and 278 edges. The convex hull of every proper vertex subset which spans three dimensions has a different uniform volume centroid. Even the third coordinate of the centroid changes in the supplied coordinate system. The theorem allows arbitrary simultaneous deletions and all changes of face structure they produce. It gives no minimum displacement or exclusion for a differently centered qualifying solid.

## The denominator bound

Write each rational vertex in primitive homogeneous coordinates $(a_i,b_i,c_i,d_i)$ with $d_i>0$. For a retained set $I$ let $L_1$ be the least common multiple of its denominators and $L_3$ the least common multiple of the products $d_i d_j d_k$ over distinct triples. Triangulate each face of its hull $K$, orient the surface outward, and cone each triangle to the coordinate origin with signed volume. The identities

$$T=6\operatorname{vol}(K)=\sum_{(i,j,k)}\det(x_i,x_j,x_k),\qquad
4Tg(K)=\sum_{(i,j,k)}\det(x_i,x_j,x_k)(x_i+x_j+x_k)$$

show that $A=L_3T$ is a positive integer and $4L_1 A g(K)$ is integral. These formulas also hold when the coordinate origin lies outside $K$, by oriented tetrahedral integration.

The reduced denominator $D$ of the original third centroid coordinate has 34,293 binary digits. Retaining that coordinate requires $D/\gcd(D,4L_1)$ to divide $A$. Since $T\le 6\operatorname{vol}(P)$, the state capacity $H(I)=L_3(I)\gcd(D,4L_1(I))$ must satisfy $6\operatorname{vol}(P)H(I)\ge D$.

Let $J$ be the full list of vertices. For each vertex define the positive integer $w_i=H(J)/H(J\setminus\{i\})$. For any set $B$ of discarded vertices,

$$\prod_{i\in B}w_i\le H(J)/H(J\setminus B).$$

To see this prime by prime, the valuation of $L_3$ is the sum of the three largest retained denominator valuations. The decrease caused by deleting a particular entry cannot diminish after other entries have been removed. For the gcd factor, the relevant valuation is the largest entry plus the valuation of 4, truncated at the valuation of $D$. Its decrease also cannot diminish when competing entries have been removed. Summing the decreases proves the product bound. The checker computes the capacities with integer gcds, without factoring $D$.

Consequently $\prod_{i\in B} w_i\le 6\operatorname{vol}(P)H(J)/D$. This single inequality forces 34 specified vertices to remain and rules out removing eight or more. Enumerating its remaining integer products gives the following counts.

| Vertices omitted | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Subsets requiring geometry | 1 | 118 | 4,312 | 29,201 | 49,483 | 22,177 | 2,215 | 23 |

## Checking the 107,529 proper subsets

A catalogue of 720 candidate supporting planes reduces each surface calculation to small integer updates. Each plane is defined by three original vertex labels and an orientation. The checkers evaluate every original vertex exactly against each plane. For any given omission set, a plane supports the retained hull precisely when all its outside vertices have been omitted and at least three noncollinear vertices of its plane remain. Its polygon then consists of its retained coplanar points in cyclic order. All original vertices are extreme, so every subset of such a polygon inherits this order.

Completeness is checked afresh for every omission set. Only true, maximal supporting polygons enter the surface. Each of their edges is a genuine ridge. At most two distinct true facets can meet there. The checkers verify that every listed ridge has both incident faces. At least one original facet has ten or more corners, so the list remains nonempty after at most seven deletions. Four affinely independent points among the 34 compulsory vertices guarantee full dimension. Connectedness of the actual facet adjacency graph now proves that the list is the whole boundary. No assumption about the completeness of the plane catalogue is needed.

One implementation integrates about the coordinate origin and checks cancellation of oriented edge coefficients, encoded with distinct powers of two. The coefficients of true, outward-oriented facets lie in $\{-1,0,1\}$ on each ridge. A second implementation integrates from a compulsory retained vertex, orders each supporting polygon by angle, and uses undirected ridge parity. It compares the third-coordinate moment modulo $1{,}000{,}000{,}007$. Every denominator used in the modular calculation is invertible. In each proper subset the residue is nonzero. The unmodified polyhedron gives the expected zero. The first implementation independently detects a nonzero first-coordinate residue on all the proper subsets left by the denominator bound, at each of two primes.

## Pruning with a small displacement of the reference point

Separate geometric certificates allow a pole near the original volume centroid $c_0$. They require the depth condition $-(K-c)/3\subseteq K-c$, which holds for a uniform three-dimensional body at its own centroid. It is equivalent to the same inclusion for its polar about $c$.

- If the hull of any subset of the 152 original vertices has just one strictly unstable corner and $\|c-c_0\|_\infty\le 1/4096$, that corner is the original unstable vertex. At least 59 vertices must remain. The data identify 54 compulsory vertices and five disjoint pairs from each of which at least one further vertex is required.
- If a bounded intersection of any subset of the 128 original halfspaces has just one strictly stable face and $\|c-c_0\|_\infty\le 1/1024$, its stable face has original index 0 or 91. At least 55 original walls must remain. The data identify 53 compulsory walls and two further disjoint pairs.

For either test use centered vertices $x_i$ of the body under examination, or centered polar vertices when examining its faces. An arrow $i\to j$ is allowed if $x_i\cdot(x_j-x_i)\ge0$. It strictly increases squared radius for distinct points. Every vertex except a single strictly unstable root must have such an arrow to another vertex, since its tangent cone is generated by its incident edges. Thus every selected label must reach the root. The checker allows a superset of arrows by retaining a comparison whenever its upper bound anywhere in the entire pole cube is nonnegative. Discard labels that cannot reach the proposed root. If $-x_i/3$ lies strictly outside the convex hull of even the remaining possible labels, $i$ also must be discarded. Integer separating directions certify these exclusions throughout the cube. A set contained in an affine plane cannot span a qualifying body. Affine coplanarity of the polar labels is preserved under recentering, which applies the invertible homogeneous transformation $(n,h)\mapsto(n,h-n\cdot c)$. Exhaustion over roots, omitted labels and the specified pairs proves the two assertions.

## Restoring a centroid by adding one new point

For any full-dimensional compact convex polytope $K$ in $\mathbb R^d$ and any prescribed $c$, there exists a point $p$ for which $\operatorname{conv}(K\cup\{p\})$ has uniform centroid $c$. If $c$ differs from the centroid of $K$, such a point lies outside $K$. The equilibrium counts of the new body require separate verification.

Translate coordinates so $rB\subset K\subset RB$, with $r>0$. Write $V=\operatorname{vol}(K)$ and let $T$ be the volume added by $p$. The added volume is a union, up to boundaries, of pyramids from $p$ to the visible facets of $K$. Each pyramid centroid is $(p+d g_F)/(d+1)$ where $g_F$ is the facet centroid. Hence the new centroid has the form $C(p)=Tp/((d+1)(T+V))+y$ with $\|y\|\le R$. The hull contains the cone over the radius-$r$ central disk perpendicular to $p$, so $T+V\ge \operatorname{vol}_{d-1}(rB^{d-1})\|p\|/d$. In particular $T\ge V$ uniformly on every sufficiently large sphere. For an even larger sphere of radius $L>2(d+1)(R+\|c\|)$, this gives $(C(p)-c)\cdot p>0$ throughout its surface.

The centroid map is continuous. If $C(p)$ never equaled $c$ anywhere in the closed radius-$L$ ball, the continuous self-map $p\mapsto-L(C(p)-c)/\|C(p)-c\|$ would have a fixed point by Brouwer’s theorem. That point would lie on the sphere with negative dot product, a contradiction. The same existence statement extends to compact convex bodies of positive volume by outer polytope approximation, using uniform inner and outer radius bounds and continuity of volume centroids.

For a single visible facet of area $A$ in three dimensions, write its plane as $n\cdot x=b$ for a unit outward normal, place the target at zero and let $m$ be the original centroid. If $t$ is the volume added, the candidate satisfies $p=-3g_F-4Vm/t$ and $t^2+(4Ab/3)t+(4AV/3)n\cdot m=0$. Its visibility inequalities must also be checked. For several visible facets the moment contributions add.

The reproduction archive contains the integer coordinates, verified baseline reports, supporting-plane catalogue, exact graph certificates and both surface calculations. From an extracted copy use `python -B replay_all.py` with NumPy installed. [Download the archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-vertex-pruning-centroid.zip)

Reproduction archive SHA-256 is `44666edfc238b5b1400cb3d99460b54dfa39100e79b969c4858c59f68c187210`.
