# A 17-edge polyhedron with the face incidences of layout 201 cannot balance in just two ways

Research directed by Taylor Bereiter, with proof development, computation and independent certificate replay by OpenAI Codex. December 3, 2026. Computational preprint. External mathematical review is pending.

**Theorem.** Every uniform-density convex realization of seventeen-edge atlas layout 201 fails at least one condition for a nondegenerate Gömböcedron. Such a body requires exactly one stable face, exactly one unstable vertex and no other equilibrium. Layout 201 has ten vertices, five triangles, a quadrilateral and three pentagons. The exclusion covers all vertex coordinates realizing its labeled face incidences.

Imagine bending and stretching a wireframe, keeping each face flat and the entire object convex, and filling it with a uniform material. The theorem says this particular wireframe can never give the desired balance behavior, however its corners are moved. This removes one candidate layout at the current lower bound of 17 edges. The smallest possible edge count remains open. [Project and problem statement](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/README.md)

## The finite case count

For a qualifying solid, nine of its physical edges can be oriented toward the unique unstable vertex. They form a spanning tree. The other eight edges give a tree of faces leading to the unique resting face. Both trees encode inequalities about the same physical center of mass. The proof enumerates the possibilities and gives an exact geometric contradiction for each remaining case. [Complementary-tree proof](https://github.com/taylorbereiter/sequence-proof-notes/blob/72c893a9619db581bc353c75d9c604b3acf1b107/geometry/gomboc/shadow-pair.tex)

| Step | Possible assignments |
|---|---:|
| Spanning trees before choosing an unstable vertex or stable face | 4,960 trees |
| After the earlier tree-shape and angular tests | 3,558 rooted corner trees, 10,322 choices including the stable face |
| After the earlier fan and projection certificates | 1,694 rooted corner trees, 4,644 choices including the stable face |
| After identifying assignments that differ only by a relabeling | 2,322 |
| After the triangular resting-face rule | 1,818 |
| After the dual rule at a three-edge unstable corner | 1,011 |
| After 323 transferred geometric certificates | 205 |
| After checking the local certificates | 0 |

The nine cyclic face lists are (0,7,9), (0,9,8), (1,9,7), (0,8,2,7), (3,8,9), (1,5,4,3,9), (1,7,2,6,5), (2,8,3,4,6) and (4,5,6). The nonidentity relabeling swaps vertices 1 and 3, 4 and 5, and 7 and 8. It only relabels the proof cases. Physical realizations can have arbitrary angles and edge lengths.

A triangular stable face must receive at least two tree edges from adjacent faces. Its interior resting point and the fact that a triangle has at most one obtuse angle prevent two boundary edges from supporting physical uphill corner steps. On the polar polyhedron the same argument applies to the triangular face corresponding to a degree-three unstable vertex. Those two tests remove 504 and 807 cases respectively. [Triangle argument](https://github.com/taylorbereiter/sequence-proof-notes/blob/72c893a9619db581bc353c75d9c604b3acf1b107/geometry/gomboc/triangular-rest-two-return-walls.md)

Each transferred certificate includes a vertex bijection. The checker tests the marked edges and the tetrahedral subdivision in the new layout, along with any required coplanarity, sign or sector condition. It then replays the integer certificate. Of the 323 transferred certificate files, 166 already occur in the pinned layout-519 archive. The other 157 are included with this result.

## Testing both contacts at the same center of mass

The local certificates cut the actual solid into tetrahedra. Its bulk centroid is the sum of their centroids weighted by volume. Each tetrahedron's centroid is the average of its four vertices. These facts constrain the scalar products of all the vertex vectors. Other certificates also use the resting foot, the nearest points on the other faces or the polar normals. These quantities must agree with the same tetrahedra and the same center of mass. A contradiction for a tree alone excludes all its possible resting faces. Certificates that use a chosen resting face are counted only for that face. [Geometric equations and exact proof format](https://github.com/taylorbereiter/sequence-proof-notes/blob/72c893a9619db581bc353c75d9c604b3acf1b107/geometry/gomboc/layout-519-complete.md)

The verifier uses 179 local records. Fifty use the corner tree alone. Five add the barycentric coordinates of the resting foot, twelve use a decomposition based at the volume centroid, and six add a tetrahedral fan from the unstable corner to that decomposition. The remaining 106 use the assigned nearest points on the faces. In the final four cases the two decompositions together give 33 positive integer matrix blocks per case.

The earlier four-assignment result was a first test of this method on layout 201. Its three origin-pyramid certificates and one resting-foot certificate can also be replayed separately. [First four cases](https://github.com/taylorbereiter/sequence-proof-notes/blob/b8f6ece/geometry/gomboc/layout-201-first-four.md)

## Reproduction

Extract the layout-201 archive and run `python -B -S replay.py PATH_TO_519_ZIP --workers 2`. The second archive stays compressed. The checker authenticates the dependency by SHA-256, regenerates the prerequisite certificates and tree enumeration, checks each relabeling and each integral matrix proof, and requires zero uncovered cases. Python 3 with its standard library and assertions enabled is sufficient. [Layout-201 proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-201.zip) · [Required layout-519 archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)
