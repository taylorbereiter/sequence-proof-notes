# A centroid-shift bound rules out a marked 17-edge placement

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

On layout 565, a homogeneous convex polyhedron in the nondegenerate Gömböc prize class cannot have corner 8 as its unique unstable corner with the canonical uphill tree numbered 60686. The absolute tree classifications and the possible edge minima leave one candidate stable face, numbered 8. This eliminates one previously open marked placement. Layout 565 has other choices of corner and tree. Up to every symmetry of its face graph, the placement is distinct from those in our earlier lists of [70 marked exclusions](shared-volume-signs.md) and [17 marked exclusions](nine-layout-transfer.md).

Corner 1 has three neighbors, numbered 0, 7 and 9. Removing it cuts off the tetrahedron with those four corners. Write $p$ for corner 1, $g$ for the old uniform centroid and $g'$ for the centroid after deletion. The simple-corner theorem places $p+4(g'-g)$ inside the removed tetrahedron. This sharply limits how much the balance point can move and in which directions. [The geometric theorem and its proof in every dimension](simple-corner-centroid.md)

### How the displacement enters the certificate

Take $g=0$. Let $\mu$ be the removed tetrahedron's share of the original volume, and $G$ the matrix of scalar products of the ten corner vectors. The theorem gives nonnegative weights $\tau_a$ on the four tetrahedron corners, with sum one, such that $4g'=\sum_a\tau_a(a-p)$. Independently, the centroid formula gives $4(1-\mu)g'=-\mu\sum_a a$. Put $\eta_a=(1-\mu)\tau_a$. Then

$$
\sum_a\eta_a=1-\mu,
\qquad \sum_a\eta_a(a-p)+\mu\sum_a a=0 .
$$

A partition of the original solid into eight tetrahedra from corner 7 already contains the cut tetrahedron. Its volume fraction times $G$ is therefore among eight existing positive semidefinite matrices. Adding the four matrices $\eta_aG$ imposes the displayed equations by taking scalar products with each corner vector. An integer certificate contradicts the proposed tree on these twelve matrices. Its exact rounding charge is $58/10^{10}$ against a normalized margin of one.

For comparison, the same numerical search with the four new matrices omitted did not find a certificate. A separate search that imposed the existence of a second unstable corner after deletion also did not find one on its own. Those observations concern solver behavior. The twelve-matrix certificate uses only the centroid-shift theorem and the original tree and centroid restrictions.

The archive includes the proof record, the geometric theorem, 24 exact rational examples, and both earlier marked-placement archives. After extracting it, run `python -B -S check_corner_shift_placement.py` with assertions enabled. It replays the earlier proofs, checks nonoverlap under every graph symmetry, and verifies the new certificate with standard Python integer arithmetic. [Download the proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-simple-corner-placement.zip)
