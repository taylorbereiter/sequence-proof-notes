# Three complete layouts and one marked assignment leave the seventeen-edge census

Research directed by Taylor Bereiter. Mathematical development, exact computation and independent replay by OpenAI Codex. December 3, 2026. Computational research note awaiting external review.

The surviving census contains **74,526 assignments on 516 layouts**. A layout specifies which corners, edges and faces meet. An assignment also specifies a possible pair of trees that describe directions of increasing distance from the center of mass, together with the unstable corner and stable face. An actual seventeen-edge prize solid must realize at least one surviving assignment. The existence of such a solid remains open. [Combined archive and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-hexagon-width-joint-census.zip)

| Step | Assignments removed | Assignments left | Layouts left |
|---|---:|---:|---:|
| Earlier joint census | — | 74,694 | 519 |
| Complete exclusions on layouts 190, 354 and 361 | 167 | 74,527 | 516 |
| Opposite-height exclusion on layout 584 | 1 | 74,526 | 516 |

The three whole-layout exclusions remove all 54 assignments on layout 190, all 57 on layout 354 and all 56 on layout 361. The separate height result removes the assignment on layout 584 with physical tree mask 109868, unstable corner 7 and resting face 5. That layout retains 153 assignments. The two lists of exclusions are disjoint. [Previous census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-path-joint-census.zip) · [Three-layout proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-three-high-corner-paths.zip) · [Opposite-height proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-opposite-height-transfer.zip)

The new table has 52,736 distinct combinations of layout, physical tree and unstable corner. Reconstructing each pair of trees from the edge mask gives 34 physical rooted-tree shapes, five polar rooted-tree shapes and 112 distinct pairs. Each of the 112 shape pairs in the previous census still occurs. An assignment can therefore disappear even while its two abstract tree shapes remain possible elsewhere.

## Replaying the census

Extract the combined archive and run `python -B -S recount.py` with Python 3.10 or newer. The bundled tables suffice for an offline recount. To also compare all three inputs and their SHA-256 digests against the published proof archives, place those ZIP files in one directory and run `python -B -S recount.py --archives PATH`. Each source proof archive documents its own mathematical verification.

The checker subtracts the exclusions twice, first by individual four-tuples and then by stable-face bit masks. It reconstructs both rooted trees for every survivor from the 633-layout atlas. The sorted four-tuples have SHA-256 `cf63e499f6e59f22df7e99a10b41023bb4dd842c5bde75865f94b38a49bf52b5` when encoded as compact ASCII JSON. Layout, corner and face labels start at zero. Each `remaining.json.gz` row has the form `[physical_tree_mask, unstable_corner, stable_face_bits]`. In `counts.json`, the four columns give the baseline count, the three-layout exclusions, the opposite-height exclusions and the final count.
