# At least four walls are visible from above

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. External mathematical review is pending.

**If a uniform 17-edge polyhedron has exactly one stable face, one unstable corner and no saddle, stand it on the stable face. At least four of its other eight faces must show positive area in a view from directly overhead.** A vertical wall has zero overhead area. The arrangement and sizes of the faces can vary continuously. The conclusion covers all 74,237 assignments in the [initial classification](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-wall-strip-face-path-joint-census.zip).

## Projection and the volume centroid

Here is a general inequality without any equilibrium or edge-count assumption. In a convex body of positive three-dimensional volume $V$ let $h$ be a supporting plane, $r$ the height of the uniform centroid above it, and $H$ the greatest height. Project the entire body onto $h$ along any fixed direction transverse to $h$, and write $A$ for the area of the image. Then $Ar\ge V/2$. The constant is attained by straight prisms along the projection direction.

To prove it, label each parallel fiber by its projection on $h$ and use normal height as its coordinate. This joint coordinate change is a shear of determinant one. A nonempty fiber of height length $\ell$ begins at nonnegative height. Its first height moment is at least $\ell^2/2$. Integration over the image and Cauchy–Schwarz give $Vr\ge V^2/(2A)$.

There is a sharp height-dependent improvement. Put $x=V/(AH)$ and $t=r/H$. For $x\ge1/3$,

$$t\ge\frac{9x^2-2x+1}{16x}.$$

Indeed let $a(s)$ denote the area of the horizontal section at height $sH$, divided by $A$. Oblique projection between the two parallel planes translates that section, so $a(s)\le1$. Coning any section to a highest point shows that $a(s)/(1-s)^2$ is nondecreasing for $0\le s<1$. Compare $a$ to $c$ equal to one up to $s_0=(3x-1)/2$ and to $((1-s)/(1-s_0))^2$ thereafter. Both densities have integral $x$. Their difference first has nonpositive sign and then nonnegative sign, so the true first moment is at least that of $c$. Integrating gives the displayed bound. A prism with a pyramid on its complete top attains equality, including the limiting cases of a simple pyramid and a prism.

Write the polyhedron relative to its volume centroid as $q_i\cdot y\le1$. Let $b_i$ be the fraction of its volume in the pyramid joining facet $i$ to the origin. Its facet area is $3Vb_i|q_i|$, and $\sum b_iq_i=0$ by surface area balance. For projection along $w$ onto facet plane $h$, either the forward or the backward-facing walls tile the image up to area-zero overlaps. The area Jacobian for a face is $|(q_i/|q_i|)\cdot w|/|(q_h/|q_h|)\cdot w|$. Thus

$$\frac{Ar}{3V}=\frac{\sum_i b_i|w\cdot q_i|}{2|w\cdot q_h|},\qquad r=1/|q_h|.$$

The zonotope $Z=\sum_i[0,b_iq_i]$ is centrally symmetric about zero. Its support function is the numerator divided by two. The previous inequality, in every direction, therefore puts the whole segment $[-q_h/6,q_h/6]$ in $Z$. This explicit simultaneous comparison holds for every facet in every convex polyhedron with origin at the volume centroid. Directions parallel to the plane follow by continuity. More generally, any lower bound $\alpha_h$ on $Ar/(3V)$ independent of the projection direction gives $\pm\alpha_h q_h\in Z$.

## Overhead walls of a seventeen-edge candidate

For the stable facet $h=0$, scale $|q_0|=1$. The prior opposite-ray theorem bounds $t$ by $0.3252$ for a seven-step longer branch and by $27/91$ for a six-step longer branch. If $x<1/3$, the centroid bound $t\ge1/4$ already gives $Ar/(3V)>1/4$. For $x\ge1/3$ the new comparison bounds $x$ above by $311/500$ and $683/1250$ respectively. The function $(9-2/x+1/x^2)/48$ decreases on $[1/3,1]$ and bounds $t/(3x)$ from below there. Consequently one may use $\alpha_0=87/500$ or $181/1000$ for the two depths. [Opposite-ray and upright-height theorems](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/endpoint-face-path-complete.md)

The strictly upward-facing facets are exactly the labels in $S=\{i:q_i\cdot q_0<0\}$. The preceding area identity for $w=q_0$ gives $\sum_{i\in S}-b_iq_i\cdot q_0\ge\alpha_0$. The root and its two children have positive inner product with the root. Across the four rooted tree shapes, this leaves only $4\cdot2^6=256$ subsets. At tree depth $d$, the negative projection is at most $\cos^{d+1}(\pi/(d+1))$ for $d\ge2$. Multiply the cosine bounds on each turn by the final projection cosine, and apply the triangle inequality for the angles followed by concavity of log cosine. Together with the centroid pyramid bounds $b_i\le1/4$, this rules out many subsets immediately. [Pyramid fractions, opposition measures and the depth bound](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/nine-face-pyramid-masses.md)

For the remaining subsets the verifier builds the matrix $G_{ij}=q_i\cdot q_j$. For each face it uses positive semidefinite matrices $4b_i G$ and $(1-4b_i)G$, enforces the sum of the true volume fractions and the vector balance, and sums the specified overhead projections. A zonotope row for $h$ writes $-\alpha_hq_h=\sum a_i b_iq_i$ with $0\le a_i\le1$. Its coefficient at $h$ may be taken zero by dropping that term and rescaling all other terms by $\alpha_h/(\alpha_h+a_hb_h)$. Splitting the mass block into $4a_i b_iG$ and $4(1-a_i)b_iG$ and taking inner products supplies the model equations. Where needed the checker includes the separate uniform-centroid opposition weights $W_{hi}$, with $\sum_iW_{hi}=3$, $\sum_iW_{hi}q_i=-q_h$, $W_{hi}\le10/9$, and $W_{hi}\le12b_i$ or $8b_i$ across a true edge. The known ascent and reattachment signs, the root radius bound, ancestor cosine bounds and the assumed overhead signs apply to every positively scaled matrix. [Unrestricted six rooted trees](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-280-polar-shadow-trees.zip)

The actual surviving sign subsets are reported below. The numbers correspond to preorder labels starting at the stable face 0. Each list of parents describes corners numbered 1 through 8 in the polar. Braces enclose the possible sets of strictly upward-facing facets.

| Parents of labels 1 through 8 | Sign subsets left by this test |
|---|---|
| 0,1,2,3,4,5,6,0 | {4,5,6,7}, {3,4,5,6,7}, {2,3,4,5,6,7} |
| 0,1,2,3,4,5,5,0 | {4,5,6,7}, {3,4,5,6,7}, {2,3,4,5,6,7} |
| 0,1,2,3,4,5,4,0 | {3,4,5,6,7} |
| 0,1,2,3,4,5,0,7 | {3,4,5,6}, {4,5,6,8}, {3,4,5,6,8} |

Every listed set contains all descendants of each of its members in the indicated tree. Once a face on a branch is visible from above, all faces farther down that branch must be visible. At most one wall can be exactly vertical. Indeed, a zero root dot product may be assigned either sign in the weak inequalities and contributes zero area. Two independent zero entries would give four surviving patterns obtained by toggling those two labels. No row of the table contains all four.

No listed sign pattern establishes a physical realization. Considering only the two connected sign regions in the dual graph and their crossing behavior around its polygonal faces leaves at least one listed sign pattern for every starting assignment.

After extraction run <code>python -B -S replay.py</code> with standard Python. Of 256 possible sign subsets, 68 fail the elementary area sum and 178 have matrix certificates. The verifier certifies the rational constants, regenerates the signed matrix equations, and verifies all 6,934 positive definite integer matrices in both index orders with zero rounding charge. Use <code>--archives DIRECTORY</code> to authenticate the shape inputs against the source archives. Add <code>--graph</code> to reproduce the check for connected sign regions and cyclic face crossings on each marked layout.

[Download the exact proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-overhead-facets.zip)
