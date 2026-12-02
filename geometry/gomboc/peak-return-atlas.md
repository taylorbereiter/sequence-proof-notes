# Counting the remaining corner and face assignments at seventeen edges

Research directed by Taylor Bereiter, with proof development, enumeration and independent computational checks by OpenAI Codex. December 3, 2026. External mathematical review is pending.

On the 546 seventeen-edge layouts remaining after the proofs for 519, 201 and 546, four geometric tests reduce **790,836 marked assignments to 709,588**. An assignment chooses a physical spanning tree, its unstable corner and the resting face of the complementary face tree. The two tests for a four-valent unstable corner rule out 62,928 assignments on 522 distinct layouts after accounting for overlap with the first two tests. Each of the 546 layouts retains at least one assignment. [Starting census](seventeen-edge-workload.md) · [Four-valent tree theorem](four-valent-peak-trees.md)

| Successive test | Newly excluded across 546 layouts | Layouts touched | Newly excluded on layout 339 |
|---|---:|---:|---:|
| Depth of the physical tree or exceptional Hamiltonian path | 112 | 34 | 0 |
| Farthest pentagon corner forbidden at an endpoint of the returning edge | 18,208 | 475 | 28 |
| Eight tree shapes at a four-valent peak with a single entering tree edge | 53,966 | 522 | 176 |
| Ninth tree shape when the farthest polar corner is an endpoint | 8,962 | 521 | 16 |
| **Total** | **81,248** | | **220** |

The depth test requires a six-edge directed path or a ten-corner path with arms of five and four edges. For a pentagonal resting face with four rim edges in the physical tree, the complementary face tree has just one link into the resting face. Every genuine polar return has the rest as its sole uphill target in the allowed diagrams. It must occur in the chosen face tree. The four physical rim edges therefore point uphill to the farthest pentagon corner. The pentagon theorem excludes an assignment when that corner lies on the fifth rim edge. [Depth theorem](six-corner-steps-or-hamiltonian.md) · [Polar returns](nine-face-quadrilateral-returns.md) · [Pentagon theorem](pentagonal-rest-endpoints.md)

For the last two tests take the quadrilateral face in the polar corresponding to a four-valent physical peak. If just one physical tree edge meets the peak, the other three edges at that peak form a path on this polar face. That path leads to a uniquely determined farthest corner of the quadrilateral. Its position determines whether the stronger ninth tree exclusion applies. For layout 339 this gives 192 additional exclusions after the 28 pentagon exclusions. On this layout 1,190 of the original 1,410 assignments entering the four tests survive. [Underlying distance inequality](four-valent-peak-distance.md) · [Independently checked tree bounds](four-valent-peak-trees.md)

## Reproducing the census

The bundled Python implementation reconstructs graph relabelings and finds the endpoint of each directed rim path. The second implementation propagates the possible images of one oriented face to find the graph relabelings, counts assignments with their orbit weights, and locates the farthest rim corner by distances in a rooted tree. Both start from the same published fan screen and transfer manifests. They check the six per-layout quantities as well as every one of the 220 labeled exclusions on layout 339.

Extract the archive and run `python -B -S replay.py` with Node.js on the path. Use `--only-339` for the selected layout or `--proofs` to reproduce the underlying geometric certificates as well. The archive also contains the starting census and exact tree, depth and pentagon proof packages. It is 32,134,177 bytes and has SHA-256 `23bc35ac112a869cfb8971178fb7f32805cbc0d30c44d3b008354ed8db044ba2`. [Download the replay and all inputs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-return-atlas.zip)
