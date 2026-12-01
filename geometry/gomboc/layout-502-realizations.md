# Two parameters recover the three corners of layout 502

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2026. Research preprint awaiting external mathematical review.

A subsequent proof shows that every affine image of every realization over the specified integer core has at least two unstable corners. It also covers nearby affine-normalized cores. [Unrestricted affine-family exclusion](layout-502-unrestricted-affine-family.md)

Fix the seven marked corners of the pentagonal bipyramid obtained by deleting corners 0, 1 and 3 from the ten-corner, seventeen-edge layout 502. **Two real numbers determine all three missing corners.** One parameter moves corner 0 along a line. Increasing the other parameter strictly reduces the tetrahedral volume at corner 1 and strictly increases the tetrahedral volume at corner 3. For the integer bipyramid supplied here we determine exactly which parameter pairs give the desired polyhedron. The equilibrium question for layout 502 remains open.

## The fixed core and its three lines

The nine face cycles, in the published atlas labeling, are `687`, `698`, `067`, `1782`, `2893`, `0496`, `07154`, `1235`, `3945`. Each independent set of three degree-three vertices gives a pentagonal bipyramid after removal. The three choices are $(0,1,3)$, $(0,2,5)$ and $(1,3,4)$. The following description uses the first. Its core has tips 7 and 9 and a belt containing the edge $2$–$5$. The five belt vertices need not lie in one plane. [Atlas and core census](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/seventeen-edge-corner-cores.md)

Write $P_{ijk}$ for the plane through the indicated core vertices. The incident face planes give three lines determined by the core alone.

| Missing corner | Fixed line | Point on that line |
|---|---|---|
| 0 | $P_{496}\cap P_{754}$ | 4 |
| 1 | $P_{782}\cap P_{754}$ | 7 |
| 3 | $P_{289}\cap P_{945}$ | 9 |

Each intersection is a line, because its two planes give distinct facets of the original solid. The cutting triangle opposite each deleted corner separates that corner strictly from the rest of the core vertices off the triangle. In particular its plane is transverse to the corner's line.

Define $[i,j,k,l]=\det(x_j-x_i,x_k-x_i,x_l-x_i)$. Corner 0 is determined by the positive parameter $\alpha=-[4,6,7,0]/[4,6,7,2]$. Put $D=[2,5,7,9]\ne0$. The affine coordinates

$$X(p)=\frac{[2,5,p,9]}D,\qquad Y(p)=\frac{[2,5,7,p]}D$$

vanish on the line $2$–$5$ and identify the quotient plane with coordinates in which $7=(1,0)$ and $9=(0,1)$. Let $s=-Y(x_1)$ and $t=-X(x_3)$. These are positive and give the respective volumes of the two removed tetrahedra divided by the core tetrahedral volume $|D|/6$. The line through 7 gives $(X(x_1),Y(x_1))=(1+a s,-s)$. The line through 9 gives $(X(x_3),Y(x_3))=(-t,1+b t)$. Both $a$ and $b$ are determined by the fixed core.

The diagonals of the strictly convex face $1235$ meet in their interiors. Its diagonal $2$–$5$ projects to zero, so the two coordinates of $1$ and $3$ lie on opposite rays. Thus $1+a s>0$ and $1+b t>0$, and there is a unique $u>0$ with

$$u=\frac{1+a s}{s}=\frac{t}{1+b t},\qquad s=\frac1{u-a},\qquad t=\frac{u}{1-bu}.$$

The positive denominators impose $u>a$ and $bu<1$. The first volume decreases strictly with $u$ and the second increases strictly. They determine corners 1 and 3 on their respective lines. Equivalently their common wall through $2$–$5$ has equation $X+uY=0$. Once 2, 5, 7, 9 specify an affine frame, nine coordinate values specify the other three core corners. All convexity and core incidences still apply.

## Exactly which parameters give the required faces

Seven of the original nine supporting planes are fixed by triples of retained corners. The plane $067$ depends affinely on $\alpha$ through its oriented determinant against any specified test point. The plane $1235$ has the equation above. Substitute the three reconstructed points into the strict support tests for vertices outside each specified wall. For a fixed wall tested against 1 or 3, clear the positive denominator $u-a$ or $1-bu$. For $067$ tested against 1 or 3 the same operation gives a bilinear polynomial. For $1235$ tested against 0 the dependence is already bilinear. Thus each required sign is of the form

$$A+B\alpha+Cu+D'\alpha u>0.$$

The signs of the determinant for $067$ are oriented using core point 4, which stays strictly on its inner side throughout $\alpha>0$. For the wall $1235$, the inner sign is $X+uY>0$, since 7 lies on that side. All old incidences hold by the construction. Strict support with the listed incidence sets suffices. Every prescribed edge has two supporting planes in common and has exactly its two endpoints on both. Its endpoints are distinct because they have different facet incidences. These segments are true edges and form a closed boundary cycle on each prescribed facet. Every edge on these facets already borders two of them. The facet adjacency graph of a convex polyhedron is connected, so these are all the facets. Each slice at fixed $u$ or fixed $\alpha$ is therefore an interval, possibly empty.

For the supplied integer fixture $a=-13/6$ and $b=-150/13$. The original parameters are $\alpha=86/247$ and $u=13/30$. The verifier reconstructs the seventeen distinct primitive support polynomials. Sixteen have nonnegative coefficients and at least one positive coefficient. The remaining one is $56\,244-37\,297\alpha$. Hence **every** pair

$$0<\alpha<56\,244/37\,297,\qquad 0<u<\infty$$

gives this face layout over the fixed core, and all its realizations over that core arise this way.

The program also constructs eighteen distinct triangulations of the whole physical solid across all three independent triples. Three use eight tetrahedra and fifteen use nine. On each of forty-nine exact rational realizations, all eighteen give the same volume and first moment and all sixty-six distinct tetrahedra have their predicted orientations. The integer fixture has volume $12\,286\,350$ and centroid $(49\,792\,969,47\,570\,443,22\,007\,269)/172\,440$. Run `python -B -S e17dual_502_chart.py` from the extracted archive. It uses standard Python. The only optional dependency in the files is needed to discover a new harmonic embedding from scratch.

The 21,106-byte archive has SHA-256 `8dbf27406141aec4709297e98da2319206294cc743b9669a9e1142d304dd21f5`. [Exact coordinates, proof and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-502-realizations.zip)
