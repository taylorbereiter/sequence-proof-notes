# Four complete layouts excluded at seventeen edges

Research directed by Taylor Bereiter with proof development, exact computation and replay by OpenAI Codex. December 3, 2026. External mathematical review is pending.

**522 of the original 633 face layouts still have a candidate.** We excluded the remaining cases on layouts 131, 316, 495 and 505. This settles a recognizable family: a seventeen-edge prize solid cannot have a face graph admitting an order-two relabeling that fixes at least five faces. Twelve of the original layouts had this property, and all twelve have now been eliminated. Unequal edge lengths or angles cannot rescue any of them. [The four diagrams and proof](five-fixed-faces.md)

Across the atlas, **81,508** of the previous 84,938 marked assignments remain. These use 34 physical tree shapes and five polar tree shapes in **113** different pairs. The project bounds on the minimum remain **17 through 278 edges**. [Starting census](polygon-path-census.md)

| Proof group | Assignments excluded on the starting census | Additional after the preceding rows |
|---|---:|---:|
| Four layouts with a face-fixing involution | 105 | 105 |
| Resting-face and unstable-corner contacts on Hamiltonian paths | 556 | 555 |
| Diagonal locations and the two normal-cone contact trees | 2,360 | 2,358 |
| Tetrahedron volume constraints in the targeted test | 200 | 200 |
| Reusing its 18 proofs on all layouts with compatible face triangulations | 412 | 212 |
| **Combined** | | **3,430** |

If a single route from the resting face passes through all nine faces, the unstable corner must lie on the resting face. It has three or four incident edges. On the accompanying path through all ten corners it lies at least three steps from both ends. Earlier tests still allowed the unstable corner to lie outside the resting face in this family. The combined census retains 459 marks with this kind of face route. [Resting-face and corner theorem](paired-rim-feet.md)

Another family has a route extending six steps on one side of the resting face and two on the other. The first five faces along its long arm must each be closest to the center of mass at the perpendicular foot of the edge they share with the preceding face. This constraint on actual geometry applies to every layout in the family. Google Antigravity supplied a separate check of the planar nearest-side lemma used in the proof. [Forced perpendicular contacts](normal-cone-contact-trees.md)

The five edge contacts suggested a follow-up trial on the physical corners. The volume constraints from dividing a solid into tetrahedra excluded the same 200 marks even when all five new edge inequalities were removed. That control let us reuse those 18 proofs on other face-tree shapes. We exhaust the relabelings of each rooted corner tree and test each face by two independent triangulation algorithms. In total these proofs cover 412 assignments on 250 layouts, including 212 beyond the original trial. [Matched proofs and controls](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-feet-fan-controls.zip)

On a single 277-edge face graph the surplus stable or unstable balance can occur at any of **144** prescribed locations in 144 different verified solids. The graph has no relabeling symmetry. These positions are distinct even after erasing the labels. A 268-edge example still balances unstably at two corners. The smallest qualifying solid in our checked constructions has 278 edges. [Coordinates and both independent checks](277-edge-prescribed-surplus.md)

The joint checker verifies each source digest, rebuilds the distinct assignments and their tree-shape pairs, and checks the remaining masks for every layout. [Combined census archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-522-contact-census.zip)

Archive SHA-256 `5c53218ffab5c9b8940e0c069b787cbb6651e27345a802c4cb66d796d0c30b31`.
