# Exactly 25 seventeen-edge layouts admit one exceptional nontriangular face

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review.

**Of the 633 layouts for a convex polyhedron with ten corners and seventeen edges, exactly 25 have a realization in which every nontriangular face except at most one has half-turn symmetry.** Each of the 25 also has an integer-coordinate realization with exactly one exception. A face has this symmetry when turning it through 180 degrees about a point in its own plane preserves it. For a quadrilateral, this is equivalent to being a parallelogram.

The classification concerns shape alone. In the homogeneous prize class, independent equilibrium exclusions reduce the 25 to **at most 14 possible layouts**. Two of those layouts have two possible choices for which face breaks the symmetry. For each, we eliminate one choice by proving that every uniformly filled realization has **at least two strictly unstable corners**, for any lengths and angles consistent with the marked faces. This reduces the number of remaining choices of layout *and* exceptional face from 18 to 16; the number of remaining layouts is still 14. [Earlier classification and equilibrium prerequisites](seventeen-edge-central-faces.md) · [Unrestricted seventeen-edge census](small-face-seventeen.md)

## Which layouts survive each test?

| Test | Layouts | Choices of layout and exceptional face |
|---|---:|---:|
| Earlier test on the oriented faces | At most 39 | 50 |
| All cyclic triples on each face | Exactly 25 | At most 35 |
| Also require compatibility with the earlier equilibrium exclusions | At most 14 | At most 18 |
| Also exclude two marked geometries by the true volume centroid | At most 14 | At most 16 |

The 25 types are 104, 105, 106, 122, 136, 157, 173, 179, 186, 187, 188, 235, 236, 298, 299, 300, 377, 398, 446, 450, 452, 453, 468, 501 and 533. Within this list the 14 equilibrium candidates are 136, 173, 235, 236, 298, 299, 300, 377, 398, 446, 450, 468, 501 and 533. None has been shown to qualify.

The first test used the first three cyclic corners of each face. Any three distinct corners listed in cyclic order have the same orientation on that face. Taking every such triple adds strict determinant inequalities against each off-face vertex. As in the earlier proof, the coordinates satisfying the midpoint equations for all centrally symmetric faces have the form $x_v=A t_v$. The determinant inequalities are linear in the three-column minors of $A$. After the coplanarity equations are eliminated, 15 further choices have positive integer combinations of strict inequalities that sum identically to zero.

For every remaining layout, the verifier starts from ten integer triples. It reconstructs the supporting planes from every noncollinear triple, checks that three independent supporting planes meet at each reported corner, and obtains the edges by intersecting facets. Reflecting each nontriangular polygon's corners through their mean verifies its actual symmetry. This proves attainment of all 25 types. [Integer coordinates, exact certificates and independent checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-one-exception-volume-classification.zip)

## Two possible shapes that cannot have a unique unstable corner

Both marked cases have four triangles, four quadrilaterals and a hexagon. The following cycles give the faces in the atlas numbering. Each string lists the vertex labels around a polygon. The exceptional face is bold.

| Layout | Facets in order | Exceptional face |
|---|---|---|
| 236 | 081, 187, 0328, 017543, 789, **2698**, 2346, 4596, 579 | 5 |
| 533 | 076, **0698**, 167, 0827, 3489, 1596, 172435, 284, 395 | 1 |

Each case has genuine convex realizations. In particular, the checker constructs and audits an integer example for the specified choice of face. The impossibility statement concerns every realization with those symmetries, including all invertible affine images.

### Recovering the true centroid from signed volumes

Fix vertex zero as a temporary origin. In both cases the physical face midpoint equalities give four scalar basis functions on the ten vertices. Let $t_v$ be their values, so the physical vertices are $A t_v$ for a $3\times4$ matrix $A$. Coning the faces not containing vertex zero to that vertex gives a fixed tetrahedralization. The signed six-volume $V_T$ of each tetrahedron is linear in the three-column minors of $A$. Take the global orientation so all off-face heights of cyclic triples are positive.

After facet coplanarity, the compatible determinant vectors lie in a cone with three independent generating rays $r_i$. This assertion can be checked without trusting a numerical cone enumeration. All three rays obey every supporting inequality, and for each ray a supporting inequality vanishes on the other two and is positive on that ray. These three inequalities force the coordinates of any physical vector in the ray basis to be positive. Write them as $\lambda_i>0$.

For a facet $f$, let $H_{fv}$ be the nonnegative signed six-volume of its first cyclic triple with vertex $v$. It is proportional to the height above that face. The height of the volume centroid is

$$
H_{fg}=
\frac{\sum_T V_T\sum_{v\in T}H_{fv}}{4\sum_T V_T}.
$$

Thus the opposite-support ratio for a fixed face and vertex is $H_{fv}/H_{fg}-1$. For an upper bound $b$ it suffices to expand

$$
(1+b)\sum_T V_T\sum_{v\in T}H_{fv}-4H_{fv_*}\sum_T V_T
$$

for the selected vertex $v_*$, checking that every coefficient in the products $\lambda_i\lambda_j$ is nonnegative. The checker proves the global bound $s=27/13$ on all face-vertex ratios for both marked cases. In particular, with the centroid now at zero, $-P/s\subseteq P$.

### Restricting the possible uphill paths

Let $a$ be the sole strictly unstable corner, necessarily the unique farthest corner. Define $b_a$ as the maximum opposite-support ratio over all facets at this marked corner. Then $-a/b_a\in P$. On a facet containing this point there is a vertex $w$ satisfying $a\cdot w\le-|a|^2/b_a$, by taking a convex combination on the facet. From $w$ there must be an uphill path along edges to $a$. At any vertex $x\ne a$, failure of strict instability supplies a neighbor $y$ with $x\cdot y\ge |x|^2$. Each step increases the endpoint radius and cannot return to an earlier vertex.

For precision, $b_a>27/16$ is necessary in both marked cases. Otherwise begin the path at $-a/(27/16)$, choosing an uphill first vertex, and use at most ten vertex endpoints. A step turning through angle $\theta$ increases radius by a factor at least $\sec\theta$. Nine steps cannot cover the angle $\pi$ within a radial budget of $27/16$. If all ten endpoints are visited, take an equator point $p$ of the path with direction $u$. Since $-p/s\in P$, a vertex has direction $w'$ with $u\cdot w'\le-1/[s(27/16)]$. That vertex is visited. The angular distance between $u,w'$, the equatorial distance from a pole to $u$, and the minimum angular distance from $w'$ to either pole force total turn at least $\pi+2\arcsin(1/[s(27/16)])$. Jensen's inequality for $\log\sec$ contradicts the same radial budget with ten steps. [Angular argument](centered-asymmetry.md)

The quadratic ratio tests leave only vertices 3 and 4 in layout 236, or 3 and 5 in layout 533, as possible peaks. For either peak, any facet containing $-a/b_a$ must have ratio greater than $1.651$ at that peak; this weaker rational cutoff is already sufficient to restrict the starting facets to 1 or 4 in layout 236, and 0 or 3 in layout 533. Take the actual first vertex $w$ from the chosen facet. The weaker start at $-a/s$ also satisfies the uphill-step inequality to $w$. A path with at most six segments from this opposite point cannot turn through $\pi$ within the ratio $27/13$. Enumerating all simple paths with at least seven vertex endpoints, with these starts and ends, gives 289 paths for layout 236 and 455 for layout 533.

### Coupling the position metric to the same volume data

Append a coordinate one to $t_v$ and denote the result by $u_v$. After translation to the true centroid, the physical position of vertex $v$ is $B u_v$, where the first four columns of $B$ are those of $A$. Use the Gram matrices $G_i=\lambda_i B^\mathsf{T}B$. For each ray, set

$$
m_i=\sum_T V_T(r_i)\sum_{v\in T}u_v .
$$

Integration over the tetrahedra gives $\sum_i G_i m_i=0$. There is also a column-dependence equation. The alternating three-column minors of four physical columns give a vector annihilated by those columns. Extend its four coefficients by a zero for the translation column, and let $d_i$ be this vector evaluated at ray $r_i$. Then $\sum_i G_i d_i=0$. This couples all rays through the positions of a single physical solid and its actual centroid.

Each $G_i$ respects the root's strict radius advantage over every other corner, strict positivity of squared distances between distinct corners, and nonnegativity of $z^\mathsf{T}G_i z$ for every selected integer vector $z$. For each proposed uphill step $v\to w$, $u_v^\mathsf{T}G_i(u_w-u_v)\ge0$. Selected pairs on that route also obey the earlier lower angular bounds determined by their number of steps. These follow by bounding radius growth on each step and optimizing over total turn; the verifier checks the rational enclosures used for these bounds. [Projection bounds and derivation](shallow-hull-volume.md)

For each path the archive supplies integer multipliers that sum a strictly positive expression to identically zero. A receipt for a final portion of a path uses only assumptions valid on that portion, so it can cover several full paths. There are 76 receipts for layout 236 and 82 for layout 533. The verifier regenerates and covers all 744 paths. The two exclusions concern the marked realizations and leave the unrestricted minimum open.

Extract the proof archive and run **python -B -S check_one_exception_volume.py** with assertions enabled. The geometric classification and the path certificates replay with the Python standard library. [Download proof and examples](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-one-exception-volume-classification.zip)
