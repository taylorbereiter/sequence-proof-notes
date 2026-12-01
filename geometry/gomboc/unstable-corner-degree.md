# At most five edges meet at the unstable corner of a ten-corner seventeen-edge candidate

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. Computational preprint. External mathematical review is pending.

Consider a solid convex polyhedron of uniform density with ten vertices and seventeen edges. Suppose it has exactly one stable resting face and one unstable balancing corner about its volume centroid, with all equilibria nondegenerate. **At most five edges meet at its unstable corner.** Other corners of the same solid may have more edges. The existence of a seventeen-edge example remains open.

Among the 633 possible layouts, 590 already have at most five edges at every corner. Forty have a corner of degree six and three have a corner of degree seven. Each of those 43 layouts has exactly one corner with degree above five. The proof excludes that corner from being the unique unstable equilibrium, for all lengths and angles realizing the layout.

In each layout the checker places the unstable equilibrium at its high-degree corner. It enumerates the spanning trees on the vertices and the complementary trees on the faces. These encode necessary inequalities for a solid to balance as required. Two previously verified classifications of trees, together with geometric screening, leave 2,682 rooted vertex placements and 7,844 choices when the stable face is also specified. The checker rules out all of them with 1,474 distinct local certificate files and 105,980 positive-definiteness checks using integer arithmetic. It also reconstructs the atlas and runs the shared prerequisite checkers.

Extract the archive and run `python -B -S e17dual_bound_shape_check.py` with assertions enabled. The 51,984,493-byte file has SHA-256 `89139121613e9b31085f9b937bbffc3c3d35958a888d9cb0faed27d650e08f72`. [Proof archive and standalone checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-unstable-vertex-degree-five.zip)
