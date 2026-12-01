# Six face-tree patterns survive on every one of 582 layouts

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. Computational preprint, pending external review.

A hypothetical 17-edge homogeneous polyhedron with exactly one stable face and one unstable corner must have ten corners and nine faces. At this checkpoint, complete geometric exclusions had left **582 of the 633 possible layouts**. We tested how much the new tree classifications could accomplish across those same 582 layouts. The stronger test cut the number of surviving assignments by **83.12%**, from 13,829,241 to 2,334,012. It ruled out **zero of the 582 layouts** on its own. [Layout census](small-face-seventeen.md)

Each assignment chooses a tree of physical edges, an unstable corner as its root and a stable face as the root of the complementary tree on the faces. In both counts we used the same layouts, angular test and 525 transferable conditions. The earlier test excluded 244 rooted face-tree shapes. The stronger test excluded 280 and restricted the corner tree to the 46 surviving shapes out of 719. It also checked the degree and leaf restrictions. The number of surviving assignments per layout ranged from 3,011 to 6,267, with a median of 3,841.5. A survivor here is a graph assignment that passes these specified tests. Physical existence requires the same coordinates to satisfy every geometric condition. [Nine-face theorem](polar-coupled-280.md) · [Ten-corner theorem](primal-coupled-673.md)

The six surviving ways to root the face tree reduce to three ordinary tree shapes when we forget the root. A fork has one junction and three arms. An arm length counts its edges from the junction to its endpoint.

| Face tree | Allowed positions of the stable root on one tree | Assignments including the stable face | Distinct choices of corner tree and unstable corner |
|---|---:|---:|---:|
| Nine faces in one path | 6 | 1,518,780 | 253,130 |
| Fork with arms of lengths 1, 1 and 6 | 2 | 415,166 | 207,583 |
| Fork with arms of lengths 1, 2 and 5 | 1 | 400,066 | 400,066 |
| **Total** | | **2,334,012** | **860,779** |

The path may be rooted at either end or one or two steps inward from either end. It accounts for 65.07% of the assignments when each possible stable face is counted. The fork with arms of lengths 1, 2 and 5 is the most common shape when each choice of corner tree and unstable corner counts once. All three shapes contain a chain of at least eight distinct faces. That chain follows shared edges in a physical face tree and can pass through the stable face.

For **each of the six rooted patterns on every layout**, the archive gives a particular assignment that passes the stronger test. This gives 3,492 independently checked witnesses. Eliminating any five rooted patterns would still leave a witness on every layout under this test. A proof concerning one pattern can remove many assignments, while a proof relating the corner and face trees can remove an entire layout. Separate geometric proofs have already excluded layouts that passed the shared test at earlier checkpoints.

Two complete enumerations use different spanning-tree algorithms and agree on every layout. The archive includes both implementations, the inputs, the per-layout counts and a Python checker for the 3,492 witnesses. After extraction, run `python -B -S check_six_screen.py`. Add `--rust --node` to regenerate both complete enumerations from the included sources. [Full census, witnesses and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-six-pattern-screen.zip)
