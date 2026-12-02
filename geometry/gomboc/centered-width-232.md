# The opposite support distances must differ by more than a factor of 2.32

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational research note awaiting external review.

**Every uniformly dense seventeen-edge polyhedron with exactly one stable face and one unstable corner in the nondegenerate prize class has a direction in which one supporting plane is more than \(58/25=2.32\) times as far from the center of mass as the opposite parallel plane.** Along this direction the center of mass lies within \(25/83\), about 30.12%, of the total width from the nearer plane. If the ratio is at most 2.32 in every direction, at least eighteen edges are required. These statements are invariant under every invertible affine change of coordinates. [Earlier 2.075 bound](double-width-at-seventeen.md) · [Seventeen-edge lower bound](seventeen-edges.pdf) · [Exact certificate and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-asymmetry-232.zip)

The same new obstruction holds for any nondegenerate uniform nine-faced polyhedron with one stable face whose true-edge polar ascent tree consists of a seven-step arm and a one-step arm from that face. In this statement the number of original corners, edges and unstable equilibria can be arbitrary.

## Opposite-ray weights and the volumes of the actual face pyramids

Take the physical volume centroid as origin. Write \(P=\{x:q_i\cdot x\le1\}\) and \(Q=\operatorname{conv}\{q_i\}\). The largest ratio of opposite support distances is \(s(P)=\max_{i,x\in P}(-q_i\cdot x)\), also the smallest \(s\) with \(-P\subseteq sP\). It equals \(s(Q)\). Suppose \(s(P)\le S=58/25\). The inclusion \(-Q/S\subseteq Q\) gives, for each polar corner \(q_h\), a convex combination \(\sum_i\lambda_{hi}q_i=0\) with \(\lambda_{hh}\ge1/(1+S)=25/83\). Indeed, the far boundary point \(-kq_h\) has \(k\ge1/S\). Join that point to \(q_h\), and expand it as a mixture of polar vertices.

There is a second actual balancing equation at each face. Write \(b_i\) for the physical fraction of volume in the pyramid from the centroid to face \(i\), and \(c_i\) for the area centroid of that face. The canonical polar opposition coefficients are
\[
 w_{hi}=3b_i(1-q_h\cdot c_i),\qquad
 \sum_i w_{hi}=3,\qquad \sum_i w_{hi}q_i=-q_h .
\]
They vanish at \(i=h\) and lie between zero and \(10/9\). Also \(u_i=4b_i\) satisfies \(0\le u_i\le1,\ \sum_i u_i=4,\ \sum_i u_iq_i=0\). The last vector identity is the equilibrium of the area normals. The upper bound \(b_i\le1/4\) follows from affine subspace concentration at a single point. [Opposition and physical pyramid identities](nine-face-pyramid-masses.md) · [Uniform bound for the canonical opposition coefficients](sharp-polar-coefficients.pdf) · [Freyer, Henk and Kipp, Theorem 1.1](https://arxiv.org/abs/2207.08477)

The assumption \(s(P)\le S\) links the rows at all nine source faces through the nine **same** volume fractions:
\[
   w_{hi}\le\tfrac34(1+S)u_i .
\]
Indeed, the slack \(1-q_h\cdot x\) lies in \([0,1+S]\) throughout the physical body. On a neighboring face \(i\), this nonnegative affine function attains zero at the common edge. Its mean on the planar face is at most two thirds of its maximum. To see this, take a point of zero slack and scale the face about it by \(t\in[0,1]\). The copy occupies area fraction \(t^2\) and has slack at most \(t\) times the maximum. Integrating the resulting tail bound \(1-t^2\) gives \(2/3\). Therefore every true-edge neighbor on the chosen face tree satisfies the stronger
\[
   w_{hi}\le\tfrac12(1+S)u_i .
\]
These weights use the homogeneous volume of the original solid. No centroid assumption on the polar is needed.

## The exact contradiction for the seven-and-one face tree

Let \(G_{ij}=q_i\cdot q_j\), normalized so the farthest polar vertex \(q_0\) has norm one. All the displayed linear comparisons remain homogeneous in \(G\). The verifier constructs positive semidefinite blocks representing weighted copies of \(G\).

* Each of the nine opposite rays supplies nine blocks \(\lambda_{hi}G\) summing to \(G\).
* Each of the nine opposition rows supplies eight complementary pairs \(z_{hi}G,(1-z_{hi})G\), with \(z_{hi}=9w_{hi}/10\).
* Nine further complementary pairs \(u_iG,(1-u_i)G\) represent the shared face-pyramid volumes.

Together with \(G\), these make 244 blocks of order nine. All vector identities are tested against each of the nine polar vertices. The two upper bounds coupling \(w_{hi}\) and \(u_i\) are multiplied by the nonnegative diagonal entries of \(G\). Every block inherits the actual ascent-tree, root-radius and angular comparisons. It also inherits forbidden-parent inequalities from the earlier exhaustive exclusion of 280 rooted nine-vertex polar tree shapes. The adjacency improvement uses only actual edges belonging to the chosen tree. [Six remaining polar tree shapes and exact prerequisite](polar-coupled-280.md)

The archived integer multipliers combine those necessary equations and inequalities into a contradiction at \(G_{00}=1\). The independently written standard-Python checker reconstructs all rows and verifies that all 244 resulting symmetric matrices are positive definite in both pivot orders. The normalization is \(10^{23}\) and the total rounding and diagonal-padding charge is **zero**.

## From one face tree to every seventeen-edge candidate

Of the 74,694 equilibrium assignments in the pinned census, 29,642 use the seven-and-one face tree. The certificate rules out \(s(P)\le58/25\) for all of them at once. In another 44,936 assignments the face branches have depths six and one, or six and two. The sharp opposite-ray theorem gives an opposite support ratio at the resting face of at least \(64/27>58/25\). For the remaining 116 assignments the polar tree has an eight-step chain. The paired physical branches have depths six and three in 76 assignments and five and four in 40. Their verified rational opposite extents at the unstable corner exceed 2.365 and 2.563, respectively. Together these three classes cover all assignments on all 519 surviving layouts. The conclusion imposes a shape restriction on every candidate; it leaves the unrestricted minimum-edge prize question open. [Sharp two-arm theorem](sharp-two-arm-ray.md) · [Full pair census and rational width calculations](double-width-at-seventeen.md)

As one consequence, a seventeen-edge candidate cannot fit between a centrally symmetric convex body and a concentric copy scaled to \(18/25=72\%\) in length, even if their center differs from the physical volume centroid. The elementary change-of-center bound for a \(t\)-sandwich gives \(s(P)\le t^{-2}+t^{-1}-1\). At \(t=18/25\) this is \(751/324<58/25\). [Change-of-center proof](centered-asymmetry.md)

Extract the archive and run <code>python -B -S replay.py</code>. The replay also rebuilds all 74,694 assignments and their two rooted trees from the frozen census, authenticated by its SHA-256 digest. The earlier tree and coefficient theorems are prerequisites linked above. [Verification archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-asymmetry-232.zip)
