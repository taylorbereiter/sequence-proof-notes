# Three removed corners rule out four more benchmark solids under every affine deformation

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

Four uniform benchmark solids, with layout identifiers **76, 191, 254 and 307**, cannot acquire the required one stable face, one unstable corner and zero saddle points under any invertible affine deformation. For their last possible corner trees, removing the three indicated terminal corners leaves 93.7% to 96.6% of the solid. The quarter-volume theorem requires the seven surviving corners to enclose **strictly less than 75%**. Every affine deformation multiplies both volumes by the same absolute determinant, so stretching, shearing or rotating these solids preserves the contradiction. Their layouts remain open to other realizations. [Quarter-volume theorem and proof](two-arm-quarter-volume.md) · [Benchmark coordinates](three-mass-tests-all-layouts.md)

| Benchmark layout | Unstable corner | Resting face | Remaining labeled trees before the volume test | Fraction retained |
|---:|---:|---:|---|---:|
| 76 | 4 | 6 | 104236 | 96.56% |
| 191 | 4 | 6 | 109900 | 94.28% |
| 254 | 3 | 1 | 75686 | 94.47% |
| 307 | 7 | 7 | 14275, 14277 | 93.75% |

The numbers identifying corners and faces belong to separate lists, so a corner and a face can have the same number. For layout 307 the two trees retain the same seven corners. `last-affine-assignments.json` gives the exact integer volume ratios and retained labels for all five assignments. The percentages in the table are rounded for display.

## From the full census to a test on a particular solid

All 549 reference solids have integer coordinates after a common rational scaling. The reference set contains one solid per layout at an earlier cutoff. The current universal census retains 74,694 joint assignments on 519 of these layouts. A previous affine test left 138 possible unstable-corner/resting-face pairs on 118 benchmark solids. Intersecting these results, with every symmetry-equivalent labeling included, leaves 324 fully labeled joint assignments on 94 benchmark solids before applying the quarter-volume theorem. Afterwards 266 remain on 90. Combining the three necessary tests therefore rules out **459 of the 549 benchmark affine classes**. [Earlier affine contact test](joint-benchmark-contacts.md) · [Exact current census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-path-joint-census.zip)

The volume theorem applies to a root with a two-step arm and a four-step chain followed by three descendants, in any branching pattern below the fourth step. The retained set is the root, the two short-arm vertices, and the first four vertices on the long side. Exactly **20,171** of the 74,694 assignments have this form. For each we reconstruct both the actual rooted labels and every placement obtained by a symmetry of the layout. A particular benchmark's edge lengths need not share that symmetry.

The 20,171 assignments expand to 21,135 labeled placements. A total of 4,151 fail the volume test. In 3,898 of the 20,171 assignments every placement fails. The failures span 415 benchmark layouts. In 146 assignments only some of the symmetry-equivalent placements fail. Applying the test only to the atlas's chosen representative would have counted 3,966 failures. The checker calculates 6,906 distinct seven-corner hulls by two methods, enumerating supporting faces and inserting vertices into a triangulated hull. The two methods agree as integers for all retained hulls and all 549 whole reference solids. No tested ratio equals the three-quarter threshold.

## An explicit range of projective changes

Write an invertible projective transformation as $x\mapsto (Ax+b)/d(x)$, with the affine denominator $d$ positive on the solid $P$. Set $\kappa=\max_P d/\min_P d$. The extrema occur among the ten corners. The volume Jacobian in three dimensions is $C/d(x)^4$ with $C$ constant and positive. The transformation takes a convex hull to the convex hull of its transformed points. If $f=|K|/|P|$ is the retained fraction, the ratio of transformed retained volume to transformed omitted volume is at least $f/[\kappa^4(1-f)]$. Thus an initial fraction satisfying $f\ge3\kappa^4/(1+3\kappa^4)$ preserves the contradiction after every such projectivity, followed by any invertible affine change.

| Maximum denominator ratio | Marked assignments excluded on every symmetry-equivalent placement throughout this range |
|---:|---:|
| 1 | 3,898 |
| 1.1 | 2,676 |
| 1.25 | 1,513 |
| 1.49 | 752 |
| 1.5 | 708 |
| 2 | 124 |

Each of the five labeled trees in the first table remains impossible through $\kappa=1.49$. This explicit factor applies to those trees. Previously excluded contact pairs can change under a projective deformation.

There is also a qualitative neighborhood result for the 459 excluded benchmark classes. Within a fixed face layout the volume centroid varies continuously, as do the vertices of the polar defined using that centroid. For each of the finite possible tree pairs, the earlier contact test seeks two points in convex hulls of those vertices and imposes weak dot-product inequalities. Their barycentric weights belong to compact simplices. The scalar representing the squared inner-to-outer radius ratio can also be kept as a bounded variable in the closed interval $[4/1681,1]$. If feasible contacts occurred along a sequence of nearby realizations converging to the benchmark, a subsequence would have the same discrete labels and its weights and scalar would converge. The limiting contacts would pass the same weak tests at the benchmark. An excluded pair therefore stays excluded locally. The volume ratios also vary continuously and all observed threshold failures are strict. Taking the intersection of finitely many such neighborhoods shows that these exclusions persist under sufficiently small coordinate changes within the layout and then arbitrary invertible affine deformation. The computation gives no common numerical radius for this whole-solid neighborhood.

The universal census still contains 74,694 assignments on 519 possible layouts. The prize bounds remain 17 and 278 edges.

## Reproduction

Place the three source archives listed in `sources.json` together and run `python -B -S replay.py DIRECTORY` from a clean extraction. The checker verifies their digests and recomputes the hull volumes, every marking and its symmetry orbit, the exact contact-pair intersection, and every projective threshold. `python -B -S check_two_arm_volume.py` runs the underlying height-based omission proof. [Data and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-quarter-volume-benchmarks.zip)

A clean extraction reproduced all results and the two-arm theorem counts of 408 and 33,215 interval boxes in 3.9 seconds. The complete supplement is 209,586 bytes and has SHA-256 21617c39434f109415631b707fb3d9175783941fe4b120cd455fe91a0f71f431.
