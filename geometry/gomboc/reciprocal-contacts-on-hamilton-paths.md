# Reciprocal contacts when the face path visits all nine faces

Research directed by Taylor Bereiter. OpenAI Codex developed the geometric models, certificates and exact replay. December 3, 2026. Computational preprint awaiting external review.

Suppose a convex polyhedron of uniform density has 17 edges, ten vertices, nine faces, one strictly stable face and one strictly unstable vertex, with nondegenerate equilibria. Consider its complementary pair of canonical ascent trees. If the face tree is a path visiting all nine faces and its root is an endpoint, the earlier classification puts the unstable vertex on the stable face. The corner tree also visits all ten corners in a path. Its root divides it into three and six steps, or four and five. [Previous geometric proof](paired-rim-feet.md)

The exact certificates here exclude **343 of the 459** remaining marked assignments in this face-path class. **116 remain.** A mark specifies the face map, the physical tree edges, the unstable corner and the stable face. The complete census still has 522 possible layouts after this packet alone. Among the surviving face-path assignments, 25 have a four-valent unstable corner and 23 have the peak at an endpoint of the distinguished returning edge on the stable polygon. The included tables give the before and after counts for every face size, peak valence and rim distance. [Starting census](522-layout-contact-census.md) · [Proof data and executable replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-reciprocal-hamilton-contacts.zip)

### The two extremal contacts share one scale

Let the origin be the true volume centroid. Let \(R\) be the largest vertex radius and \(r\) the smallest supporting plane distance. Write \(x_i=v_i/R\) for the normalized corners. If \(q_j\cdot v=1\) is the supporting equation for face \(j\), write \(Q_j=rq_j\). Both the peak corner \(X\) and the polar vertex \(Q_s\) of the resting face have norm 1. Every true incidence satisfies \(x_i\cdot Q_j=\gamma\), where the common scale is \(\gamma=r/R\). Every other incidence product is at most \(\gamma\) and at least \(-3\gamma\) by centroid asymmetry. The previous aspect bound gives \(2/41\le\gamma\le1\).

The physical resting point in these units is \(\gamma Q_s\). It belongs to the convex hull of the physical corners on face \(s\). Conversely \(\gamma X\) belongs to the convex hull of all \(Q_j\) incident to \(X\). Indeed \(X\cdot Q_j=\gamma\) on this polar face. The radial direction of a strict farthest corner lies in the interior of its normal cone, so the perpendicular foot is in this face. These two barycentric relations involve the **same** scalar \(\gamma\). They apply in arbitrary homogeneous polyhedra with these marked contacts and do not depend on the Hamiltonian assumption.

### Reciprocal polygon angles

**Theorem.** Suppose a farthest corner lies on a closest supporting face, with both reciprocal perpendicular feet in their face interiors. Let \(A\) be the polygon angle at the farthest corner on the physical face and \(B\) the angle at the corresponding polar vertex on the reciprocal polar face. Then

\[
                 4\arctan\sqrt{r/R}\ \le\ A+B\ <\ \pi .
\]

Thus the two angles cannot both be right or obtuse. The lower bound can be attained by an ordinary homogeneous tetrahedron with these two distinguished global contacts. The theorem concerns any such incident corner and face of a three-dimensional convex polyhedron. It does not require unique equilibria or a seventeen-edge hypothesis.

To prove it choose coordinates \(Q_s=(0,0,1)\), \(X=(d,0,\gamma)\), \(d=\sqrt{1-\gamma^2}>0\). The case \(\gamma=1\) would place every vertex of the nontrivial face in the unit ball on its tangent plane, which is impossible. On the physical polygon the ray from \(X\) to \(\gamma Q_s\) splits its angle into two positive angles \(\alpha_i\), one for each incident polygon edge. They are acute because an edge from a farthest corner \(X\) to a different corner \(Y\) satisfies \(2X\cdot(Y-X)=|Y|^2-|X|^2-|Y-X|^2<0\). On the polar polygon use the inward ray from \(Q_s\) to \(\gamma X\) to obtain angles \(\beta_i\) in the same way. Match sides across the common physical edge. The associated edge directions are perpendicular since both endpoints of that physical edge lie on both of its supporting faces.

The inward unit directions in the two planes are \(U=(-1,0,0)\) and \(U'=(\gamma,0,-d)\). Both have the common perpendicular \(V=(0,1,0)\). Matched unit edges thus have coordinates \(\cos\alpha_i\,U\pm\sin\alpha_i\,V\) and \(\cos\beta_i\,U'\pm\sin\beta_i\,V\). Their zero scalar product forces the transverse signs to agree and gives the exact formula

\[
                 \tan\alpha_i\tan\beta_i=\gamma .
\]

The sum on each side is less than \(\pi/2\), and its tangent equals \((\tan\alpha_i+\tan\beta_i)/(1-\gamma)\). The arithmetic-geometric mean inequality gives \(\alpha_i+\beta_i\ge2\arctan\sqrt{\gamma}\). Summing the two sides proves the theorem.

For equality, take the four corners \((24,0,7),(-10,k,7),(-10,-k,7),(-4,0,-21)\), where \(k=34\sqrt7/5\). Their uniform centroid is zero and the first is uniquely farthest with \(R=25\). The horizontal base is the unique closest supporting plane with \(r=7\), and its foot is inside its triangle. The other squared supporting distances are \(2023/39,2023/39,14161/205\), all greater than \(49\). The two physical slopes are \(k/34=\sqrt{7/25}\), giving equality on both sides. A rational-coordinate control sets \(k=18\). The checker verifies both configurations directly from their vertices.

The \(\mathrm{flag}\) model lifts both identities to matrices. If \(G\) is the joint Gram matrix of the two sets of unit-scaled vectors, the two scalar-weighted matrices are \(\gamma G\) and \((1-\gamma)G\). Only the needed principal submatrices are retained. They add to the same unweighted submatrix on each side, share identical entries on the common indices, and the peak diagonal of \(\gamma G\) equals the incidence product \(X\cdot Q_s\). The convex weights of \(\gamma X\) multiply their shared Gram submatrix. Those of the physical resting point use the same tetrahedralization and resting-face blocks as in the earlier proof.

The optional \(\mathrm{massflag}\) model also weights the common geometry by \(u_f=4b_f\), with \(b_f\) the fraction of the body in the pyramid from the centroid to wall \(f\). The normalized polar balance gives \(\sum u_fQ_f=0\) and \(\sum u_f=4\). The volume fraction \(H_{Xf}\) of the pyramid from the physical peak to the same wall satisfies \(4\gamma H_{Xf}=u_f(\gamma-X\cdot Q_f)\) by its height above that base. A deterministic triangulation sums the exact tetrahedral weights comprising \(H_{Xf}\). The published depth mass floors constrain the same \(u_f\). [Pyramid masses](nine-face-pyramid-masses.md)

There is also a formulation in physical plane-foot coordinates. Write \(z_j\) for the perpendicular foot of actual wall \(j\), with the common physical scale \(R\). For the walls incident to \(X\), reweight the barycentric coordinates \(\lambda_j\) of the polar foot by dividing by \(|z_j|^2\) and renormalizing. The resulting \(\beta_j\) satisfy

\[
\sum_j\beta_j z_j=aX,\qquad
a=\frac1{\sum_j\lambda_j/|z_j|^2},\qquad
\frac4{1681}\le a\le1 .
\]

Here \(X,z_j\) are all divided by \(R\), so \(X\) has norm one and every wall foot has length in \([r/R,1]\). In the \(\mathrm{mutual}\) model, each \(\beta_j\) multiplies the Gram matrix of the same peak, its two incoming neighbors and all incident feet. The parts sum to its unweighted matrix, and the \(a\) and \(1-a\) parts likewise sum to that matrix. The \(\mathrm{foot}\) model uses the physical plane feet, their incidences and the existing face and rim projections.

### When the polar path fixes a physical edge foot

Number the nine polar vertices from zero at the root to eight at the far endpoint. On the arrow \(2\to1\) the only possible third polar vertex in a wall-contact alternative is 3. On \(3\to2\) it is 4. For a physical edge crossed by either arrow, the checker examines both endpoints of that physical edge. At each endpoint the other physical edge of the child face determines the third polar vertex. If neither wall offers the permitted third vertex, the previous normal-cone theorem forces line contact. The perpendicular foot on the reciprocal physical edge then lies in the segment. Both endpoint derivatives toward its interior are nonpositive. The mass and geometry checker adds these rows only under this incidence test. [Normal-contact theorem and table](normal-cone-contact-trees.md)

For a canonical endpoint-rooted path, the complete published polar comparison diagrams are 69 and 104. The only additional nonconsecutive ascent allowed by either is \(8\to6\). With physical feet normalized by \(R\), a polar ascent from \(i\) to \(j\) gives \(z_i\cdot z_j\ge|z_j|^2\). Omitting a comparison from the physical tree alone gives no such sign. The resting hexagon constraints include all three long inner diagonals and at least four short ones, with the two possible exceptions skipping adjacent vertices. [Complete diagrams and diagonal proof](paired-rim-feet.md)

### Exact replay

Extract the archive and run \(\texttt{python -B -S replay.py --workers 4}\). No numerical packages are required. The checker reconstructs all 459 marked assignments from the frozen 81,508-assignment census, regenerates every used triangle decomposition and constraint, and validates the integer separating matrices. The mode inventory is core (244), foot (1), mutual (2), product (76), ridge (20). The total is **15,700** positive definite matrices. The largest verified error numerator is 5,399,325,023 against a common denominator of \(10^{10}\). Matrices from the physical rim and coupled contact models are checked by fraction-free elimination in both forward and reverse order. The marked exclusion masks are in \(\texttt{excluded.json.gz}\).

Of these 343 contradictions, 320 use the earlier single-face geometric constraints, 20 use the complementary nearest-face and edge constraints, and three use the joint physical plane-foot formulations described here. The two simultaneous unit-scaled contact formulations \(\mathrm{flag}\) and \(\mathrm{massflag}\) produced no additional archived contradictions in this bounded search. The angle theorem and its equality example are analytic. [Complementary nearest-face constraints](assigned-face-nearest-points.md)

These arguments bound necessary equilibrium configurations. The existence of a seventeen-edge solid with the required equilibria and its minimum edge count remain open.
