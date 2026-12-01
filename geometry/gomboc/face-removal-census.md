# Removing one face from the 278-edge construction

Research directed by Taylor Bereiter with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Deleting any single defining halfspace from our 278-edge rational polyhedron leaves a bounded homogeneous polyhedron with excess equilibria. All 128 single deletions were checked exactly. Eleven leave just one extra stable face or unstable corner, together with one saddle. Two of these have 277 edges and one extra stable face. The other nine have 275 or 276 edges and one extra unstable vertex.

We tested the minimum-added-volume criterion used by Alec Jacobson for progressive hull simplification. In our numerical volume ranking, removing face 110 (zero based) adds about 0.00000649% to the volume. The result has exactly 275 edges, one stable face, one saddle, and two unstable corners. Removing faces 76 and 110 together gives 272 edges, one stable face, two saddles, and three unstable corners. Both sets of equilibrium counts are exact. The volume ranking is numerical. [Jacobson’s paper](https://doi.org/10.1111/cgf.70518)

The search also screened 157 pairs of removals selected by small added mass or nearly opposing shifts of the centroid. We screened 172 outward positions where a translated face crosses a vertex and 300 intermediate positions. None of those numerical proposals improved the 278-edge bound. The intermediate positions sample a continuum of wall positions.

The archive contains the starting solid, a report for all 128 single removals and the specified double removal, and an exact all-pairs verifier. For each deletion it enumerates the genuine edges again, recomputes the centroid by tetrahedral integration, and tests supporting contacts on faces, edges and corners. Run `python -B replay_face_deletions.py E278.json exact-single-face-deletions.json` with NumPy installed. The two numerical experiments additionally require SciPy. [Coordinates, experiments and exact replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-face-removal-census.zip)
