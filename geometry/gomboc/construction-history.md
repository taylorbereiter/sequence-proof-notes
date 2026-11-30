# How the explicit witnesses were found

The proof begins with the frozen array file in this release. The history below records the numerical search that led to it. The random stages used NumPy’s default generator with the stated seeds. Variations in numerical hull proposals can change the search trajectory.

| Stage | Faces | Search operation |
| --- | ---: | --- |
| Original input | 56,946 | Schettini Gherardini’s smaller certified solid |
| Initial removal and repair | 34,103 | Retain a random 18% of planes with seed 9901, repair unwanted equilibria with nearby original planes, and adjust offsets away from sensitive regions |
| Repeated batch removal | 26,067 | Seed 11, proposed deletion fraction 0.19, progressively wider neighborhoods restored as needed |
| Local deletion | 23,615 | Seed 197, geometrically screened, separated local deletions, and offset compensation |
| Offset adjustment and local deletion | 9,598 | Inward offset adjustment of 0.2 with distance-based compensation, followed by local deletion rounds with seed 197 |
| Offset protection and local deletion | 4,474 | Adjusted support heights and froze compensation around sensitive neighborhoods before another series of local deletions |
| Repeated local optimization and contraction | 3,102 | Used a linear program to control the centroid, then replaced nearby pairs of supporting planes with individual planes |
| Offset and margin optimization | 2,559 | Repeated offset optimization, then another series of contractions |
| Further contractions | 1,331 | Increased the margins excluding surplus equilibria using a local linearization, then contracted pairs again |
| Offset and direction changes | 707 | Repeated offset adjustment and contraction from the 1,331-face instance |
| Reconditioned and contracted | 350 | Increased near-zero classification margins and resumed pair contractions |
| Final witness | 318 | Allowed independent perturbations of all three polar coordinates per facet, then sampled directions and curvature for replacement planes |

All constructions use the exact numbers stored after the search. The defined object is independent of the numerical search implementation or random-number generator. Both exact checks recalculate the centroid of this final object, including all offset adjustments. The upstream construction and data are credited in the [reproduction guide](README.md).
