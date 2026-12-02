# Three layouts excluded and a volume restriction on the most common path pair

Research directed by Taylor Bereiter with mathematical development, exact computations and independent replays by OpenAI Codex. December 3, 2026. External mathematical review is pending.

**Three more layouts at seventeen edges are impossible for a uniform Gömböcedron.** The three are 570, 575 and 587. Their last 56 assignments have been ruled out for every convex realization. The joint census now contains **74,694 assignments on 519 layouts**. Our verified minimum-edge interval remains **17 through 278**. [Full symmetry proof and diagram](preserved-pentagon-degree.md) · [Previous census](forced-opposite-triangles.md)

## What the volume tells us

Suppose the unique unstable corner is the root of a tree with two uphill paths, one of length seven and one of length two. Give the peak label 0. Number the long arm 1 through 7 and the short arm 8 and 9, moving away from the peak.

![The two paths meet at the unstable corner 0. Corners 5, 6 and 7 at the end of the long path are highlighted.](quarter-volume-path.png)

**Removing corners 5, 6 and 7 and taking the convex hull of the remaining seven corners removes more than one quarter of the original uniform volume.** This holds for every choice of lengths, angles and physical face layout satisfying the tree assumptions. The proof also covers three new descendants branching below corner 4. In the present census three of the four covered ten-corner tree shapes occur, accounting for 20,171 assignments. Those assignments must obey the volume restriction. [Quarter-volume theorem, proof and exact checker](two-arm-quarter-volume.md)

We tested those 20,171 assignments on exact reference geometries across all 519 surviving layouts. For 3,898 assignments every equivalent labeling of its reference geometry fails the quarter-volume test. The volume ratio is invariant under invertible affine transformations, so those failures cover all stretches and shears of the reference coordinates as well. Combining the new test with previous contact conditions eliminates the last assignments in four more reference families. Other realizations of those layouts remain open. [Benchmark geometries and exact comparisons](quarter-volume-benchmarks.md)

Among the 1,264 distinct seven-corner hulls that failed, just five corners already enclose three quarters of the volume in 134 hulls. Six are necessary and sufficient in 828, and all seven are necessary in 302. This identifies smaller sets of corners on which to look for geometric proofs. The checker enumerates every subset using the two benchmark archives as inputs. Run `python -B -S check_quarter_volume_cores.py /path/to/archives`. [Exact subset checker](check_quarter_volume_cores.py)

There is also a sharp length limit. On two arms of four and two steps the hull of all their corners can reach at most 0.268860988851 times the root radius in the direction directly opposite the root. A planar arrangement attains the exact value under the uphill comparisons. The full uniform solid must reach at least one third of the root radius in that direction. [Sharp two-arm theorem](sharp-two-arm-ray.md)

For a separate volume test, draw diagonals on the faces away from corner 0 and join each triangle to 0. Each resulting tetrahedron occupies **less than three quarters** of the full volume. A tetrahedron occupying at least **two thirds** must have one of just three bases:

    {4,6,7}     {5,7,9}     {6,7,9}

The tip of the seven-step arm belongs to all three. The complete table covers all 84 choices of three nonpeak corners. The half-volume threshold already rules out 51 choices. Another 24 fail at three fifths, six more fail at two thirds, and the final three fail at three quarters. These thresholds apply to the canonical seventeen-edge corner path and to triangles on actual supporting faces. [All 84 proofs and exact verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-fan-bands.zip)

A tetrahedron that occupies much of the body constrains where its center of mass and other six corners can be. In coordinates measured from the tetrahedron's four faces, the proof bounds how much any other corner can extend beyond those faces. Those bounds must hold along with the uphill conditions along the entire path. A separate moment identity compares the height distribution over the whole body to the known heights inside one tetrahedron. The proof archive includes the mathematical derivations, the exact checks and the counts for overlapping tests. [Axial moment identity and equality example](marked-fan-axial-moments.md) · [Prior sharp bound on centroid coordinates](ten-percent-centroid.md)

## How the separate proofs overlap

The most frequently represented pair of trees had physical arms of lengths seven and two and polar arms of lengths seven and one. An assignment chooses the layout, both trees and both equilibrium contacts. The volume tests alone eliminate 1,308 of its previous 8,372 assignments across 418 layouts. Across all four proof sets, the target pair falls from 8,372 to **7,033**.

Google Antigravity supplied a separate derivation of the clipped tetrahedron integral used in the quarter-volume proof. The standard-Python interval checker covers all 33,623 angle boxes.

| Proof | Removed from the starting ledger | Additional after earlier rows |
|---|---:|---:|
| All remaining cases of layouts 575 and 587 | 27 | 27 |
| All remaining cases of layout 570 | 29 | 29 |
| Possible farthest corners from physical face planes in the target family | 24 | 24 |
| Tetrahedral mass, centroid and support-plane tests | 1,773 | 1,770 |
| **Distinct total** | | **1,850** |

The symmetry argument proves that if a nonidentity symmetry of the layout preserves a pentagon, the fixed pentagon corner must have three or five incident edges. It also proves that every corner fixed by a nonidentity layout symmetry has degree at most five. These are conditions on incidences and apply even when the actual shapes have no metric symmetry. [Pentagon proof](preserved-pentagon-degree.md) · [Farthest-corner proof](dominant-face-path.md)

The checker for the volume tests verifies 497 certificates comprising 7,885 positive definite integer matrix blocks. The joint checker reconstructs the 74,694 labeled assignments from five source archives. It finds 52,869 rooted physical trees and 112 distinct tree-shape pairs on the 519 layouts. The data and code can be replayed with standard Python. [Volume proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-fan-bands.zip) · [Joint census and replay instructions](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-path-joint-census.zip)

We also reran 266 of the successful configurations with their certified tetrahedron mass ceilings removed, keeping the other model conditions fixed. The search produced 109 exact control certificates covering 690 assignments, including 538 in the target family. The original proofs cover an additional 1,083 assignments overall and 770 in the target family relative to these controls. These counts compare what the two searches proved in the trial. The remaining controls may admit certificates that this run missed. The control archive checks the correspondence and all 1,573 matrix blocks. [Matched proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-fan-controls.zip)

The volume archive SHA-256 is `dc1e7a3b3adb23fe77ae3fc7e8748551b1536bee975068984942b53f394db846`. The joint census SHA-256 is `38b395e1e8ce4debdb980631169dc1de5beca8ea58cf8ce399330bca1041d108`.
