# A six-edge climb in a seventeen-edge candidate

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. Computational preprint awaiting external review.

For a homogeneous convex polyhedron with seventeen edges, one stable face, one unstable corner and only nondegenerate equilibria, there is a path of **six true edges ending at the unstable corner**, with the following guarantees.

- If every pair of adjacent corners has different distances from the volume centroid, the distances of its seven successive corners increase strictly.
- In every realization the seven distances can be taken nondecreasing, with **at least five of the six increases strict**. If there is no strictly increasing six-edge path, the exceptional step joins adjacent corners at exactly equal distances. The five other edges can be chosen from a corner shadow tree.

These statements compare the distances of corners. A step between corners of different radii can first pass closer to the centroid along the interior of the edge.

## Why only five assignments matter

Every complementary pair of corner and face shadow trees already supplies a six-edge path of strictly increasing radii except possibly when the entire corner tree is a single path through all ten corners. Its two arms toward the unstable root consist of $L_0,L_1,L_2,L_3,L_4,L_5$ and $S_0,S_1,S_2,S_3,L_5$ in increasing order of radius. Here $L_5$ is the common root. [Six steps or a Hamiltonian path](six-corner-steps-or-hamiltonian.md)

Suppose the solid has no strictly increasing six-edge path ending at the root. Orient each physical edge of unequal endpoint radii toward its larger endpoint. Define the rank of a corner as the maximum number of edges in any oriented path ending there. Every path can be extended to the root along the remaining tree edges, so all ranks are at most five. The six long-arm vertices have ranks $0,1,2,3,4,5$. The four short-arm ranks are strictly increasing integers in $\{0,1,2,3,4\}$. They omit exactly one level. This gives five possibilities.

When adjacent radii differ, the rank is a proper vertex coloring: the higher end of an edge has rank at least one greater. Thus in the pattern omitting $k\in\{0,1,2,3,4\}$, none of the four pairs $S_i,L_{i+\mathbf1_{i\ge k}}$ may be a physical edge. The complete calculation rules out that possibility in a qualifying seventeen-edge realization.

| Test on the Hamiltonian path with its root fixed four and five steps from its ends | Marked embeddings remaining |
|---|---:|
| All embeddings into the edges of the 633 layouts | 280,620 |
| At least one of the five level assignments is a proper coloring | 199,513 |
| Complementary face tree permits a surviving root | 81,127 |
| Root angular centroid test permits the placement | 42,046 |
| One transferable centroid certificate applied to the rest | 0 |

The final step uses one certificate from the earlier labeled-fan archive. A cone decomposition of the volume about the marked root uses triangles from the actual boundary facets. The checker verifies that every target facet admits a compatible triangulation and checks the separating inequalities for their volumes. It replays the previous full shape exclusion before the new calculation. [Labeled-fan method](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-labeled-fan-transfer.zip) · [Six possible face trees](polar-coupled-280.md)

Now allow ties. A rank assignment coming from an actual realization still has one of the five patterns, and the calculation shows that at least one equal-rank cross pair $S_i,L_j$ shares a true edge. Its radii must be equal, since unequal radii would force different ranks. If $j=i$, start at $S_0$, follow the short arm through $S_i$, cross to $L_j$ and follow the long arm to the root. If $j=i+1$, start at $L_0$, follow the long arm through $L_j$, cross to $S_i$ and follow the short arm to the root. Either walk has six edges and only the crossing can have equal endpoint radii.

Every realizable marked layout in this equilibrium class also has arbitrarily close realizations with a strictly increasing six-edge path. A small invertible linear transformation about the centroid preserves the layout and its two strict equilibria. For an edge with endpoint vectors $x,y$, equality of transformed squared radii is $x^{\mathsf T}Mx=y^{\mathsf T}My$ with $M$ positive definite. Its linear equation in $M$ is nonzero because $x\ne\pm y$: an edge cannot contain the interior centroid. The finitely many equality hyperplanes can all be avoided arbitrarily near the identity. [Perturbation and equilibrium argument](shadow-pair.pdf)

Extract the packet and run `python -B -S check_six_rising_edges.py`. It includes the complete earlier theorem and recomputes the new path enumeration using standard Python. [Proof, exact checker and prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-six-rising-edges.zip)
