# Two 272-edge solids and a 277-edge balance refinement

Research directed by Taylor Bereiter. Construction and computational proofs by OpenAI Codex. The starting solid descends from Tancredi Schettini Gherardini’s MIT-licensed construction. This computational preprint awaits external review. [Upstream construction and original verifier](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)

The 278-edge construction remains the upper bound. The following three convex solids have uniform density. Each has precisely one saddle and one surplus equilibrium at its own volume centroid. The first two solids have different numbers of faces and vertices and therefore different combinatorial types. [Coordinates, exact checkers and replay instructions](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-cap-collapse-near-misses.zip)

| Solid | Faces | Edges | Corners | Stable faces | Saddles | Unstable corners |
|---|---:|---:|---:|---:|---:|---:|
| Cap flattened to a line | 126 | 272 | 148 | 1 | 1 | 2 |
| Cap flattened to a plane | 125 | 272 | 149 | 2 | 1 | 1 |
| Refined surplus corner | 129 | 277 | 150 | 1 | 1 | 2 |

### Removing six edges

Represent a physical wall $n\cdot x\le h$ by the polar point $n/h$. Choose four affinely independent polar points as a frame. For each point in the selected cap, write its four affine coordinates in this frame, multiply them by the four listed weights and divide by their new sum. Keep every other point fixed and take the convex hull. The resulting extreme points specify the walls of the new physical solid. The archive includes the 278-edge input and rechecks both operations in rational arithmetic.

| Result | Four original wall labels | Moved labels | Weights |
|---|---|---|---|
| One rest, two tips | 47, 54, 70, 76 | 78, 96 | 0, 0, 1, 1 |
| Two rests, one tip | 13, 26, 36, 121 | 14, 80, 81, 86 | 1, 1, 0, 1 |

In both cases one new wall direction survives. The first hull loses three original walls and gains one. The second loses four and gains one. In the new solids’ own wall numbering, the extra tip on the first hull is the intersection of walls 54, 70 and 94. The saddle lies on the edge shared by walls 70 and 94. On the second hull the two stable faces are 0 and 79, and the saddle lies between walls 13 and 79.

### Moving a surplus corner toward loss of balance

A separate sequence of cap deformations produced the 277-edge starting solid supplied in the archive. We varied its face and vertex coordinates with all original incidences enforced. Both the starting and refined rational solids have the same labeled face lattice, one rest, one saddle and two tips. In both, walls 124, 125 and 127 meet at the surplus tip, and walls 124 and 127 share the saddle edge.

For a corner $v$, a neighboring corner $w$ and the true volume centroid $g$, define the radial slope along the directed edge by

$$
c(v,w)=\frac{(v-g)\cdot(w-v)}{\|v-g\|\,\|w-v\|}.
$$

A strictly negative value means the distance from the centroid initially decreases when moving along that edge. At the specified surplus corner, the largest slope over its incident edges changes as follows.

| 277-edge realization | Certified interval for largest slope |
|---|---|
| Starting coordinates | $[-0.002726779679,-0.002726779678]$ |
| Refined coordinates | $[-0.000007871560,-0.000007871559]$ |

The magnitude decreased by a factor between 346 and 347. All outgoing slopes at the refined corner are still negative, so this corner remains a distinct unstable balance point. The factor measures a single angular condition on the two supplied realizations. It gives no bound on the size of a deformation needed to attain a qualifying solid.

### Reproduction

Install Python 3, NumPy and SciPy, extract the archive and run `python -B replay.py`. One verifier uses proposed hull intersections and checks the supporting walls, incidence and equilibrium signs exactly. The other clips every pair of planes directly, integrates the volume centroid and checks equilibria independently. The replay also compares the labeled face lattices of the two 277-edge realizations and certifies the slope intervals by squaring rational quantities after determining their signs. [Qualifying 278-edge coordinates and verifiers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)
