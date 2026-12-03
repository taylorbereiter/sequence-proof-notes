# Where the highest set must lie in a long, thin seventeen-edge solid

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Research preprint awaiting external review. [Download the rational checkers and both censuses](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-radius-twenty.zip)

Let a homogeneous convex polyhedron have seventeen edges and exactly one stable face and one unstable vertex in the nondegenerate class. Measure its inner radius $r$ and outer radius $R$ about its volume centroid. **Then $R/r<20$.** Previously the necessary upper bound was $41/2$.

* If $R/r\ge18.4$, one wall of depth at least six in the canonical face tree contains the **entire highest set** when the solid stands on its resting face. This excludes the off-terminal highest corner 235 in the seven-arm tree throughout that range.
* If $R/r\ge19.3$, the face tree must have the seven-edge arm. Its terminal wall 7 contains the entire highest set. Its polar vertex is the unique vertex minimizing projection onto the resting face's outward normal.
* If $R/r\ge19.6$, the physical ascent tree must also be a nine-edge path rooted at an endpoint. Its opposite endpoint is the unique physical corner minimizing projection onto the unstable vertex vector.

Here depth is the number of tree edges to the root. On the 55,922-assignment census, at most 5,450 assignments on 500 layouts meet the depth requirements at 19.3. At 19.6 the count falls to 528 assignments on 265 layouts. The earlier 56,518-assignment census gave 5,486 on 501 layouts at 19.3 and the same 528 on 265 at 19.6. These are exclusions conditional on the radius ratio. The current count without a radius condition stays 55,922.

Among the earlier 622 possible off-terminal sites with exactly walls 2, 3 and 5 at their highest corner, 601 survive the 55,922-assignment baseline and 613 survive its 56,518 predecessor. The 18.4 result applies to every such site. Their realizability at smaller radius ratios remains open.

## Paths whose starting vertices have limited depth

Let $P$ be the body, center it at the origin, and put $Q=P^\circ$. Write $a$ and $b$ for the farthest vertices of $P,Q$, so $|a|=R$ and $|b|=1/r$. The stable face corresponds to $b$. The volume centroid implies $-P/3\subseteq P$ and hence $-Q/3\subseteq Q$. Both $P$ and $Q$ have unique strictly unstable vertices. We use their canonical true-edge ascent trees, in which an arrow from child $z$ to parent $w$ satisfies $z\cdot(w-z)\ge0$.

Begin the physical path at $-a/3$. One can step to **any** vertex $v$ satisfying $a\cdot v\le-|a|^2/3$, then follow the tree to $a$. Such a vertex exists by convex combination. If one can use a vertex at depth at most $d$, this path has at most $T=d+1$ segments. On the polar side use $b$ and a vertex of depth at most $h$, giving $U=h+1$ segments. Any smaller count can be bounded by a larger allowed count.

For every highest point $p$ of $P$, put $A=-b\cdot p\le3$. The point $-b/A$ belongs to the convex hull of the polar vertices of walls through $p$, by the defining polarity inequalities. Consequently **one of these very walls** supplies a vertex with $b\cdot q\le-|b|^2/A\le-|b|^2/3$. The argument works with every convex representation of this contact. In particular use $p$ in the relative interior of the entire highest set. Every wall incident to $p$ contains that whole set.

For the rows and columns shown below the entry is a strict upper bound on $R/r$ if the two paths can start through vertices at depths at most $d,h$, respectively.

| Physical $d$ | Polar $h=5$ | $h=6$ | $h=7$ |
|---:|---:|---:|---:|
| 5 | 16.3 | 17.1 | 17.7 |
| 6 | 17.1 | 17.9 | 18.5 |
| 7 | 17.7 | 18.5 | 19.2 |
| 8 | 18.1 | 19.0 | 19.6 |
| 9 | 18.4 | 19.3 | 20.0 |

Every remaining canonical face tree has depth at most seven. The only one with a depth-seven vertex has a unique such vertex, wall 7. A ten-vertex physical tree of depth nine is a path with exactly one vertex at depth nine. These facts prove the stated consequences. For the uniqueness assertions, every other vertex lies strictly above the corresponding negative one-third projection level, while at least one vertex is at or below it. On both sides this also locates where the ray opposite the root first reaches the boundary of the dual body.

## Shortcuts are impossible near the upper bound

Both paths can use any uphill comparisons, including ones between nonadjacent vertices. At $R/r\ge19.6$ the physical route from the depth-nine vertex cannot have a shortcut, because the depth-eight row of the table would apply. Radii strictly increase along the entire Hamiltonian path, so every additional uphill comparison would skip a step toward the root. Thus the **complete physical comparison graph has exactly nine arrows**.

At $R/r\ge19.3$ the unique qualifying polar vertex is wall 7. Its route to the resting face cannot have a shortcut, by the depth-six column. Adding any arrow to the eight-arrow polar tree makes an undirected loop. In a homogeneous body with nine faces and a sole stable face, every vertex of such a loop must be at least four undirected ascent steps from the root. An extra arrow therefore joins two among the vertices at depths 4, 5, 6 and 7. All belong to the same branch, and their strictly ordered radii force the arrow toward the root. It would shorten the route from wall 7. Thus the **complete polar comparison graph has exactly eight arrows**. The prior loop theorem allows comparisons between nonadjacent walls. [Nine-face short cycles](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/nine-face-short-cycles.md)

## The radius estimate

Fix an entry $k$ of the table, and suppose $K=R/r\ge k$. The direction paths from the two negative starts to the two positive roots each join antipodal points on the sphere. Their images in the real projective plane represent the nonzero mod-two homology class and must intersect. At corresponding points $x\in P,y\in Q$, the directions are opposite: their norm product is at least $K/9>1$, while $x\cdot y\le1$. This is the intersection from the earlier 17-edge radius argument.

Let $u=3|x|/R, v=3r|y|$. Write $\theta,\phi$ for the angular distances of $x,y$ from their path starts. From $a\cdot y\le1$ and $x\cdot b\le1$,

$$
 \cos\theta\le3/(K v),\qquad \cos\phi\le3/(K u).
$$

For an uphill segment turning through an angle $t$, the radius grows by at least $\sec t$, also on any subsegment. For a prefix with $n$ segments and angular displacement at least $t$, convexity of $\log\sec$ gives growth at least $G_n(t)=\sec^n(t/n)$. Thus first use $\cos\theta,\cos\phi\le3/k$, then on the opposite path use $v\ge G_U(\arccos(3/k))$ for a better lower bound on $\theta$, and symmetrically on $\phi$.

We find a one-sided factor $B\ge1$ at $x$ with $KuvB\le27$. Ordinarily take $B=1$, using $-x/3\in P$. For a crossing strictly inside a segment let $\delta,\epsilon$ be its angular turns before and after the crossing. Denote the segment end by $z$. Projection onto its starting radial direction is nondecreasing, so

$$
 \frac{|z|\cos\epsilon}{|x|}\ge
 (1-\tan\delta\tan\epsilon)^{-1}=B.
$$

Indeed the full segment turns by $\delta+\epsilon<\pi/2$. Also $(-z/3)\cdot y\le1$, since directions $x,y$ are opposite. This proves the improved inequality. On either segment endpoint one can use the adjoining closed segment with a zero angular subturn. The same argument constructs a factor on the polar side. Taking the geometric mean gives $K(u\sqrt{B_P})(v\sqrt{B_Q})\le27$.

Here is the exact one-sided lower estimate used by the checker. A crossing reached in $T-2$ segments or fewer gives $u\ge G_{T-2}(\theta)$. A crossing on the final segment satisfies $x\cdot a\ge|x|^2$, hence $\cos\theta\le-1/3$ and $\theta>1.90$. Any crossing with angle at least 1.90 gives $u\ge G_T(1.90)$. In the remaining case the path has $T$ segments and the crossing is on its penultimate segment after $j=T-2$ complete segments. A shorter path with a prefix of $T-1$ segments would already be on its final segment.

Take an interval $[l,h]$ containing $\theta$ below 1.90. The last segment turns by at most $\arccos(u/3)$, so the spherical triangle inequality and $\arcsin t\ge t$ imply

$$
 \epsilon \ge e=\max(0,\pi/2-h+G_{T-1}(l)/3).
$$

The $j$ complete segments give $\log G_j((l-\delta)_+)$. Convexity bounds this below by $\log G_j(l)-\delta\tan(l/j)$. The partial segment contributes $\log\sec\delta\ge\delta^2/2$. The factor $B$ contributes $(\log B)/2\ge \delta\tan(e)/2$. Completing the square and using $e^{-w}\ge1-w$ now gives

$$
 u\sqrt B\ge G_j(l)\bigl(1-[(\tan(l/j)-\tan(e)/2)_+]^2/2\bigr).
$$

The checker uses intervals of width at most $1/100$, rounded lower-angle bounds, $3.1415<\pi$, and rational cosine bounds. It uses $\tan z\le z/(1-z^2/2)$ and $\tan e\ge e+e^3/3$; the latter follows from differentiating and $\tan e\ge e$. All 15 products $k(u\sqrt{B_P})(v\sqrt{B_Q})$ strictly exceed 27. This contradiction proves the table.

## Replay

Run `python -B -S check.py` in the extracted directory. It first verifies the fifteen analytic bounds using rational arithmetic. A second checker verifies the four headline depth cutoffs by directly bounding the radial growth and the crossing correction on rectangles in $(\theta,\delta)$, without the tangent-line estimate. The primary checker then rebuilds both trees from every marked row and verifies the lists of depth-eligible assignments at 19.3 and 19.6. The current input ledger has SHA-256 de80a0c172d06d7f4aea61e6a147e670cee4e88c57b30fbbb5a4b148888ef451. The preceding ledger has SHA-256 365353bd34364340cdcb74af048295e54a0abde6011341342df55d7f96c4d1f9. The projective intersection and segment correction are developed in [the previous centered-radius bound](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/seventeen-edge-radius-20-5.md). The source ledger and its [canonical face-tree classification](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/five-wall-tree-exclusion.md) are prerequisites. The current census data are included in the packet.
