# A nine-faced prize solid needs two returning walls at a quadrilateral resting face

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. Computational preprint awaiting external mathematical review.

**In a homogeneous nine-faced convex polyhedron with exactly one nondegenerate stable face, one nondegenerate unstable corner and no other equilibria, a resting quadrilateral must have exactly two neighboring walls pointing directly back to it.** This holds at every edge count. If there is just one such wall, the resting face must have at least five sides and its vertices cannot lie on a circle. At seventeen edges the quadrilateral theorem removes another 244,182 candidate assignments across the frozen 549 layouts. Every one of those layouts retains assignments with a larger resting face. [Exact matrices, census and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-face-quadrilateral-returns.zip)

Normalize the volume centroid to zero and the inradius to one. Write $q_i\cdot x\le1$ for the nine walls, with the stable wall first and the polar vectors ordered by decreasing norm. Then $|q_0|=1$ and the stable foot is $q_0$. A wall $j$ returns directly when $q_j\cdot(q_0-q_j)\ge0$. The earlier nine-face census permits 70 ordered diagrams with eight arrows, 29 with nine, and six with ten. Each returning wall has the stable wall as its sole uphill target. It must be an actual neighbor, since its incident polar edges generate its tangent cone. Only three diagrams admit just one return: eight-arrow numbers 68 and 69 and nine-arrow number 104. All others have exactly two. In the three exceptional diagrams wall 1 is the returning wall. [Upstream comparison ceiling](nine-face-weighted-arrow-census.md) · [Nine-arrow cycle census](nine-face-short-cycles.md) · [Six ten-arrow cases](stable-foot-weight-census.md)

## The farthest corner off the returning edge

Consider a quadrilateral resting face with only one return. Precisely one boundary edge has the perpendicular from the stable foot landing strictly inside it. At least one such edge exists: a point of the boundary closest to the interior foot cannot be a vertex, since at least one inward incident direction there makes acute angle with the direction to the foot. Every edge with inside perpendicular forces a strict polar return by the reciprocal-foot argument. The other three edges therefore have uphill directions along the rim. No point of the rim can have two outgoing edges: the vector from a corner to the foot is a positive combination of its two incident directions, so at least one has strictly positive projection on that vector. The three uphill steps thus point toward the unique farthest rim corner. [Edge contact and reciprocity](triangular-rest-two-return-walls.md)

Let $h$ be the planar distance from the stable foot to the returning edge. For the planar calculation divide lengths by $h$ and choose orthonormal coordinates with the foot at $(0,0)$ and the returning line at height $-1$. Place its endpoints at $v_0=(-a,-1)$ and $v_1=(b,-1)$ with $a,b>0$. Suppose first that the farthest rim corner is off that edge. Reversing the labels if necessary, the steps are $v_0\to v_3\to v_2$ and $v_1\to v_2$. Write $v_3=(-X,z)$ and $v_2=(Y,s)$, where $s,z>-1$ by convexity. The first and last branches give

$$X\ge a+(1+z)/a\ge2\sqrt{1+z},\qquad Y\ge b+(1+s)/b\ge2\sqrt{1+s}.$$

The step from $v_3$ to $v_2$ gives $z(s-z)\ge X(X+Y)\ge4(1+z)$. If $-1<z\le0$, its left side is at most $(-z)(1+z)<1+z$. Therefore $s>z>0$. Set $U=\sqrt{1+z}$ and $V=\sqrt{1+s}$. Using both lower bounds in $z(s-z)\ge X(X+Y)$ and cancelling $U+V$ gives

$$(U^2-1)(V-U)\ge4U,\qquad V\ge\frac{U(U^2+3)}{U^2-1}.$$

The right side tends to infinity at $U=1$ and at infinity. Its derivative has the sign of $U^4-6U^2-3$, so the minimum occurs at $U^2=3+2\sqrt3$, where the expression equals $\sqrt3 U$. Hence **the inward projection of the farthest corner satisfies $s\ge8+6\sqrt3$** in units of $h$.

## The physical centroid conflicts with the projection

Put $u=q_0\cdot q_1<1$. Restricted to the resting plane, the affine function $q_1\cdot x$ equals $u$ at the stable foot and 1 on the returning line. It therefore equals $u-(1-u)s$ at $v_2$. Uniform volume density gives $-P/3\subseteq P$, and in particular $q_1\cdot v_2\ge-3$. Consequently

$$u\ge\frac{s-3}{s+1}\ge\frac{5+6\sqrt3}{9+6\sqrt3}>\frac{7937}{10000}.$$

For each of the three exceptional diagrams, it is impossible even to have $u\ge7937/10000$ on a uniform nine-face body with one stable face in the stated nondegenerate setting. The verifier appends only the row $10000 G_{01}-7937G_{00}\ge0$ to the original comparison and centroid equations, where $G_{ij}=q_i\cdot q_j$. It also appends this inequality multiplied by each of the nonnegative weights in the centroid decomposition. Three weighted opposition equations, at labels 0, 1 and 2, suffice. It verifies 67 positive-definite integer matrix blocks per diagram, with zero rounding charge. Neither this scalar obstruction nor the off-edge argument assumes any upper bound on the radius ratio. [Centroid and stable-foot equations](stable-foot-weight-census.md) · [Centroid inclusion](centered-asymmetry.md)

It remains to consider the farthest rim corner on the returning edge. The previously proved planar bound gives at least $49h$ of planar reach. In all three diagrams the same wall satisfies $h>1/2$ independently of circumradius. This requires a circumradius above $24.5$, contradicting the general nine-face prize bound $R/r<23$. This covers the other placement and completes the exclusion at every edge count. A triangular or cyclic resting face already requires two adjacent returns by the edge-contact lemma. In particular a nonobtuse triangle, which forces three, cannot be the resting face of any nine-face prize solid. [Endpoint and edge-distance theorem](quadrilateral-rest-edge-distance.md) · [Nine-face radius argument](ten-arrow-triangular-rest.md)

## Seventeen-edge assignment counts

The frozen census places the radius-ordered polar graph on each layout's face graph and tests compatibility with a complementary physical tree. Counts refer to assignments of these labels, not to different physical solids. Previously excluded triangular assignments are omitted from the new quadrilateral counts.

| Diagram | Quadrilateral assignments excluded, 633 layouts | Quadrilateral assignments excluded, 549-layout cutoff | Five-or-more-sided assignments retained, 549 layouts |
|---|---:|---:|---:|
| Eight-arrow 68 | 68,790 | 60,488 | 23,716 |
| Eight-arrow 69 | 82,838 | 72,393 | 31,950 |
| Nine-arrow 104 | 126,874 | 111,301 | 46,397 |

The new total is 278,502 across the original atlas and 244,182 on the 549-layout cutoff. On each of those 549 layouts every exceptional diagram still has a compatible assignment with a face of at least five sides. No new edge-count endpoint follows from this result. [Prior triangular assignment counts](triangular-rest-two-return-walls.md)

Extract the archive and run `python -B -S coupled-quad-check.py` to rebuild the matrix inequalities and check the integer proof. Add `--recount` to regenerate the layout receipts with Node.js. The archive also contains the endpoint theorem's separate certificate and checker.
