# Volume restrictions around the interior edge of a tetrahedral partition

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Mathematical preprint awaiting external review.

**In 56 of the remaining seventeen-edge layouts, six tetrahedra surround a specified interior edge and obey the same inequality.** Write their volumes in the supplied cyclic order as $a,b,c,d,e,f$. Then

$$
f < \frac{(a+b)(d+e)}{c}
+\max\left\{\frac{a(c+d+e)}{b},\frac{e(a+b+c)}{d}\right\}.
$$

Thus if the first five volumes lie between $u$ and $v$, the sixth is strictly less than $7v^2/u$. In particular, five equal pieces of volume one force the sixth below seven. The volumes of the two tetrahedra outside the ring are unrestricted by this test. The result holds for every full-dimensional convex realization of each indicated layout, irrespective of its balance points. It excludes mass assignments within these layouts. The layouts themselves remain candidates. [Current lower-bound census](551-volume-portfolio.md) · [Chart records and exact replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ring-volume-bounds.zip)

Two examples are the layouts omitted by templates 109 and 136. In layout 512 the axis runs between corners 6 and 8 and the rim is $7,1,3,4,5,9$. In layout 589 the axis joins corners 6 and 9 and the rim is $8,2,4,5,3,7$. A ring tetrahedron uses both axis endpoints and two consecutive rim corners. The last tetrahedron in the inequality uses the last and first rim corners. All labels refer to the project's ten-corner atlas. [Layout templates and labels](ten-vertex-templates.md)

## A planar proof

Remove leaf tetrahedra from the eight-piece partition. Each removal cuts off a three-edge corner by the plane through its neighbors and leaves a convex polyhedron. The remaining tetrahedra form a ring about one interior edge $AB$. Write the rim corners as $R_0,\ldots,R_{k-1}$. Project along $AB$ onto a plane, with their common projected pole as origin, and let $q_i$ be the projected rim vectors. [Proof of the partition structure](optimal-volume-templates.md)

The $q_i$ form a convex polygon in cyclic order with the origin strictly inside. Indeed, the triangles from $A$ and $B$ to a rim edge lie in supporting planes with opposite signs of their axial normal components. A positive combination gives a supporting plane parallel to $AB$ through that edge. Three consecutive projected rim points cannot be collinear. Their supporting plane would then contain a physical face with neither pole, or three collinear original corners. The projected triangles from the origin have areas proportional to the ring volumes, with the same positive factor for every sector.

Call a crossing at $i$ *good* when the segment $q_{i-1}q_{i+1}$ meets $[0,q_i]$. The intersection is $t_i q_i$ with $0\le t_i<1$. This is guaranteed if $A,R_{i-1},R_i,R_{i+1}$ share a physical face, and likewise for $B$. The projected quadrilateral is convex and its diagonals meet internally. Projection is injective on that supporting plane. The six-sector layouts stated above have four consecutive guaranteed crossings.

Let $m_i$ be the sector volume for $q_i,q_{i+1}$, including the closing sector $m_{k-1}$. With $q_0,q_1$ as a linear basis, write $b_j$ for the coefficient of $q_1$ in $q_j$. Its first two values are 0 and 1. Intersecting the segment at $i$ with the line through $q_i$ gives

$$
b_{i+1}=\frac{m_{i-1}+m_i}{m_{i-1}}t_i b_i
-\frac{m_i}{m_{i-1}}b_{i-1},\qquad m_{k-1}=-m_0 b_{k-1}.
$$

The first identity follows by taking signed areas against $q_i$ and using the two adjacent sector areas. The second follows by taking signed areas against $q_0$. The expression for the closing volume is affine separately in each of the $k-2$ crossing parameters. Its maximum on the unit cube is therefore attained at a binary word. For six sectors the largest of the sixteen values is the displayed bound, attained in the cube at one of the words 1011 or 1101. The verifier expands each expression after multiplying by the positive denominator $abcd$ and checks domination coefficient by coefficient. The all-zero word has a strictly smaller value and has positive interpolation weight whenever every $t_i<1$. This gives the strict inequality.

For five sectors the corresponding bound on the fifth volume is $a(c+d)/b+d(a+b)/c$. With the other volumes all equal to one, the strict upper bounds are 4, 7 and 12 for rings of five, six and seven, respectively. These constants are sharp for convex projected polygons with the stated good crossings. For unit nonclosing volumes start from $q_0=(1,0), q_1=(0,1)$ and use $q_{i+1}=2t_iq_i-q_{i-1}$. Perturb the words 101, 1011 and 11011 by replacing 0 with $\epsilon$ and 1 with $1-\epsilon$. For sufficiently small positive $\epsilon$ each resulting polygon is strictly convex, surrounds the origin, and approaches its asserted closing area ratio. The checker verifies every triple orientation and every sector area as a polynomial near zero. Sharpness on a particular labeled polyhedron would be a stronger assertion.

## Coordinates for all 85 layouts

A failed crossing requires the two consecutive angular gaps beside it to sum to more than a half-turn. Two failures on disjoint pairs of gaps are impossible. In a ring with at least four sectors, at most two crossings fail and any two failures are consecutive. Omit a sector adjoining all failures. Traversing the other sectors gives $k-2$ ordinary triangular section steps, and the omitted sector still supplies its closing volume equation. Attached leaf tetrahedra add the remaining steps. Four initial corners and six steps recover the ten corners.

For 66 layouts a single strip of tetrahedra, fixed by its labels in advance, has all its crossings guaranteed by physical faces. The published selection has 56 rings of six and ten rings of seven. For each of the other 19 layouts the checker constructs a cover by two strips. At least one works at every realization. Alternatively one fixed strip per layout suffices with an enlarged triangle at uncertain crossings. Only one enlargement is necessary in the selected strips for 18 layouts and two suffice for the last layout, 510.

For the enlarged construction, write $z=(m_i R_{i-1}+m_{i-1}R_{i+1})/(m_{i-1}+m_i)$ in the plane $ABR_i$. Its barycentric coordinates at $A,B$ are nonnegative: the two boundary support planes through $AR_i$ and $BR_i$ put $z$ on their inward sides. Its third barycentric coordinate $t$ satisfies

$$
1-\frac{M}{m_{i-1}+m_i}<t<1,
$$

where $M$ is the sum of the ring volumes. The upper bound follows from the positive area of the projected triangle of the three consecutive rim corners. The lower bound follows from the positive area of the complementary polygon obtained by omitting $q_i$ and closing by the chord $q_{i-1}q_{i+1}$. Consequently $z$ belongs to the triangle with corners $R_i$, $HA+(1-H)R_i$, $HB+(1-H)R_i$, where $H=M/(m_{i-1}+m_i)$. This uses only masses and already reconstructed corners.

At fixed positive masses every new corner is an affine combination of previous corners once its section parameters are chosen. Every signed four-corner volume is separately affine in the parameter block for each step. To see the latter, fix all the other parameters and vary the newly created point. Each later corner changes by a scalar multiple of the same displacement. The determinant of three corner differences changes affinely since terms containing two parallel displacements vanish. Thus all 210 signed tetrahedral volumes simultaneously belong to the convex hull of their joint endpoint values. The same interpolation weights apply to all of them, including to zero volumes forced by physical coplanarity. This permits stronger tests than independently bounding each volume.

## Replay

Extract the archive and run `python -B -S check_ring_volume_bounds.py` with assertions enabled. The checker uses only the Python standard library. It reconstructs the 85 layouts from the pinned portfolio input, checks the symbolic bounds and sharp examples, and verifies the section barycentric coordinates on an exact convex realization of each layout. Every selected strip is recorded with its corner labels and cell sets.
