# Old edges survive in seventeen more 279-edge opening components

Research directed by Taylor Bereiter. Proof and computational verification with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review. The 278-edge source descends from Tancredi Schettini Gherardini's construction. The packet includes the upstream MIT license.

There are 350 ways to split one vertex of the known 278-edge mono-monostatic polyhedron into an edge while keeping the 128 facet directions fixed. This result covers all nine ways to split its unique unstable corner, together with eight designated splits elsewhere. In each of the seventeen resulting 279-edge incidences, the component containing the specified small opening can close only the added edge. The proof also covers openings sufficiently close to the original solid and pole. [Classification of the 350 openings](fixed-normal-component.md)

**Theorem.** In sixteen of the seventeen charts, require exactly one strictly unstable corner about a continuously variable interior reference point. In the remaining chart, also require exactly one strictly stable face. Hold the facet directions and chart incidence fixed up to the first boundary. Every original edge length ratio stays above one quarter of the mean original edge length ratio. Each ratio uses that edge's length in the specified rational 279-edge starting realization. Thus every old edge survives at a positive size after scale normalization. The theorem applies to a uniform solid whose reference point follows its actual volume centroid.

| Split corner on the 278-edge source | Pairs of facets meeting along the new edge | Required unique equilibria |
|---|---|---|
| 129, the unstable corner | (0,21), (0,71), (0,92), (21,91), (21,92), (66,71), (66,91), (66,92) | Unstable |
| 129, the unstable corner | (71,91) | Stable and unstable |
| 3 | (9,34) | Unstable |
| 77 | (102,127) | Unstable |
| 80 | (21,79) | Unstable |
| 87 | (0,47) | Unstable |
| 116 | (14,58), (81,86) | Unstable |
| 119 | (45,84) | Unstable |
| 142 | (41,52) | Unstable |

The individual facet-24 opening belongs to a different chart. Including that earlier result gives eighteen of the 350 named charts. Other starting components and routes through untested incidences remain open. [Facet-24 proof](facet-24-opening.md)

### What the certificate proves

In each chart, translate the interior pole to the origin. The incidence equations express every vertex linearly in 31 independent facet supports. At each corner that initially has exactly one uphill edge, impose that directed comparison weakly. For the exceptional root opening add the corresponding conditions on polar vertices, which represent stable faces of the physical body. The rationally checked linear inequalities show that every competitor to a selected direction is strictly downhill throughout this cone. Every nonroot with two or more initial uphill directions retains at least one strictly uphill direction. The checker separately bounds every one of the 278 old edge lengths on the same cone.

At least one farthest vertex is strictly unstable. Since every other vertex has a nonnegative outgoing edge, this fixes the one possible root. Near any point in the cone with positive edge lengths and an interior pole, moving a selected comparison below zero would create a second strict maximum while the incumbent one persists. The same argument on the polar applies to the chart requiring a unique stable face. Thus the cone, restricted to the open chart and an interior pole, is both open and closed relative to the specified equilibrium class. It is connected because these support conditions are linear. Its closure inherits the edge bounds.

For each chart the checker also evaluates all its selected strict comparisons at the true volume centroid of the original, unsplit 278-edge body using the limiting orientations of the split edges. They are positive. Hence sufficiently small openings from that starting position enter the certified component. This establishes the initial connection without assuming all possible entries from a distant realization belong to the same component.

The inputs include the seventeen rational starting shapes and the original one. Run `python -B verify.py` from the extracted directory with NumPy, SciPy and Python assertions enabled. The hull library proposes incidence candidates. The checker verifies supporting planes and closure exactly, computes the uniform centroid and equilibrium signs, and bounds every rounding error in the linear-programming certificates. The floating-point discovery solver is unnecessary for replay. [Coordinates, certificates and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-279-edge-components.zip)
