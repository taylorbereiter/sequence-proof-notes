# Seventeen-edge layout 519 cannot have just one stable face and one unstable corner

Research directed by Taylor Bereiter, with proof development, computation and independent certificate replay by OpenAI Codex. December 2, 2026. Computational preprint. External mathematical review is pending.

**Theorem.** No uniform-density convex polyhedron with the face incidences of atlas layout 519 has exactly one stable face, one unstable vertex and no other equilibria, all nondegenerate. Its ten vertices admit four triangular, three quadrilateral and two pentagonal faces. The proof applies to every realization, including those with no geometric symmetry. An earlier argument excluded the mirror-symmetric realizations of this layout. The unrestricted exclusion brings the project's outstanding count from 549 to 548 ten-corner layouts at seventeen edges. The overall edge-count interval remains 17 through 278. [Previous census and the 278-edge example](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/README.md)

In native atlas labels the nine oriented faces are (0,2,1), (0,7,6,2), (0,1,3,8,7), (1,2,6,9,3), (4,6,7), (4,7,8,5), (3,9,8), (4,5,9,6) and (5,8,9). One relabeling interchanges 0 and 2, 6 and 7, and 8 and 9. This relabeling identifies cases across the set of all realizations, regardless of whether a particular realization has a reflection.

## Counting everything that could qualify

The complementary-tree theorem allows a choice of nine physical edges pointing uphill to the unstable corner. The remaining eight edges give uphill steps on the polar to the vertex corresponding to the stable face. Both comparisons use the same physical volume centroid. A small generic change of metric handles incidental zero derivatives under the nondegeneracy hypotheses. The signed inequalities in all numerical certificates use weak comparisons. [Complementary-tree proof](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/shadow-pair.tex)

The standalone verifier regenerates all 5,278 spanning trees. The established nine- and ten-node shape obstructions, angular bounds and fan certificates leave 1,784 rooted vertex trees with 4,928 choices of a resting face. The relabeling pairs these into 2,464 joint cases.

| Exhaustive step | Joint cases remaining |
|---|---:|
| Earlier shape and fan tests, up to relabeling | 2,464 |
| Required incoming edges at a triangular stable face | 2,001 |
| Dual requirement at a trivalent unstable corner | 1,170 |
| 334 previously proved geometric certificates transferred to this layout | 135 |
| 115 geometric certificates checked on this layout | 0 |

For the first local rule, let the perpendicular foot of the centroid lie strictly inside a triangular face. At a nonobtuse corner, the direction toward that foot has positive scalar product with both incident edge directions. The triangle can have only one obtuse angle. At that corner the same scalar product is positive for at least one incident edge, since the direction to the foot is a positive combination of the two edge directions. At least two edges therefore have their perpendicular foot in their relative interiors. Along either such edge neither endpoint takes an uphill step to the other. Both edges belong to the complementary polar tree and touch its root. The same planar argument on the polar triangle dual to a trivalent unstable vertex forces at least two incident edges in the primal tree. The polar is formed about the physical centroid throughout. This second use needs only the strict contact at its triangular face. [Detailed triangle argument](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/triangular-rest-two-return-walls.md)

The 334 reused sources each come with an explicit vertex bijection. The verifier reconstructs their marked trees, rechecks the tetrahedral subdivisions on layout 519, checks every required flat face, sector or signed volume, and replays each integer matrix certificate. [Shared tetrahedral proofs](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/axial-fan-exceptions.md)

## Joining the two physical contacts

The local certificates use positive semidefinite Gram matrices of the centered physical and, where needed, polar vectors. Multiplying a Gram matrix by a nonnegative cell-volume fraction or barycentric weight gives another positive semidefinite matrix. Stars of tetrahedra and partitions into positive cells impose exact volume and first-moment identities. For a tetrahedron with four corner vectors, its centroid is one quarter of their sum. Summing these weighted centroids must give the origin. Linear relations, signed comparison rows and exact positive-definiteness tests then exclude that tree or joint assignment.

| Local certificate method | Files | Positive matrix blocks |
|---|---:|---:|
| Primal partitions | 38 | 904 |
| Joint partition with a specified resting face | 2 | 18 |
| Resting-foot barycentric weights and volume moments | 13 | 314 |
| Joint origin-pyramid and polar opposition weights | 54 | 1,350 |
| Origin pyramids and an additional peak-centered star | 4 | 134 |
| Assigned nearest points and volume moments | 4 | 51 |

For the barycentric test, the true resting foot y on a selected face F has a representation y=Σλᵢxᵢ with nonnegative λᵢ summing to one over the corners of F. Introduce matrices λᵢG summing to G. Each point a on F satisfies y·a=|y|². Thus for any vertex v one has y·(a−v)≥0, with equality for v on F. The centroid asymmetry bound gives y·v≥−3y·a. Each becomes a linear condition on the new matrices. For any chosen uphill boundary step u→b on F, let c be the other neighbor of u around F. The vector y−u is a positive combination of b−u and c−u. Its scalar product with b−u is nonpositive, because y is perpendicular to the face directions and u·(b−u)≥0. Therefore (b−u)·(c−u)<0. On a triangle, y·(b−u)=0 and the positive barycentric representation also gives c·(b−u)<0. These geometric rows can be multiplied by any of the positive volume fractions and barycentric weights.

In the origin-pyramid test the solid is partitioned by coning triangulated physical faces to the volume centroid. The resulting normalized masses and the weighted face-area centroids constrain the opposing polar normals. The four peak-star certificates also integrate the same solid from a physical vertex, equate the corresponding moments, use signed affine volume identities and exploit the common base triangle of opposite cones. The earlier proofs of the radius and weight inequalities are supplied or referenced in the archive. [Polar opposition weights](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/coupled-opposition-weights.md)

The final four cases have the same physical edge mask, 27739, and the same resting pentagon, face 3. Their possible unstable corners are 0, 2, 6 and 7. The assigned nearest-point certificates couple the possible locations of the other face minima to one or two physical tetrahedral fans. A separate checker enumerates all 3⁸ endpoint/interior choices for the eight assigned edges, recomputes the allowed uphill arrows and independently carries out integer elimination in the reverse order.

| Unstable corner | Possible nearest-point patterns | Patterns after testing alternative uphill trees | Positive matrix blocks | Error numerator over 10¹⁰ |
|---:|---:|---:|---:|---:|
| 0 | 3 | 3 | 10 | 108 |
| 2 | 4 | 3 | 18 | 308 |
| 6 | 2 | 2 | 15 | 300 |
| 7 | 3 | 3 | 8 | 114 |

## Reproduction

The archive is 72,099,469 bytes. Its SHA-256 is `380ffce171d8eb332bd291219b6855975a4e683f27579e047583d13494ac0232`. The reused and local geometric sources check 37,567 positive matrix blocks. The preceding fan catalog checks another 31,703.

Extract the archive and run `python -B -S jointcut_519_check.py 2` with Python 3 and assertions enabled. The final number sets the number of parallel verifier processes. No optimization software is needed. The full run checks the upstream numerical prerequisites, enumerates the trees from the stated faces, validates every transfer and every local proof, and runs the separate check on the four last assignments. The criterion for success is coverage of every individual joint case. [Download the complete proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)
