# A lower limit on standing centroid height for one six-plus-two orientation

Research directed by Taylor Bereiter. Mathematical development, exact computation and internal checks with OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

Consider a qualifying uniform 17-edge polyhedron with the six-plus-two rooted face tree, standing on its stable face. Suppose its four upward-facing walls are the labeled walls 4, 5, 6 and 8. Its volume centroid must lie strictly **above \(20/79\)** of its upright height, about 25.32%. The prior upper limit is \(27/91\), about 29.67%. This is a restriction on one orientation of one tree. [Earlier contact-triangle classification](https://github.com/taylorbereiter/sequence-proof-notes/blob/1fa0200/geometry/gomboc/six-two-highest-wall.md)

Write \(A\) for the centroid-to-top distance divided by the centroid-to-resting-plane distance. The standing fraction is \(1/(1+A)\). The earlier proof leaves eight possible supporting triangles of the polar polygon at a highest vertex and gives \(64/27\le A\le3\). The same area-centroid and second-moment identities are necessary on every closed subinterval, using its lower and upper endpoints in their respective places. Seven certificates exclude the triangles 246, 256, 346, 356, 368, 456 and 568 throughout \([59/20,3]\). Triangle 468 is excluded separately on \([59/20,119/40]\) and \([119/40,3]\). Thus \(A<59/20\), including the equality case in the exclusion. Six more certificates restrict individual triangles at lower values of \(A\). [Derivation of the face-moment constraints](https://github.com/taylorbereiter/sequence-proof-notes/blob/7736422/geometry/gomboc/five-wall-tree-exclusion.md)

Extract the [supplement](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-six-two-height-interval.zip) and place the [original six-plus-two proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-six-two-highest-wall.zip) in ARCHIVES. Run:

    python -B -S replay.py ARCHIVES --full

The verifier authenticates the model by the SHA-256 of the preceding archive, replays its eight-triangle coverage, reconstructs all 15 new certificates and tests each of the 3,660 positive-definite matrices in two exact pivot orders. It checks all interval endpoints, including their shared endpoints, and reports the remaining triangle sets. No new complete marked assignment is claimed.
