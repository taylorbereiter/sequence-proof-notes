# Six possible shadow trees for a nine-faced solid with one stable face

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. Computational preprint, pending external review.

If the stable root is unmarked, the six surviving patterns reduce to a path through all nine faces and two three-way forks. The arm lengths at the junction are 1, 1 and 6 in one fork, and 1, 2 and 5 in the other. In all three, at least eight distinct faces lie on a single undirected chain. [Three face trees and their counts on 582 layouts](six-pattern-layout-screen.md)

For a uniform-density convex polyhedron with nine faces and one strictly stable face in the nondegenerate class, **six of the 286 rooted tree shapes remain possible** for its polar. The earlier result excluded 253 shapes. The new proof eliminates 27 more. The six survivors have yet to be realized by a solid. The theorem applies regardless of the original polyhedron’s number of vertices, edges or unstable corners. [Previous 253-shape result](polar-253.md) · [New proof and standalone checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-280-polar-shadow-trees.zip)

Place the origin at the volume centroid. Each face gives one vector pointing outward, with length equal to the reciprocal of the face’s distance from the origin. These nine vectors are the corners of the polar. In a shadow tree, each nonroot vector points to a parent along a direction of nonnegative radial derivative. Distances from the origin strictly increase along the tree until it reaches the root corresponding to the stable face.

**At least seven of the nine faces must lie on one chain ending at the stable face.** The longest root-to-leaf paths in the six surviving shapes have lengths 8, 7, 7, 6, 6 and 6 edges. A shadow tree can be chosen along the polar’s actual edges, so consecutive faces in that chain share an edge on the original polyhedron. Their supporting planes lie progressively closer to the volume centroid along the chain.

The volume centroid gives a balancing equation at **every** face. The negative of that face’s vector is a weighted sum of the other eight vectors. The weights are nonnegative, sum to three, and can each be bounded by $10/9$. All nine vectors stay fixed when the balancing equation is written for a different face. Enforcing several equations on the same table of vector dot products gives the additional exclusions. [Sharp coefficient theorem](sharp-polar-coefficients.pdf)

Extract the archive and run `python -B -S check_polar_coupled_280.py`. With standard Python and integer arithmetic, it rebuilds the earlier 253 exclusions and the 27 new ones, enumerates all 286 tree shapes, and prints the six survivors with their parent lists. [Download the proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-280-polar-shadow-trees.zip)
