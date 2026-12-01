# A necessary change of stable face in two polyhedra

Research directed by Taylor Bereiter with OpenAI Codex. December 2026. External mathematical review is pending. The two rational polyhedra are deformations of the construction by Tancredi Schettini Gherardini. The archive includes his MIT license. [Original construction](https://arxiv.org/abs/2609.07827)

The 274-edge and 277-edge specimens each have one stable face and two unstable vertices at their uniform volume centroid. Their stable face has label 0. Each specimen admits interior reference points that yield exactly one stable face and one unstable vertex. **Every such reference point selects a different stable face.** This holds for every choice of unstable vertex. It also holds in a neighborhood of each realization among polyhedra with the same labeled incidences. The size of that neighborhood is unspecified.

| Specimen | Vertices | Faces | Certified reference point | Its stable face | Terminal boxes in the exclusion |
|---|---:|---:|---|---:|---:|
| 274 edges | 149 | 127 | $(7/8,3/4,1/8)$ | 122 | 736 |
| 277 edges | 152 | 127 | $(3/4,3/4,-1/4)$ | 41 | 750 |

The underlying [proof of existence of the off-center reference points](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/centers-and-clusters.md) gives the earlier fixed-hull and uniform-centroid results. This note identifies which face cannot serve as the unique stable face, even with complete freedom to choose the reference point. The general minimum edge count stays open.

Uniqueness on the stable side is essential. Both specimens admit interior reference points with face 0 uniquely closest and exactly one unstable corner. Additional faces then also give stable resting positions.

| Specimen | Reference point | All stable faces | Stable, saddle, unstable counts |
|---|---|---|---|
| 274 edges | $(29/160,29/32,61/160)$ | 0, 47, 55, 70 | 4, 3, 1 |
| 277 edges | $(21/80,71/80,29/80)$ | 0, 46, 54, 69, 95 | 5, 4, 1 |

## Why a unique stable face keeps its label

Let $n_i\cdot x\le b_i$ be the distinct supporting halfspaces, with nonzero outward normals. The distance from an interior reference point $c$ to plane $i$ is $d_i(c)=(b_i-n_i\cdot c)/\|n_i\|$. Each face attaining the minimum distance is strictly stable. Indeed the closest point on its plane lies on the ball of radius $\min_j d_j(c)$ about $c$. All other facet inequalities are strict at that point because their unit outward normals differ from the first. Thus if there is exactly one stable face, it uniquely minimizes $d_i(c)$. Along a continuous motion of the labeled planes and the pole, the index of a unique minimizer is locally constant. Two different starting labels at two poles on one body cannot persist as unique labels if the poles finish at the same point in a nondegenerate final realization. If the loaded pole keeps its unique stable face throughout, the uniform body must pass through a position with at least two stable faces. Either pole can change label if the motion allows both counts to change.

At a tie for closest face both perpendicular feet lie strictly inside their faces. Consequently both stable equilibria persist throughout an open interval around the tie in any continuous fixed-incidence motion.

On each fixed specimen the uniform centroid and the reference point in the first table have the same uniquely farthest corner. Squared-distance differences between fixed corners are affine in the reference point, so that corner stays uniquely farthest throughout the straight segment between the two poles. Distances to supporting planes are also affine on this segment. For the 274-edge body the closest face successively has label $0,91,71,122$. For the 277-edge body the labels are $0,78,82,55,41$. Every transition is enclosed within a rational interval of length less than $10^{-7}$ of the segment. The archive supplies these intervals. Between consecutive intervals the same label is uniquely closest at both endpoints and hence throughout. Inside each interval all remaining planes are farther than both competing planes at both endpoints and hence throughout. The intermediate face sequences are specific to those straight segments.

## Excluding every possible reference point with stable face 0

The exact checker enumerates the ridges by clipping every pair of facet planes. Every coordinate of each vertex has absolute value less than $19/10$, so the cube $[-2,2]^3$ contains every interior pole. The certificate divides this cube into smaller closed cubes. The 274-edge certificate visits 841 cubes, the 277-edge certificate 857. Each terminal cube satisfies one of the following geometric conditions throughout.

- A defining halfspace is strictly violated, or a particular supporting plane is strictly closer than plane 0 at all interior points of the body in this cube. The second calculation uses the signed distances to the two planes. Their difference is affine in the reference point, so strict comparison at the eight cube corners suffices. The checker evaluates each comparison exactly using integer signs and squaring.
- There are two disjoint nonempty groups of physical vertices. On every edge leaving either group, the initial derivative of squared distance from the reference point is strictly negative. A vertex maximizing distance within each group also has a strictly negative initial derivative along every internal incident edge. This follows because the difference in squared endpoint distances equals the initial derivative plus the squared edge length. Each group therefore contains a strictly unstable vertex.
- In the polar about the reference point, a nonempty group of vertices omitting the vertex for face 0 has the same strict outward-edge condition. It contains a strictly unstable polar vertex. For the original body, this means that the corresponding face is strictly stable. Indeed for $q_i=n_i/(b_i-n_i\cdot c)$, the physical perpendicular foot relative to $c$ is $q_i/\|q_i\|^2$. Strict negativity on all edges from $q_i$ puts this foot strictly inside every other supporting halfspace, because the tangent cone to the polar at $q_i$ is generated by those edges.

For a physical directed edge $x\to y$ the quantity being compared to zero is $(x-c)\cdot(y-x)$. For a polar edge $i\to j$, clearing the positive denominators in $q_i\cdot(q_j-q_i)$ leaves an affine function of $c$. Thus strict descent throughout a box can be verified by exact linear minimization of its negative. Each group lists all of its vertices. The checker reconstructs its entire edge boundary from the independently computed incidences. All terminal inequalities are strict. A finite collection of strict inequalities persists under sufficiently small perturbations of the labeled realization. The strict outer-cube margin and the unchanged edge lists give the neighborhood assertion.

## Reproduction

The archive contains the original integer halfspaces, both finite certificates, the supporting-face transition intervals and independent checkers. Its SHA-256 is `89ac3b8974be7ecc8ef99e528d73d08b3551c3e29daeca9ad2eeccf0b698c1f7`. Use Python with NumPy. From the extracted directory run `python replay_all.py`. The box verifier uses the original integer plane coefficients and exact sign checks. Its replay is independent of the coarse integer bounds used during discovery. [Download the checked archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-stable-face-exchange.zip)

To check the reference points in the second table, run `python check_stable_face_scope.py PATH_TO_EXTRACTED_ARCHIVE`. The checker tests interior containment, compares every supporting plane, and recomputes all equilibrium counts at each stated point. [Reference-point checker](check_stable_face_scope.py)

Canonical plane-data SHA-256 digests are `cc8a0ad1d786d679e9a00ba78bdebc160fcc8d8274ea1844b7ed3e681e03a5e6` for 274 edges and `83b7c7c51fd08313129cd13cc36b88fb208bca2f087306e5043886ccb9a525b3` for 277 edges.
