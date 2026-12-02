# A one-return pentagon cannot peak on its returning edge

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. Computational preprint awaiting external mathematical review.

Consider a convex, uniformly dense nine-faced polyhedron with one nondegenerate stable face, one nondegenerate unstable corner and no other equilibria. Suppose its resting face is a pentagon and only one other wall points directly to the resting wall in the polar comparison diagram. **The farthest corner of the pentagon lies strictly off the edge it shares with that returning wall. Every diagonal of the pentagon has the perpendicular from its resting point strictly between its endpoints.** In particular neither endpoint of the returning edge can be the unstable corner of the body. This holds at every edge count for nine faces. [Proof, two independent geometric checkers and census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-pentagonal-rest-endpoints.zip)

### Width of a nonreturn edge

Put the volume centroid at zero and the inradius at one. The stable wall vector $q_0$ and its stable foot have unit length and agree. A wall vector $q$ gives the supporting inequality $q\cdot x\le1$. A wall returns if $q\cdot q_0\ge |q|^2$. Each pentagon edge with a perpendicular strictly inside it requires a returning wall, by polarity and absence of saddle or degenerate contacts. The closest boundary point to an interior planar point is interior to some side, so the returning edge has such a perpendicular. The four other edges point uphill along the rim toward its unique farthest corner. Indeed a rim corner cannot have two outward uphill directions because the vector to the interior stable point is a positive combination of the two incident directions. [Perpendicular-foot argument](triangular-rest-two-return-walls.md)

For any other pentagon edge, let $d$ be its planar distance from the stable foot and $W$ the full pentagon width perpendicular to the edge. Write $u=q\cdot q_0$ for its neighboring wall. In the resting plane the tangential component of $q$ has length $(1-u)/d$. The missing polar comparison gives $u<u^2+(1-u)^2/d^2$, hence $u<1/(1+d^2)$. The opposite corner of the pentagon has wall evaluation $1-(1-u)W/d\ge-3$ by the volume-centroid inclusion $-P/3\subset P$. Combining gives

$$d(W-4d)<4.$$

With physical inradius $r$ the right side is $4r^2$. This inequality holds for every nonreturn edge of a stable face of any size. [Centroid inclusion](centered-asymmetry.md)

### Five ascending steps of edge-normal feet

Let $h$ be the planar distance to the returning line, now in physical units. The nine-face comparison census leaves just three one-return diagrams. In 68 and 104 the earlier exact certificate gives $h>3r/4$. The new diagram-69 certificate gives **$h>4r/7$**, independently of circumradius. It uses the original 17 tangent inequalities for the upper bound $h\le4r/7$, the three weighted opposition equations at labels 0, 1 and 2, and 67 positive-definite integer matrix blocks with zero rounding charge. [Wall-distance calculation](quadrilateral-rest-edge-distance.md)

Divide planar lengths by $h$, put the stable foot at $(0,0)$ and the returning line at $x=1$. Suppose its farthest corner is an endpoint $A=(1,a)$ with $a>0$. Traverse clockwise from $(1,0)$ through the other endpoint, then around the four nonreturn sides to $A$. Write $n_0=(1,0)$ and $d_0=1$. Let $n_i$ and $d_i$ be the outward unit normal and positive support of side $i$, for $i=1,2,3,4$ in traversal order. If consecutive outward normals differ clockwise by $\alpha_i\in(0,\pi)$, their intersection on the new line has signed tangential coordinate

$$\frac{d_i\cos\alpha_i-d_{i-1}}{\sin\alpha_i}$$

in the clockwise direction along that side. This is nonnegative because the side is uphill at its starting corner. Thus $\alpha_i<\pi/2$ and $d_i\cos\alpha_i\ge d_{i-1}$. The final turn from $n_4$ to $A$ also lies in $(0,\pi/2)$: at $A$ the last side's tangential coordinate is strictly positive and its support is positive. In a continuous clockwise angle coordinate the five turns sum to $2\pi-\arctan a$. This follows from the order of the outward normals and the location of $A$ between the last normal and the returning normal. The final radius is $L=\sqrt{1+a^2}$.

The separate one-step path from $(1,0)$ to $A$ along the returning line has turn $\arccos(1/L)$. By concavity of $\log\cos$ on the five-step path, $2\pi\le\arccos(1/L)+5\arccos(L^{-1/5})$. The right side increases with $L$ and equals $2\pi$ at $L=9\sqrt3$, by the quintuple-angle formula with $\cos\alpha=1/\sqrt3$. Hence $a\ge\sqrt{242}>15$. The general nine-face prize bound $R/r<23$ and $h>r/2$ give $a<46$. [Nine-face radius bound](ten-arrow-triangular-rest.md)

It suffices to keep just the first two turns $s=\alpha_1$ and $t=\alpha_2$. Put $d=d_1$, $e=d_2$. Concavity of $\log\cos$ for the three remaining turns gives

$$d\cos s\ge1,\qquad e\cos t\ge d,\qquad e\le L\cos^3\!\left(\frac{2\pi-\arctan a-s-t}{3}\right).$$

The last angle belongs to $(0,\pi/2)$. For each of $(D,\theta)=(d,s),(e,s+t)$, the opposite support of this side is at least the distance achieved by $A$. Since $n\cdot A=\cos\theta-a\sin\theta$, the width bound gives

$$D(a\sin\theta-\cos\theta-3D)<4(r/h)^2<49/4.$$

Two independent exact interval computations prove that these five necessary inequalities, even with the last bounds weakened to $\le49/4$, have no solution for $15\le a\le46$, $0\le s,t\le\pi/2$. The first covers 3,005 boxes using rational Taylor enclosures for the trigonometric functions. The second covers 2,395 boxes in rational half-angle parameters $\tan(s/2),\tan(t/2)$, bounding the last cosine by a cubic on its correct monotone branch. Both use outward bounds. For fixed lower coefficient $p$ in the width test, $D(p-3D)\le49/4$ leaves the permitted interval or its two outer portions. The tests carry the smallest allowable $d$ and largest allowable $e$ into $e\cos t\ge d$. Every terminal box is excluded. Thus the rim maximum cannot be an endpoint.

### Five internal diagonal perpendiculars

Remove one of the three pentagon corners off the returning edge. The rays from the stable foot to the endpoints of each incident side span less than $\pi/2$ because one endpoint goes uphill to the other. Their combined positive angular span is less than $\pi$. Thus the four retained corners still strictly surround the foot. If the new diagonal lacked a strictly internal perpendicular, this quadrilateral would have exactly one side with such a perpendicular, the original returning edge. Both branches of the earlier quadrilateral impossibility proof apply to these four points. The off-edge branch uses only their positions, the original returning wall's evaluation bound and the volume centroid. The endpoint branch uses $h>r/2$ and $R/r<23$. It needs no supporting wall on the new diagonal. Hence the diagonal has a strictly internal perpendicular. [Quadrilateral proof and scalar bound](nine-face-quadrilateral-returns.md)

If a returning-edge endpoint is removed and the four retained corners contain the foot strictly, the other three sides lack inside perpendiculars, so the diagonal must have one. Otherwise the removed ear spans an angle in $[\pi,3\pi/2)$ at the foot: the returning edge spans less than $\pi$ and the other side less than $\pi/2$. Its endpoint vectors have negative planar scalar product, which gives a strictly internal perpendicular on their chord, including the collinear case at angle $\pi$. This accounts for all five diagonals. In physical centroid coordinates each diagonal has strictly negative outward derivatives at both ends because projection onto the resting plane preserves these derivatives.

### Seventeen-edge census

The reference census assigned each of the three complete polar diagrams to physical faces, keeping orders compatible with its stated complementary-tree screen. For each order with a stable pentagon, the new checker reconstructs every compatible complementary tree. Its four pentagon edges form a directed path toward a single rim sink. An order is eliminated only when **every** compatible tree gives an endpoint sink.

| Diagram | Previously compatible pentagon orders on the frozen 549 layouts | Orders now excluded |
|---|---:|---:|
| Eight-arrow 68 | 20,338 | 7,268 |
| Eight-arrow 69 | 26,851 | 7,644 |
| Nine-arrow 104 | 39,352 | 11,194 |
| Total | 86,541 | 26,106 |

On the original 633 layouts the corresponding exclusions are 7,630, 8,015 and 11,764. No layout in the 549-layout reference set loses all placements. Whether a pentagon with an off-edge sink can qualify remains open. [Reference assignment census](nine-face-quadrilateral-returns.md)

Extract the archive and run `python -B -S replay.py` to reproduce the three wall certificates, both geometric exclusions and the census totals. Add `--recount` to enumerate the assignments using Node.js.
