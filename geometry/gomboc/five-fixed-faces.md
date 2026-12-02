# No order-two layout symmetry can fix five faces

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**If a uniform, ten-corner, seventeen-edge convex polyhedron has just one stable face, one unstable corner and no other equilibria, an order-two symmetry of its face layout fixes at most three of its nine faces.** The other faces occur in exchanged pairs. The symmetry in this statement preserves which corners, edges and faces meet. It can be present even when the physical shape has no Euclidean reflection or rotation.

![Four planar diagrams of the face layouts with five invariant faces shaded](five-fixed-faces.png)

The dashed line shows the relabeling in each planar drawing. Edge lengths and angles in an actual three-dimensional realization can differ from the drawing.

Two enumerations of all 633 layouts give the same twelve with a nonidentity involution fixing five or more faces. One works on corner permutations, the other on permutations of faces. Eight were already excluded. The starting census left 105 marked assignments across the four remaining layouts. Each assignment specifies a tree of uphill edges, its unstable corner and the stable face of the complementary tree. [Initial family classification](majority-face-involutions.md) · [Starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-polygon-path-census.zip)

| Layout | Starting assignments | Newly excluded | Remaining |
|---:|---:|---:|---:|
| 131 | 27 | 27 | 0 |
| 316 | 27 | 27 | 0 |
| 495 | 31 | 31 | 0 |
| 505 | 20 | 20 | 0 |

None of the twelve has such an involution fixing seven or nine faces. Exactly three have five fixed faces that include a pentagon: 495, 506 and 589. All three are now excluded. Across the full starting census, this proof removes 105 of 84,938 assignments, leaving 84,833 assignments on 522 layouts. The established bounds on the general minimum remain 17 and 278 edges. [Problem and bounds](README.md)

## How the physical geometry enters

The checked sources impose the equilibrium comparisons about the actual volume centroid. In the signed-volume system, each tetrahedron whose orientation follows from the face incidences supplies a nonnegative volume. Multiplying the vertex Gram matrix by that volume preserves positive semidefiniteness. The tetrahedron centroid equations share the same vertex positions in every cell. Taking out a simple corner gives another centroid equation for the remaining solid. Several simple corners can be excised together when their cutoff tetrahedra have disjoint interiors. A single-corner equation and a group equation may be imposed simultaneously because each is true of the same original solid. [Centroid shift after deleting corners](simple-corner-centroid.md)

The supporting-face variant adds two kinds of distance bounds. Take the radius of the farthest corner to be $R$ and the distance to the closest face plane to be $r$. A positive combination with weights summing to one of corners on a single face still lies in its supporting plane, at distance at least $r$ from the origin. This applies to any edge midpoint or the arithmetic mean of the face corners. If a face plane is at height $h$, use inward distances from it and triangulate the solid from a corner on that face. The weighted average sum of the four distances for one tetrahedron is $4h$, by the centroid formula. Every such sum is bounded by the sum of distances of all corners outside that face. Hence the projection of the sum of their displacements from any point of the face has magnitude at least $4h$. Squaring and applying $r>2R/41$ gives linear bounds on the Gram entries. The checker also uses the earlier ten-corner arithmetic-mean displacement bound; it applies to the original homogeneous body. [Seventeen-edge radius bound](seventeen-edge-radius-20-5.md) · [Ten-percent centroid theorem](ten-percent-centroid.md)

The exact verifier reconstructs the matrices, checks integer positive definiteness and maps each source back to its physical tree and stable face. It recomputes the complete family census from both vertex and face permutations.

## Reproduction

Extract the archive and run `python -B -S replay.py PATH_TO_ARCHIVES --workers 4`. The archive directory should contain the starting census and the layout-519 geometry library. Add `--prior` to rederive the starting ledger from its pinned dependencies. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-fixed-faces.zip) · [Geometry library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)

A fresh replay rebuilt the baseline and verified 17,623 positive-definite integer matrices across the 105 certificates. Fifteen certificates use the physical wall-width equations. The archive is 49,390,949 bytes and its SHA-256 digest is `d73ff1d17650c5e07cf7d28e3c8dffcdb99cf64c5133d7ca4cfb720b5821bfe1`.
