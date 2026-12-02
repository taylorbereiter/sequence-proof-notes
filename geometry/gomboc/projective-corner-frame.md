# Eight projective shape coordinates for every remaining seventeen-edge layout

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

Every convex realization of each of the 549 remaining labeled layouts has a unique representative, up to projective equivalence, in a fixed tetrahedron. **Eight real numbers reconstruct this representative rationally.** Three further numbers select the affine chart in which the physical solid lives. A positive definite metric up to scale specifies its stretches and shears. This gives a common test for a forbidden range of the three chart parameters that works for *all* eight shape parameters. No entire layout is excluded here. [Original eleven-coordinate affine atlas](chain-chart-atlas.md) · [Exact standard-Python checker](check_projective_corner_frame.py)

## A bounded representative

Mark a vertex $o$ with three neighbors and a facet $F$ disjoint from all four vertices. The frozen layouts contain 7,850 such choices. Every layout has a choice with at least four corners on $F$. The largest available size is four in 288 layouts, five in 242 and six in 19. Fix one labeled choice and order its three neighbors. Use an affine map to put $o$ at zero and its neighbors at the standard basis vectors $e_i$. Its tangent cone gives $x_i\ge 0$ throughout the solid. In these coordinates the simple corner tetrahedron is $T=[0,e_1,e_2,e_3]$.

Let $f$ be the nonnegative affine slack of the plane of $F$, normalized by $f(0)=1$. Thus $d_i=f(e_i)>0$ and $f(x)=1+\sum_i(d_i-1)x_i$. Define

$$
y_i=\frac{2d_i x_i}{f(x)+\sum_j d_jx_j}.
$$

The denominator is positive everywhere on the solid. Away from the origin its second term is positive, and at the origin the first term is one. This invertible projectivity fixes the four marked vertices. Its image satisfies $y_i\ge0$ and $\sum y_i\le2$, with equality in the second inequality precisely on $F$. Every vertex outside $T$ has $\sum y_i>1$, since otherwise it belongs to the convex hull of the four marked vertices.

Every projectivity fixing $0,e_1,e_2,e_3$ and defined on the whole polytope, with positive denominator at the anchors, has the form

$$
x_i=\frac{b_i y_i}{L(y)},\qquad L(y)=1+\sum_j(b_j-1)y_j .
$$

Indeed its numerator has zero constant part and a diagonal linear part, by the images of the three basis vectors. The denominator values at these vectors give the three positive diagonal entries. Normalizing the denominator to one at zero gives the displayed formula. Two positive affine slacks defining the same facet plane differ by a positive scalar. Under this projectivity a slack normalized to one at zero becomes its original value divided by $L$. In the bounded representative the normalized slack of $F$ is $1-\sum y_i/2$. Consequently the original ratios satisfy $d_i=1/(2b_i)$. A projectivity between two bounded representatives would have to preserve the three values $d_i=1/2$, forcing $b_i=1$ for all three. This proves uniqueness. Conversely the exact domain for returning to an affine chart is $L(y)>0$ at every vertex. It is a nonempty open convex region in the three parameters and includes $b=(1,1,1)$.

## Eight coordinates and their inverse

Start from the four marked vertices. The plane of $F$ and the three faces through $o$ are known. A further face plane becomes known as soon as three of its vertices have been placed. Three extreme vertices of a convex polygon cannot be collinear. The checker selects a fixed order of the other six vertices from face incidences. Each new vertex belongs to at most three known face planes. If it belongs to $r$ such planes, assign it $3-r$ real coordinates in their intersection.

* For $r=0$ use the three Cartesian coordinates. For $r=1$ use barycentric coordinates relative to the first three placed face vertices, or a fixed triangle in $\sum y_i=2$ for $F$.
* For $r=2$ let $n_1,n_2$ be the two normals constructed from those triangles. Use the scalar $(n_1\times n_2)\cdot y$ along the intersection line. It and the two plane equations recover the vertex. For $r=3$ intersect the three planes. Their normals are independent since the corresponding vertices of the dual polygon of the vertex figure are noncollinear. Equivalently, normalize the three facet equations about any interior origin and use the fact that the three polar vertices lie on an affine plane missing zero.

The 549 incidence schedules have 302 steps with zero known planes, 1,195 with one, 1,096 with two and 701 with three. The sum of $3-r$ is **eight on each layout**. All formulas use rational operations with nonzero denominators on every realization. They apply also when four or more vertices happen to be coplanar outside a true facet. The admissible eight-tuples are those producing the prescribed convex face lattice and the indicated order of the face polygons. The strict sidedness and orientation tests are open conditions. All intended face coplanarities are enforced by construction.

The checker reconstructs all reference solids and compares their representatives with those obtained after a nonaffine projectivity. It also perturbs all eight coordinates together on layouts 0, 57 and 314 and verifies the resulting new shapes by exact face and polygon tests.

**A restriction on entire projective classes.** In each open eight-coordinate domain $U$, the closure of the set of projective classes that contain a nondegenerate prize candidate is a compact subset of $U$. To see this, take a sequence of such classes and choose a physical candidate from each. Center each at its volume centroid and scale its farthest radius to one. The seventeen-edge noncollapse theorem supplies a subsequence converging to a full-dimensional polyhedron with all ten labeled vertices, all nine facets and the same incidences. The labels can be fixed after passage to a further subsequence. The limit can have degenerate equilibrium contacts. Its simple-corner frame, opposite face, anchor slacks and assembly inverses are still genuine, and all formulas defining its eight coordinates are continuous there. Consequently the original projective parameters have a subsequence converging to a point of $U$. This proves the compact-containment assertion, including when the candidate set is empty. [Physical noncollapse theorem](seventeen-edge-noncollapse.md)

In particular, fix seven projective coordinates and vary the eighth over any maximal open interval of admissible values. Near either endpoint, or sufficiently far along an infinite end, no class on that line can contain a prize candidate under **any** perspective, stretch or shear. Otherwise the preceding compactness would give a limit inside $U$, where the interval could be extended. The argument gives no numerical width for these excluded intervals. The explicit three-parameter and volume tests below give quantitative restrictions of a different scope.

## An exclusion as the eight shape coordinates vary

For any physical simple corner in its own affine frame, the plane inequality for $F$ is $\sum_i (1-d_i)x_i\le 1$. If $d_i<1$ for all three neighbors, this and $x_i\ge0$ enclose the entire polytope in the tetrahedron with axial intercepts $1/(1-d_i)$. Comparing its volume with $T$ gives

$$
\frac{|T|}{|P|}\ \ge\ \prod_{i=1}^3 (1-d_i)_+,\qquad t_+=\max(t,0).
$$

Any prize-class body has $|T|/|P|<3/4$. Thus whenever the product is at least $3/4$ every invertible affine copy fails the equilibrium requirement. In the eight-coordinate representative, substitute $d_i=1/(2b_i)$. In particular, **every shape with all three $b_i\ge11/2$ is excluded**, since $(10/11)^3>3/4$. This conclusion is uniform in all eight free coordinates and all affine metrics. The bound at a single marked face detects 152 of the 7,850 marks and 89 of the 549 supplied reference shapes when all marks are tried. Those example shapes were already excluded by earlier affine tests. [Three-quarters simple-corner theorem](simple-corner-three-quarters.md)

For a fixed representative there is also an exact test using the true volume. Let $\Delta_A$ be the absolute oriented determinant (six times the volume) of a quadruple $A$, and let $\mathcal T$ be any triangulation using the ten original vertices. Write $L_i=L(y_i)$. The volume fraction of $A$ after a chart change is

$$
\frac{\Delta_A\prod_{i\notin A}L_i}
{\sum_{B\in\mathcal T}\Delta_B\prod_{i\notin B}L_i}.
$$

This follows by taking determinants in homogeneous coordinates. Each transformed tetrahedron volume gains the common factor $b_1b_2b_3$ divided by the four corresponding denominators. The displayed denominator is strictly positive on every admissible chart. The thresholds $3/4$ for simple corners and $10/11$ for arbitrary tetrahedra therefore give polynomial inequalities of degree at most six in the three chart parameters. Each applies to every affine metric at once. Further equilibrium conditions remain necessary even when the volume tests pass. [Ten-elevenths theorem](one-eleventh-outside.md)

## A quantitative boundary for all three projective parameters

The following estimate applies more generally to a fixed three-dimensional reference polytope with at most ten corners. It bounds every projective chart in which some affine copy can have a unique strictly unstable vertex. Let $c$ be the arithmetic mean of the reference vertices. Normalize its nonnegative facet slacks $s_f$ and a strictly positive projective denominator $L$ by $s_f(c)=L(c)=1$. Let $m$ be the least strictly positive $s_f(v)$, and $M$ the largest. Put

$$
\delta=1/21600000000,\qquad
\rho=\frac{m\delta}{M(1-\delta)},\qquad
\beta=\frac{\rho}{1+\rho}.
$$

Then a necessary condition is $L(v)\ge m\beta^3$ at **every** reference vertex. Also $L(v)\le M$. The lower estimate can be very small. It bounds the full projective search for a given reference, including approaches toward planes that contain several vertices at different rates. The arithmetic mean is used only for normalizing forms. Equilibria are measured at the uniform volume centroid of the transformed body.

To prove the estimate, the nonnegative affine forms normalized at $c$ form a copy of the polar of $P-c$, with vertices exactly the normalized facet slacks. By Carathéodory's theorem $L=\sum_{i=1}^4 p_i s_i$ using four such slacks, with weights in decreasing order summing to one, padded with zeros if needed. For a given vertex $v$, let $k$ be the first index with $p_k s_k(v)>0$. For $j<k$ put $B=\sum_{i\le j}p_i s_i$ and $T_j=\sum_{i>j}p_i$. The ratio $B/L$ is an affine height in the transformed chart. Its minimum is zero, attained at $v$, and its maximum is positive and at most one. At every vertex with positive height, $B\ge p_jm$ and $L-B\le M T_j$, so the height is at least $1/(1+M T_j/(p_jm))$.

The two-layer theorem requires some vertex to be farther than $\delta$ times the width from both supporting height planes. Dividing by the actual maximum height can only increase the positive normalized heights here. It follows that $T_j>\rho p_j$, and hence $T_j>\beta T_{j-1}$ with $T_0=1$. Finally $p_k\ge T_{k-1}/(5-k)$, so $L(v)\ge m p_k\ge m\beta^3$, since $\beta<1/2$. The upper bound follows directly from the convex combination. [Explicit two-layer theorem and certificate](explicit-two-layer-gap.md)

For the finite checks, download the original atlas and run `python -B -S check_projective_corner_frame.py gomboc-chain-chart-atlas.zip`. A separate theorem uses the same coordinates to eliminate the affine metric for the single-unstable test throughout each projective class. [Frozen inputs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain-chart-atlas.zip) · [Checker](check_projective_corner_frame.py) · [Projective metric test](projective-metric-events.md)
