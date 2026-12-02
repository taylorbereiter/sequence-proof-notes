# Weakening the exterior of a four-corner balance group

Research directed by Taylor Bereiter. Construction and exact computational checks by OpenAI Codex. The half-space data descend from Tancredi Schettini Gherardini’s MIT-licensed construction. This computational preprint awaits external review. [Upstream source](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)

We give a rational deformation of the previously studied 277-edge near miss that reduces the obstruction from its four-corner group. Both endpoints have the same labeled face lattice. Each has 129 faces, 150 vertices, one stable face, one saddle and two unstable corners at its uniform volume centroid. The qualifying upper bound remains 278 edges. [Four-corner obstruction](277-edge-four-corner-basin.md) · [Both solids and runnable verification](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-277-basin-exit-refit.zip)

For each body let $g$ be its volume centroid and $R$ its farthest vertex radius. For an edge leaving either of the two previously certified groups, set $x=v-g$, $d=w-v$. The positive number $-x\cdot d/\|d\|$ is the distance from $g$ to the plane of reference points at which that edge is neutral. Take the smallest such distance over the eleven outgoing edges of the two groups and divide by $R$. This gives the threshold for the test requiring all eleven edges to remain downhill. A different group can continue to contain an unstable corner after this threshold.

| Exact comparison | Before | After |
|---|---|---|
| Smallest neutral-plane distance, as a percentage of $R$ | [5.45670099%, 5.45670100%] | [4.70963017%, 4.70963018%] |
| Smallest magnitude of an outgoing radial cosine | [0.0855797089, 0.0855797090] | [0.0739632365, 0.0739632366] |

The normalized distance decreased by **13.69%**. Before and after the deformation, the limiting edge runs from the corner on walls 76, 123, 127 and 128 to the corner on walls 53, 66, 123, 124 and 127. The construction adjusted the face and vertex coordinates together, preserving their incidences and recomputing the centroid at each accepted step.

For the final solid, a separate exact test still forces two unstable corners throughout a centered filled-body Hausdorff ball of radius $0.001263420146R$, or $0.00012341095R$ with unaligned centroids. This permits neighboring convex polyhedra with arbitrary face lattices. Extract the archive and run `python -B replay.py` with Python, NumPy and SciPy. It checks both equilibrium classifications independently, compares the labeled incidences, encloses the distances and cosines using rational arithmetic and replays the separating-slab certificate.
