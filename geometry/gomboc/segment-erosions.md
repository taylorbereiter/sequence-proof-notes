# Shrinking a solid along a prescribed direction

Research directed by Taylor Bereiter with OpenAI Codex. December 1, 2026. External mathematical review is pending.

We investigated a way to simplify the certified 278-edge homogeneous solid by intersecting two translated copies of it. For the two directions (1, 2, −3) and (11, −7, 3), **no displacement produces a smaller solid with the required equilibria**. The check includes the exact instants at which edges vanish. As a control, the same algorithm recovered a 278-edge solid with one stable face and one unstable corner from a 384-edge construction, at a displacement where its edge count changes. [Source coordinates, certificates and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-segment-erosions.zip)

## Following every change in shape

For a convex polyhedron P, form K(t) = (P − td) ∩ (P + td), where d is a fixed direction and t ≥ 0. A point belongs to K(t) exactly when the entire segment from x − td to x + td fits in P. An original inequality n·x ≤ h becomes n·x ≤ h − t|n·d|. These offsets let the neighbors of a face change.

Project P along d. Above any point of the projection, the solid spans a line segment. Its upper endpoint moves down by td and its lower endpoint moves up by td. Both endpoints survive while the original segment is at least 2t long in this parameterization. A vertex of a nondegenerate three-dimensional slice comes either from an original upper or lower vertex, or from the meeting of the two sheets. In the latter case at least three independent walls meet. Two come from an original edge on one sheet, or a vertical wall bounds that sheet. If two vertical walls meet, the surviving endpoints lie on the trajectories of the original upper and lower vertices. For an edge with endpoint coordinates a,b, write y(s)=(1−s)a+sb. For every opposite wall, the half-length available at y(s) is an affine function of s. Its value is (h−n·y(s))/(2|n·d|). The minimum of these functions traces the complete contact along this edge. The checker takes this lower envelope using rational arithmetic.

Each resulting vertex travels linearly between two exact time values. Sorting these times splits the path into open intervals of constant face structure. At an event the checker merges identical points, takes the planar hull on each surviving wall and reconstructs the genuine edges. The final lower-dimensional intersection lies outside the prize class.

## Testing balance between events

Within one interval, each edge has a fixed direction and each wall has a fixed normal. Cone a triangulation to a moving vertex of the solid. Six times the volume is cubic or lower in t, and the first moment is quartic or lower. The signs testing a stable face or an unstable corner, after clearing the positive volume factor, therefore come from polynomials of degree at most four. The checker encloses their Bernstein coefficients using integer bounds on all coordinate-rounding errors. When needed on small terminal cells it computes the coefficients as exact rationals. An exclusion requires two strictly stable faces or two strictly unstable corners. We also check every intermediate event of interest on its own geometry. A proposed positive is reconstructed from its rational supporting planes and tested by two independent equilibrium verifiers.

| Direction from the 278-edge solid | Open intervals below 278 edges | Intermediate events below 278 edges | Qualifying smaller solids |
|---|---:|---:|---:|
| (1, 2, −3) | 184 | 184 | 0 |
| (11, −7, 3) | 527 | 527 | 0 |

The 384-edge control was constructed by extruding a scaled copy of the 278-edge solid along (1, 2, −3). For any convex body K and segment S, the erosion of K+S by S equals K, as follows directly by subtracting their support functions in every direction. The checker recovered the scaled input at the exact event t=2⁻²² and verified 128 faces, 278 edges, 152 corners, one stable face, zero saddles and one unstable corner. This control tests detection of a good construction at a change of topology. The lower and upper bounds remain 17 and 278 edges. [Construction of the control](whole-blend-search.md)
