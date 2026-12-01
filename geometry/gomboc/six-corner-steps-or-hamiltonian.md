# Six outward steps or a path through all ten corners

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. Computational preprint awaiting external review.

Suppose a convex polyhedron of uniform volume density has seventeen edges, a single stable face, a single unstable corner and only nondegenerate equilibria. Every admissible pair of complementary corner and face shadow trees satisfies at least one of the following conclusions.

1. A directed path of at least **six true edges** ends at the unstable corner. Seven distinct corners occur on it, with strictly increasing distances from the center of mass.
2. The entire corner tree is a **Hamiltonian path** through all ten corners. The unstable corner is five edges from one end and four from the other. The distances on each arm increase strictly toward it.

Such a polyhedron has ten corners and admits at least one complementary pair. The conclusion applies to every such pair, including weak shadow steps obtained by a limit from generic realizations. All 633 underlying edge graphs contain ordinary Hamiltonian cycles, as a separate graph search in the checker confirms. What is restrictive in the second possibility is the placement of the unstable corner, the outward radial slope along both arms and the complementary face tree. Its geometric realizability remains open. [Five-edge theorem, degeneracies and prerequisites](five-corner-shadow-steps.md)

## The three shapes of height five

Among the 46 rooted corner-tree shapes still permitted by the unrestricted ten-vertex centroid theorem, one has height four, three have height five and all others have larger height. The height-four shape was excluded across the complete atlas of 633 layouts at seventeen edges. Of the three height-five shapes, the first branches into three leaves at its deepest branching point, the second branches into two and the third is the Hamiltonian path above. The designation refers to children of the branching vertex in the indicated rooted tree. [Unrestricted classification](primal-coupled-673.md)

The replay embeds each of the first two shapes into the original edges of all 633 layouts. It requires a complementary face tree of one of the six permitted types, and applies the angular centroid test at the marked corner. When a row survives, each possible root of its face tree is counted as a choice of stable face.

| Height-five rooted shape | Layouts with placements | Rooted placements | Stable-face choices | Placements excluded by one transferable proof |
|---|---:|---:|---:|---:|
| Three children at its branch away from the root | 604 | 3,382 | 7,328 | 3,382 |
| Two children at its branch away from the root | 633 | 31,789 | 83,560 | 31,653 |

Both transferable proofs are previously published centroid inequalities. For each target polygonal face the checker finds a triangulation on which the same proof applies. On the second shape 136 marked placements across 63 layouts remain. Each has a single possible stable face. Symmetries of those layouts reduce them to 118 cases. All 118 collapse under exact integer certificates for the common scalar products of vertices and polar face normals. Fifty-five use the cone-volume weights of a triangulated surface to enforce both the volume centroid and the zero sum of the outward area normals. The other 63 use the vertex-apex tetrahedral moments. Every local certificate uses true incidences and the earlier unrestricted tree restrictions. [Transfer method](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-labeled-fan-transfer.zip) · [Six possible face trees](polar-coupled-280.md)

If the second conclusion holds and a facet opposite the unstable corner contains only corners within four tree steps, its two depth-four corners must be joined by a true edge. That edge and the eight intervening tree edges form a cycle through nine of the ten corners. [Two-branch opposite-contact proof](opposite-contact-branches.md)

Extract the archive and run `python -B -S check_six_or_path.py`. It independently replays the five-edge prerequisite, the two transferable proofs, all embeddings, all symmetry bindings and all 118 new local proofs using standard Python. [Complete proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-six-steps-or-hamiltonian.zip)
