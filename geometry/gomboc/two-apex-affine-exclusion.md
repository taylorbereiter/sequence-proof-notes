# A complete affine exclusion for a 277-edge two-apex solid

[Download the rational solids, proof data, and independent checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-apex-277-affine-exclusion.zip)

Research directed by Taylor Bereiter. Construction, mathematical development and exact internal verification by OpenAI Codex, December 2026. The underlying polyhedral coordinates descend from Tancredi Schettini Gherardini's construction. The proof packet includes the source attribution and MIT license. External mathematical review is pending.

**Theorem.** Every invertible affine image of the specified uniform 277-edge solid fails to have exactly one stable resting face and exactly one unstable balancing corner. A uniform shear or stretch of any strength, along any directions, is covered. The result concerns this particular solid. The smallest qualifying construction verified by this project still has 278 edges.

The starting solid adds two corners to a 274-edge core. One is beyond a single triangular face, and the other is beyond four faces meeting at a corner. The checker reconstructs the two additions from their published rational coordinates and checks every new supporting plane. The resulting solid has 151 vertices, 277 edges and 128 faces. At its uniform volume centroid it has two stable faces, one saddle edge and one unstable corner. [Original two-apex control and source](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-apex-277-control.zip)

### How the affine proof covers infinitely many transformations

After placing the uniform centroid at the origin, a linear transformation \(L\) measures squared distances by \(x^TMx\), where \(M=L^TL\). A translation or common positive scale has no effect on the number of equilibria. Normalizing the trace therefore leaves five independent metric coordinates. The physical vertices must all admit nondecreasing paths toward any unique unstable corner. The corresponding condition on the polar polyhedron, with the inverse metric, is necessary for a unique stable face. A separate necessary bound on the eigenvalues of the transformed solid's volume covariance constrains the metric. The certificate covers the entire trace-normalized metric domain and allows the identity of either target equilibrium to change. [Affine method and covariance proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-all-edge-saving-single-affine-orbits.zip)

Two exact implementations checked all **2,275 terminal boxes**. In 1,575 boxes the possible physical ascent paths cannot all reach a common corner. In 243 the same obstruction holds for the polar polyhedron. The other 457 violate the necessary spectral bound. The second implementation reconstructs the hull through separately checked supporting-plane incidences and computes interval bounds with a different interpolation formula.

### A separate change of both added corners

A rational deformation moves both added corners and applies a common invertible linear transformation, retaining every original face incidence. Two validators confirmed the same counts of stable faces, saddles and unstable corners. The checker recovers the common transformation from three linearly independent corresponding corners and verifies that all 149 other-than-tip corners obey it. The two tips each move relative to that transformation.

The additional rest lies on the triangle built over the edge shared by core faces 50 and 125. Its angular clearance gives a signed test with zero at the loss of a strict resting position. Let \(g\) be the uniform centroid, \(n\) the outward normal of the triangle, and \(x\to y\) an edge in the counterclockwise order viewed from outside. Set \(w=(x-g)\times(y-x)\). The clearance used here is the minimum of \(n\cdot w/(|n||w|)\) over its three edges. All three terms are strictly positive at both geometries. Exact comparisons of their squares give these intervals.

| Solid | Lower bound on clearance | Upper bound on clearance |
|---|---:|---:|
| Original two-apex 277 | 0.001181707753 | 0.001181707754 |
| After moving both tips | 0.001180822801 | 0.001180822802 |

The extra face's clearance decreases by approximately **0.075%** and remains strictly positive. The all-affine exclusion above applies to the starting solid. The moved example has the stated counts and clearance at its specified coordinates.

Extract the proof archive and run `python -B replay.py` with Python 3.10 or later, NumPy and SciPy. The replay needs no network and uses only files in the archive. [Proof, rational solids and both checks](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-apex-277-affine-exclusion.zip)
