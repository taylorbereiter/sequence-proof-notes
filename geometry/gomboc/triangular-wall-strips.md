# Triangular side faces around a polygonal face

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**In a uniform 17-edge solid with exactly one stable resting face, one unstable corner and no saddle, at most three consecutive sides of a polygonal face can carry triangular faces with the same apex.** Together with the lower bound of 17 edges, this gives a lower bound of 18 for a qualifying solid containing four such walls. The fourth triangle is impossible at 17 edges for every choice of lengths and angles.

The triangles in this statement are true faces. If $x_0,\ldots,x_\ell$ are successive distinct corners of a polygonal face and $v$ is a corner outside its plane, the condition requires all $\ell$ triangles $vx_{i-1}x_i$ to be faces. The resting face and unstable corner may lie anywhere. Seven of the original 633 layouts have such a run of at least four, namely 147, 174, 175, 176, 177, 186 and 187. The original 74,526-assignment census already excluded the last six. At least three triangles occur on 63 original layouts, including 36 still represented at the beginning of this calculation. A run of five occurs on just one original layout, 186. [Starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-hexagon-width-joint-census.zip)

## Moving two corners at exactly the same center of mass

Three consecutive triangular walls admit an explicit one-parameter deformation that keeps every other corner, the solid's volume and the entire uniform centroid fixed. This construction works for a convex polyhedron of any edge count.

Write $A,X,Y,B$ for the four successive base corners beneath the three triangles. Both $X$ and $Y$ are trivalent: around each one the two indicated triangles and the base face complete its vertex link. Deleting $X$ removes the tetrahedron $vAXY$, since each other vertex belongs to the tangent cone at $X$ and lies strictly beyond the triangle of its three neighbors. The new edge $AY$ replaces $XY$ at $Y$, which is still trivalent. Deleting $Y$ then removes $vAYB$. Together the two tetrahedra make the pyramid over the quadrilateral $AXYB$ with apex $v$. The same decomposition applies to a quadrilateral pyramid, where the retained core has zero volume.

The cap's mass and centroid depend only on the quadrilateral's area and planar centroid. In fact its volume is the base area times the altitude divided by three, and its centroid is $(v+3g)/4$ for base centroid $g$. The retained core is fixed, so it suffices to preserve these two planar data.

Use affine coordinates in the base plane with $A=(0,0)$, $B=(1,0)$ and $X,Y$ above the line $AB$. Let $D$ be twice the area, $g=(g_x,g_y)$ the area centroid, $G=3g_x$ and $H=3g_y$. With $k$ the height of $Y$, the complete quadrilateral is given by

$$h=\frac{D(H-k)}{D-k},\qquad p=\frac{(DG-k)h-D(D-k)}{DH},$$
$$X=(p,h),\qquad Y=\left(\frac{DG-k-(D-k)p}{D},\ k\right).$$

Indeed the diagonal $AY$ divides the quadrilateral into triangles of twice-areas $k$ and $D-k$. Their centroid equations give $3Dg=kB+DY+(D-k)X$. Substitution in $\det(Y,X)=D-k$ gives the displayed $p$. Conversely these equations reconstruct both moments. The four positively oriented corner-triangle determinants are $k,h,D-k,D-h$. Because $D-H=(D-h)(D-k)/D>0$ in the original quadrilateral, the allowed interval for a strictly convex quadrilateral is exactly $0<k<H$. At its lower endpoint $Y$ reaches $(D/H,0)$ beyond $B$. At its upper endpoint $X$ reaches $(1-D/H,0)$ beyond $A$.

**Both moving corners travel on straight lines.** Simplifying their coordinates gives

$$X=\bigl(1-D/H+(G-1)h/H,\ h\bigr),\qquad Y=\bigl(D/H+(G-2)k/H,\ k\bigr).$$

Their positions satisfy $(D-h)(D-k)=D(D-H)$. This controls physical changes of the face layout. With all other corners fixed, the signed determinant of any four corners is at most bilinear in $h,k$, by multilinearity in homogeneous coordinates. The relation $hk=D(h+k-H)$ reduces it to $c_0+c_1h+c_2k$. Multiplication by the positive $D-k$ gives a polynomial of degree at most two in $k$. With rational input, the first new face incidences along this motion can therefore occur only at rational or quadratic algebraic parameters, apart from the explicitly given free-interval endpoints. The physical component containing the original shape is determined by checking the strict support signs of cyclically ordered triples in each face against every vertex outside it. All required coplanarities persist by construction. The same degree bound covers a newly flattened corner of a polygonal face by taking any presently exterior vertex as the fourth argument.

The contact tests have degree at most four. Set the unchanged centroid to zero and fix the physical Euclidean metric. An oriented corner-edge test is $x_i\cdot(x_j-x_i)$. For a face with consistently oriented normal $n$ and boundary edge $i\to j$, the side of the projected foot is read from $n\cdot(x_i\times x_j)$. Indeed the perpendicular foot is a multiple of $n$, so its contribution to this scalar triple product vanishes when expanding the planar edge test. A triangular face normal is the sum of three cross products of corners. The base face can use its fixed normal. Every such cross product is affine in $1,h,k$ after eliminating $hk$, and the physical corner positions are also affine in these three quantities. Products of two of these expressions become polynomials of degree at most four after multiplication by $(D-k)^2$. Thus exact univariate sign tests, through quartics, suffice to decide every nondegenerate equilibrium signature along a specified fixed-core two-corner motion. The degree claims also hold under any fixed affine change of coordinates followed by evaluation in the Euclidean metric.

Other faces of the solid may restrict this planar interval. They always permit an open subinterval around the original configuration. The moved vertices lie only on the base and the three triangular faces. Coplanarity therefore persists, and all strict supporting-plane and face convexity inequalities persist near the starting value. For longer runs of $\ell\ge3$ triangles this gives a local rational parametrization with $2\ell-5$ freely varying real parameters at fixed volume and centroid. Choose all but two adjacent internal corners freely in the base plane and subtract the area and first moments of that fixed portion of the cap. The formula recovers the other adjacent pair with one further free scalar. Rational input coordinates and parameters give rational output corners.

## Exact checks on physical shapes

The archive changes the two indicated corners on both sides of the original configuration for all 36 starting layouts with a run of at least three. It verifies every face plane, convex polygon, total volume and all three centroid coordinates on the 72 resulting rational solids. These certificates also identify cases where whole continuous families cannot qualify. Throughout the fixed-layout deformations, the neighbors of every corner outside the run and its apex stay fixed. When the radius derivative is strictly negative along every edge leaving such a corner, it remains strictly unstable at the common volume centroid. The reference solids on layouts 144, 150, 156, 163, 168, 170 and 171 each retain at least two such corners throughout their entire fixed-core, fixed-volume, fixed-centroid family. These seven conclusions concern specified geometries. The marked equilibrium proofs below concern all convex realizations of the specified layouts. [Reference coordinates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain-chart-atlas.zip)

| Layout | Starting assignments | Ruled out here | Remaining |
|---|---:|---:|---:|
| 147 | 177 | 177 | 0 |

Applied on their own, these 177 marked certificates leave 74,349 assignments on 515 layouts. The global prize bounds remain 17 and 278 edges.

## Reproduction

Extract the new archive and run `python -B -S replay.py DIRECTORY`, where `DIRECTORY` holds the three earlier ZIPs pinned in `sources.json`. Add `--prior` to reconstruct the starting ledger using its published components. The proof checker verifies the layout bindings and every matrix certificate in exact integer arithmetic. It also enumerates the triangular face runs and tests the rational physical deformations. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-triangular-wall-strips.zip)

The proof has 98 nearest-plane certificates and 79 signed-volume certificates, with 16,796 positive-definite matrices. The largest exact rounding charge was 9,441,663,055 out of 10,000,000,000. Two of the marked sources also occur in the endpoint-rooted Hamilton-path study. A clean replay of the previous census and the entire archive took 21.28 seconds. The archive contains 54,975,008 bytes and has SHA-256 2767ae1db2870009b73c7b1d79b50fe829a76017b100c114ada971de6b07d7cd.
