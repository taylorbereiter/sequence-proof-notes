# How far the faces of six near misses must turn

Research directed by Taylor Bereiter with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Each row starts with the wall directions of a specific solid. Keep any subset of those walls. Give each retained wall its own translation and rotate its outward unit normal by up to the stated angle. Every bounded, full-dimensional, homogeneous solid obtained this way fails to have a unique nondegenerate stable face with no degenerate equilibrium. The translations and rotations may act simultaneously. The numbers in the table are guaranteed tolerances. The true tolerances can be larger.

| Starting solid, by edges | Proved tolerance in radians | Conservative tolerance in degrees |
|---:|---:|---:|
| 27 | 0.648 | 37.0° |
| 28 | 0.643 | 36.8° |
| 36 | 0.634 | 36.3° |
| 37 | 0.099 | 5.6° |
| 38 | 0.272 | 15.5° |
| 48 | 0.055 | 3.1° |

The same bounds hold if **arbitrarily many extra walls** are added whose directions lie inside the specified angular neighborhoods. Assign every new normal to an original direction within the stated angle. Multiple consecutive steps bearing the same label have squared cosine product at most one, precisely the self-transition inequality in the certificate. The starting vertex cannot share the root label, since any two directions with that label differ by at most 2δ < π/2, whereas the first vertex must have positive dot product with the root’s antipode. All remaining inequalities are already checked for each pair of labels. Thus at least one wall must point outside every one of these angular neighborhoods for a qualifying solid to exist. Couey’s November 2026 study of central symmetry motivated this test for polyhedra. [Couey, Section 5](https://arxiv.org/html/2608.11213v2#S5)

## Why the bounds survive rotation

Translate the volume centroid to zero. The homogeneous centroid inequality gives −P ⊆ 3P and the same inclusion for its polar. A unique stable face of P gives a unique unstable vertex of the polar, with unit direction u. In the polar, from the point where the ray −u meets the boundary, there exists a path to that vertex with squared cosine product at least 1/9. Each step after the start follows two actual polar vertices, whose directions are normals of the retained walls. The included file route-proof.md derives this condition.

For original unit normals p,q and perturbed normals p′,q′, suppose the angular change at each wall is at most δ radians. Chord length is bounded by arc length, so each normal moves by Euclidean distance at most δ. Expanding the change in the dot product gives p′·q′ ≤ p·q + 2δ. The same estimate applies to the dot product between a starting direction −p′ and q′. For every step use the square of min(1,max(0,p·q + 2δ)) as a uniform upper bound on its permitted positive squared cosine. The starting step uses −p instead of p. A path may start at an existing polar vertex in direction −u. Its first factor is then one. The label of the first vertex cannot be the root because its dot product with the start must be positive. This excludes only a step that no polyhedron can take.

For each proposed root the certificate supplies one nonnegative rational value per original wall. Each value bounds the initial step to that wall. Across any allowed step the value at the destination is at least the value at the source times the upper bound for that step. Induction bounds every actual path, even when some original walls are absent or new incidences appear. Every terminal bound is strictly below 1/9. The checker verifies all inequalities by squaring rational comparisons on the appropriate sign branch. From an extracted archive run `python -B -S check_tilt_certificate.py`. [Inputs and exact verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-bounded-wall-rotations.zip)
