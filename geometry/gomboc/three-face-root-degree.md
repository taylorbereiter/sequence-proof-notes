# How many faces can meet at the unstable corner?

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. Computational preprint. External mathematical review is pending.

Consider a convex polyhedron of uniform density with ten corners, seventeen edges, one hexagonal face, two pentagonal faces and six triangular faces. Suppose it has exactly one stable resting face and one unstable balancing corner, and all equilibria are nondegenerate. **At most five faces meet at the unstable corner.** This applies to every choice of lengths and angles realizing any of the fourteen possible layouts.

The corner where a solid can balance unstably need not have the highest number of incident faces. Here thirteen layouts already have at most five faces at every corner. The fourteenth, atlas type 159, has a corner where six faces meet. The geometric part of the proof excludes that corner as the unique unstable equilibrium. Other corners of this layout remain possible under this theorem.

## What the computation checks

The checker selects all fourteen layouts from the 633 ten-corner, seventeen-edge face lattices and counts the faces incident to each corner. For type 159 it enumerates all 4,432 spanning trees. For each choice that could lead to the six-face corner it considers the complementary tree on the faces and the possible stable face. These trees encode necessary inequalities for the positions of the vertices relative to the volume centroid.

After the angular and previously certified tree exclusions, 170 rooted tree assignments remain, admitting 650 choices when the stable face is included. The checker rules out all of them using 149 certificate files. It verifies 6,488 positive-definite matrices by integer arithmetic, together with the shared prerequisite checks. The scope and the number of cases follow from the face cycles in the archive.

Extract the archive and run `python -B -S e17dual_triple_valence_check.py`. The 11,188,155-byte archive has SHA-256 `51f668d5b11902c67bfc614f01ae30e32d3d441b39eddb3849390f16bc5efd66`. [Download the exact proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-three-face-unstable-degree-at-most-5.zip)
