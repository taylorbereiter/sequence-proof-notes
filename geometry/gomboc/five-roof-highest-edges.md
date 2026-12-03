# When the highest point must be a single corner

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. External mathematical review is pending.

Stand a hypothetical uniform 17-edge Gömböcedron on its stable face. In one family, **4,154 of 8,953 marked configurations force a single highest corner**. For the other 4,799 configurations this test leaves at least one possible top edge. If the center of mass sits at or above 20/77 of the total height, the number forcing a single highest corner increases to **6,213**. A marked configuration specifies the face layout, the corner tree and its unstable root, and the stable face. These counts concern the height of the upright solid. They give no new exclusion of an entire marked configuration.

The family has nine walls with rooted-tree parents \((0,1,2,3,4,5,4,0)\) for labels 1 through 8. The stable base is wall 0. Earlier results show that no wall is parallel to the base, so the highest set is either a vertex or an edge. Every highest point belongs to the unique depth-six wall, labeled 6. At a highest vertex, the polar triangle containing the direction opposite the resting wall must be one of 256, 267, 356, 367, 456, 467 and 567. Each string represents three distinct wall labels. [No-parallel-wall theorem](no-parallel-resting-face.md) · [Deepest-wall theorem](five-roof-highest-wall.md) · [Seven possible triangles and height intervals](five-roof-height-interval.md)

## Testing both ends of an edge

Write the solid about its volume centroid as \(q_i\cdot x\le1\), and set \(A=\max_{x}(-q_0\cdot x)\). Suppose the highest set is an edge \(uv\) between wall 6 and wall \(j\). In the polar polyhedron, \(-q_0/A\) lies in the relative interior of the dual segment \([q_6,q_j]\). Indeed both wall values are one on the edge, and the outward top direction belongs to the relative interior of the two-dimensional normal cone exposing that edge. The segment is a boundary edge of the polar polygon at each of \(u\) and \(v\).

Take any other wall \(k\) at either endpoint. In that endpoint's convex polar polygon, fan-triangulation from \(q_k\) includes the closed triangle \(q_k q_6 q_j\). It contains the entire dual segment, so its three labels must be among the seven permitted triples. This argument works separately for **every** third wall at **both** endpoints.

For \(j=2,3,4\), the only possible third-wall labels are 5 and 7. Each endpoint has at least one third wall. No third wall can occur at both endpoints, since by convexity it would then contain the whole edge, which already has its two incident facets. Thus both endpoints have valence three, one on wall 5 and the other on wall 7. For \(j=5,7\) there are at most four other labels across both endpoints. In all cases, the sum of the endpoint valences is at most eight.

## Exact count

The census had 22,657 choices of a boundary edge of wall 6 with both ends off the stable base, summed over the 8,953 markings. The endpoint test leaves 6,994. A given edge of a layout counts separately in each qualifying marking of that layout. If a marking has no surviving edge, compactness gives a highest point and the no-parallel-wall theorem forces it to be a single vertex.

| Other wall of the possible highest edge | 2 | 3 | 4 | 5 | 7 | Total edge choices | Markings with no edge choice |
|---|---:|---:|---:|---:|---:|---:|---:|
| All centroid heights in this family | 139 | 88 | 696 | 2,545 | 3,526 | 6,994 | 4,154 |
| Centroid at least 20/77 of standing height | 0 | 88 | 696 | 998 | 1,643 | 3,425 | 6,213 |

For the second row the relative centroid height is \(1/(1+A)\), so \(A\le57/20\). Two further contact triples, 256 and 267, have exact exclusions through that closed endpoint. Repeating the same incidence test with the other five gives the second row. In particular, an additional 2,059 markings force either a single highest corner or a centroid strictly below 20/77 of total height.

The standalone checker rebuilds the 70,543-mark ledger by applying the deepest-wall exclusion to the 74,178-mark predecessor. It authenticates the four archives by SHA-256, recovers the face labels from each true dual tree, and walks the actual boundary cycle of wall 6. Two independent implementations reproduced both rows. Download the four archives to one directory and run `python -B -S check_five_roof_highest_edges.py DIRECTORY`. [Portable checker](check_five_roof_highest_edges.py) · [74,178-mark ledger](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-upright-joint-census.zip) · [Deepest-wall exclusions](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-roof-highest-wall.zip) · [Seven-triangle certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-roof-height-interval.zip) · [No-parallel-wall certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-no-parallel-rest.zip)
