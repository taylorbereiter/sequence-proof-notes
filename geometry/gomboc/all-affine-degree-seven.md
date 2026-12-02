# A degree-seven test for one unstable corner with every affine deformation allowed

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Theorem.** Take any of the 549 ten-corner, seventeen-edge layouts in the earlier volume-coordinate atlas. Fix ten rational shape coordinates, namely the first five tetrahedral volume ratios and all five additional coordinates. Allow the last volume ratio $t$ and all five independent parameters of a positive definite metric to vary. On each open interval of genuine shapes, the existence of an affine image with exactly one strictly unstable corner is constant between the real roots of an explicit finite set of polynomials of degree at most seven. At a root the answer can be tested separately. The metric always uses the transformed solid's true uniform volume centroid. [Atlas theorem and 549 charts](chain-chart-atlas.md) · [Fixed-shape metric test](affine-peak-orbits.md)

Thus an entire five-parameter family of stretches and shears can be tested simultaneously while one shape coordinate varies. The remaining ten shape coordinates are still free in the full prize problem. A positive answer to this test leaves the number of stable faces undetermined. The result changes neither the number of excluded layouts nor the bounds on the minimum edge count.

## Edge comparisons and the last corner

Nine corner positions $p_i$ stay fixed and the last has position $a+td$. Indeed the last chart step reconstructs a new vertex as $(1+t)z-tu$. A constrained barycentric coordinate of $z$ has the form $ct/(1+t)$, the freely fixed coordinates are constant, and the last is recovered by subtracting the others from one. All resulting coordinates of the new vertex are affine in $t$. The chart uses strict facet supports, polygon order and positive oriented cell volumes to recognize genuine shapes. These determinant tests involve at most one moving point and have degree at most one. In an eight-cell layout the orientation of the cell omitted during reconstruction is tested as well. If the moving direction is zero, the fixed-shape test suffices.

Let $v_D$ be six times the oriented volume of cell $D$, taking the sign positive in the genuine solid. Put

$$
 V=\sum_D v_D,\qquad m=\frac14\sum_D v_D\sum_{i\in D}p_i,\qquad g=m/V .
$$

All cells enter these sums, including the omitted cell. Then $V>0$ and $g$ is the physical centroid. Any invertible affine change of the solid acts on squared lengths by a positive definite symmetric matrix $M$ in its coordinates. Scaling $M$ by a positive number has no effect on the signs below, leaving five metric parameters. For each orientation $i\to j$ of a true edge define the homogeneous linear form in the six matrix entries

$$
 L_{ij}(M)=(V p_i-m)^\mathsf{T}M(p_j-p_i).
$$

A corner is strictly unstable precisely when this form is negative toward every neighbor. With $M$ positive definite, a weak uphill step $L_{ij}\ge0$ strictly increases the squared endpoint radius. If there is just one strictly unstable corner, choosing one such step at each other corner therefore yields a spanning tree directed to the unique peak. Conversely any such tree forces exactly one strictly unstable corner, since a farthest corner is always strictly unstable.

## Why the sixth comparison has degree at most seven

Make a fixed rational change of basis sending the nonzero direction $d$ to the third axis. Such a basis exists by completing $d$ to a rational basis. Congruence acts invertibly on the six metric coordinates. The basis change and its constant volume factor multiply each six-row determinant by a nonzero constant and preserve its degree after removing $V^3$.

Set $t=T/S$. Keep each of the two transverse coordinates of each corner as a constant and write each axial coordinate as the linear form $a_iS+b_iT$. This represents an axial stretch by $S$ of the ordinary affine positions when $S\ne0$. The cell determinants and $V$ become homogeneous linear forms. The first two coordinates of $m$ are homogeneous linear forms, since the transverse coordinates in the vertex sums are constant. Its third coordinate is homogeneous quadratic. These statements hold even when $V$ is constant in the affine parameter, in which case its homogeneous representative is a multiple of $S$.

In the column order $11,12,13,22,23,33$, the six coefficients of each row $L_{ij}$ have respective homogeneous degrees

$$1,\quad 1,\quad 2,\quad 1,\quad 2,\quad 3.$$

Every determinant of six such rows consequently has homogeneous degree ten or vanishes identically. For vectors $a,b$ write $a\odot b$ for the coefficient row of $a^\mathsf{T}Mb$, and set $e_{ij}=p_j-p_i$. Expand each row as $V(p_i\odot e_{ij})-m\odot e_{ij}$. Over the rational function field all rows $m\odot e$ span a space of dimension at most three. Any term in the multilinear determinant expansion using four or more of these rows vanishes. Every remaining term has at least three factors of $V$. Hence the determinant divided by $V^3$ is a homogeneous polynomial of degree seven or zero. Dehomogenizing at $S=1$ gives the asserted bound. The same argument divides the five-row cofactors by $V^2$.

## Why definiteness adds no new parameter events

At every genuine $t$ the 34 oriented edge rows span the full six-dimensional space. Indeed, if all rows annihilate a symmetric $M$, then $M(p_i-g)$ is orthogonal to every edge direction out of $i$. Those directions span three-dimensional space at every true vertex of a full-dimensional polyhedron. Thus $M(p_i-g)=0$ for all vertices and $M=0$.

The projection theorem rules out a nonzero singular positive semidefinite $M$ satisfying a complete weak uphill tree. In rank two, a factor of $M$ maps the solid onto the orthogonal projection of an invertible affine image. That planar outline has at least two strictly unstable corners about the projected volume centroid. One of them differs from the image of the tree root. Following a tree path from its fiber, the first step leaving that fiber has strictly negative projected comparison. In rank one, the two endpoints of the nontrivial projected segment give the same argument. [Projected-outline theorem and exact prerequisites](prismatoid-eleven-corner-outline.md)

If a tree has a positive definite solution of trace one, every symmetric trace-one solution to its weak linear inequalities is positive definite. A segment from a positive definite solution to any other solution would otherwise cross a forbidden nonzero singular positive semidefinite matrix. The solution polyhedron is closed and bounded. At an extreme point at least five independent homogeneous tree rows are tight. Otherwise a nonzero trace-zero perturbation preserving the tight rows works in both signs. The kernel of those five independent rows is a line represented by their six signed five-column minors. [Five active equations and the exact fixed-shape test](affine-peak-orbits.md)

Now take an open physical interval on which all nonzero normalized six-row determinants keep their signs. If a tree works at one point, choose a five-row extreme basis there. Some sixth row augments it to full rank, since all 34 rows span. Its determinant stays nonzero throughout the interval. Thus the signed-cofactor metric of the five rows varies continuously and never vanishes. Each directed edge comparison on it equals, up to the fixed row-order sign, the corresponding six-row determinant, so every inequality of the chosen tree persists. Choose the cofactor sign giving positive definiteness at the starting point. It remains positive definite throughout the interval, because the first loss of definiteness would give a forbidden nonzero singular positive semidefinite matrix satisfying the same full tree. This proves the theorem without adding separate roots for principal minors.

## Exact decision and exceptional parameter values

Discard identically zero polynomials from the root list, retaining their permanent zero signs. Isolate the real roots of the remaining normalized six-row determinants in the genuine domain. In each intervening open interval choose one rational $t$. At that point enumerate rank-five sets of oriented edges with distinct tails, compute the cofactor metric, test both signs for positive definiteness, and count strictly unstable corners on positive definite choices. A search across all five-row sets is exhaustive by the extreme-point proof. The initial list of six-row determinants has at most $\binom{34}{6}=1{,}344{,}904$ entries before geometric or tree simplifications. This is an enumeration bound.

For an exact single-unstable existence decision including degenerate equilibria, also apply that same point test at every isolated real algebraic root lying in the genuine domain. Linear algebra and sign checks at such a parameter use arithmetic in a real algebraic number field. For the negative screening of **nondegenerate prize solids** it suffices to find no single-unstable affine image in every open interval. A nondegenerate prize realization at an interior root retains its equilibrium counts under a sufficiently small change of $t$ with the same metric, and the chart's genuine domain is open there. A positive single-unstable result requires a separate stable-face test. In particular the five-row extreme metric need only preserve the chosen unstable tree.

## A genuine degree-seven crossing

Use layout 0 in the bundled atlas. Encode its archived rational realization, freeze its ten specified coordinates and let the last ratio vary over the genuine interval $0<t<1/18$. Take the five equality rows $0\to8$, $5\to4$, $7\to0$, $4\to6$, $1\to7$, and as sixth row $2\to8$. They are all physical edges and can be completed to a rooted tree at 6 with $3\to1$, $8\to9$, $9\to5$.

The raw determinant has degree ten. Division by $V^3$ in $\mathbb Q[t]$ gives an exact degree-seven quotient. In the archived coordinate frame, with rational coefficients reduced modulo the prime $p=1{,}000{,}081$, the coefficients in ascending powers are

$$473925,\quad873265,\quad32888,\quad710101,\quad8004,\quad759984,\quad884029,\quad698093.$$

The checker verifies primality, $\gcd(f,X^p-X)=1$, and $X^{p^7}\equiv X\pmod f$. Since seven is prime, the two polynomial tests prove irreducibility over $\mathbb F_p$. The rational denominators are prime to $p$ and the leading coefficient remains nonzero, so irreducibility passes to $\mathbb Q$. A rational Sturm sequence counts exactly one root in the genuine interval. The polynomial has opposite signs at $1015/18432$ and $16241/294912$, which bracket that root. Throughout this bracket an order-two principal minor of the five-row cofactor metric is strictly negative. Thus the basis has rank five at the crossing and its metric is indefinite. This establishes sharpness for the oriented determinant events. Whether a degree-seven root is required for an actual change in the existence of a one-peak metric remains open.

Extract the archive and run **python -B -S replay.py** to reproduce the genuine interval, six edge bindings, exact determinant, finite-field irreducibility, root count and indefinite metric. **python -B -S replay.py --full** also replays the 549 coordinate charts and the projected-outline certificates. The arithmetic uses only the Python standard library. [Download the proof, exact fixture and checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-all-affine-degree-seven.zip)
