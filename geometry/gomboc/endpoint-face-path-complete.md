# A seventeen-edge candidate must stand with its center below one third of its height

Research directed by Taylor Bereiter. OpenAI Codex developed the geometric argument, computations and exact replay. December 3, 2026. Computational research note awaiting external mathematical review.

**Stand a hypothetical uniformly dense seventeen-edge Gömböcedron on its unique stable face. Its center of mass must lie at most 32.52% of the way from the supporting table to its highest point. At least two distinct sides of the resting face meet neighboring faces at interior dihedral angles greater than 92.79°. One of the two angles must exceed 116.75°.** These restrictions concern the actual resting orientation. The unrestricted minimum number of edges remains open. [Previous support-width theorem](double-width-at-seventeen.md) · [Exact certificates and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-endpoint-face-path-complete.zip)

## Which face paths are possible

The body has ten corners and nine faces under the earlier seventeen-edge classification. Take its volume centroid as origin. Write the true supporting planes as \(q_i\cdot x=1\). The nine vectors \(q_i\) are the vertices of the polar polyhedron. A canonical choice of a tree of physical edges rising towards the unstable corner yields a complementary tree in this polar graph, rooted at the stable face. Each child \(q_i\) and its parent \(q_j\) obey \(q_i\cdot q_j\ge |q_i|^2\). At least one of the previously enumerated assignments must describe any actual candidate. [Joint baseline and its prerequisites](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-hexagon-width-joint-census.zip)

The starting ledger contains 74,526 assignments on 516 layouts and five rooted polar tree shapes. Four of the shapes have exactly two children at the root. The remaining shape is a path of eight edges visiting all nine faces with the root at an endpoint. Earlier reciprocal-contact constraints had reduced this path to 116 assignments. Two disappeared in subsequent whole-layout exclusions. The 114 at the present cutoff occur on 88 layouts. In 74 the complementary path through the physical corners has branches of three and six edges, and in 40 the branches have four and five. [Earlier path classification](reciprocal-contacts-on-hamilton-paths.md)

**All 114 remaining endpoint-rooted face paths are impossible.** In particular a seventeen-edge candidate always admits a canonical complementary pair whose face tree has two branches at its root. Every canonical assignment covered by the classification has this property. Other spanning trees of the same graph can have different shapes. If canonical choices are resolved by a small affine perturbation inside the nondegenerate stratum, finitely many assignments occur. One can pass to a fixed assignment along a subsequence, and its weak dot-product inequalities survive the limit.

## Upright height and dihedral angles

Let \(r=1/|q_s|\) be the distance of the center from the resting plane. In the four remaining shapes one of the two root branches has depth seven and the other has depth one, or the longer has depth six and the other has depth at most two. The opposite-ray bound proved previously gives

\[
   \max_{x\in P}(-q_s\cdot x)\ge
   \begin{cases}
      \sec^7(\pi/7),&\text{for depths seven and one},\\
      64/27,&\text{when the longer depth is six}.
   \end{cases}
\]

The tabletop is the plane \(q_s\cdot x=1\). The highest point above it is at the physical distance \(H=r(1+\max_{x\in P}(-q_s\cdot x))\). Consequently \(r/H\le 1/(1+\sec^7(\pi/7))=0.32519648\ldots\). If the longer face branch has depth six, the stronger estimate is \(r/H\le27/91\). The earlier global 2.32 support ratio can occur in a different direction. [Opposite-ray estimates and rational checks](double-width-at-seventeen.md) · [Global 2.32 result](centered-width-232.md)

Let \(q_i\) be either child of \(q_s\), and \(d_i=1/|q_i|\) its supporting-plane distance. The two faces share a genuine physical edge. The foot of the perpendicular from the center to the neighboring face's extended plane is \(z_i=q_i/|q_i|^2\). Since \(q_s\cdot z_i\ge1\), this foot lies at tabletop level or below. The cosine of the angle between the outward normals is at least \(|q_i|/|q_s|=r/d_i\). The interior dihedral is the supplement of that angle. Every \(d_i\) is at most the largest corner radius \(R\), and \(R/r<41/2\). The two dihedrals therefore each exceed \(\pi/2+\arcsin(2/41)\), about 92.7960 degrees, with equality in the uphill comparison itself allowed. [Centered radius bound](seventeen-edge-radius-20-5.md)

## One resting-face dihedral exceeds 116.75 degrees

Scale all polar vectors so the root \(p\) has unit length. The true volume centroid gives \(-P/3\subseteq P\), hence \(-Q/3\subseteq Q\) on the polar side. Some polar vertex \(x\) must therefore have \(-p\cdot x\ge1/3\). Along a chain each turning angle \(a\) is acute and multiplies the available radius by at most \(\cos a\). To reach a positive projection on \(-p\), append the acute angle of that final projection. These angles sum to at least \(\pi\) by spherical triangle inequality. In at most two steps the projection is bounded above by \(\cos^3(\pi/3)=1/8\), using the concavity of \(\log\cos\) and padding with zero angles if necessary. Thus \(x\) lies in the longer branch. [Centroid inclusion and its polar form](centered-width-232.md)

Write \(m\in\{6,7\}\) for the depth of this branch, and \(\theta\) for the interior dihedral between its first face and the resting face. The child radius is at most \(\cos(\pi-\theta)\). Its direction makes angle \(\theta\) with \(-p\). From that child to the required vertex there are at most \(m-1\) further turns. Including the final projection and padding with zeros gives \(m\) acute angles of total at least \(\theta\), in any spatial dimension. Applying the same cosine product estimate gives

\[
                \tfrac13 \le -\cos\theta\,\cos^m(\theta/m).
\]

The right side increases from zero on \([\pi/2,m\pi/(m+1)]\), since its logarithmic derivative is \(\tan(\pi-\theta)-\tan(\theta/m)\). At 116.75 degrees if \(m=7\), and at 118.69 degrees if \(m=6\), it is strictly less than one third. Both test angles are inside their increasing intervals. The replay certifies those strict inequalities by rational Taylor bounds and a rational lower bound on \(\pi\) from Machin's formula. Thus the longer-branch dihedral exceeds 116.75 degrees in every case and exceeds 118.69 degrees for branches of depth six.

Keeping the actual child length \(\rho=|q_i|/|q_s|\) instead of its cosine upper bound also gives \(1/3\le\rho\cos^m(\theta/m)\). Substituting the lower angle bounds just proved yields \(\rho>9/20\) for \(m=7\) and \(\rho>12/25\) for \(m=6\). Thus the extended plane of this neighboring face lies within \(20r/9\) of the center in every case, and within \(25r/12\) for depth six. In a polar Gram matrix these are the linear squared-radius comparisons \(400G_{ii}>81G_{ss}\) and \(625G_{ii}>144G_{ss}\), respectively.

## Volume and arithmetic verification

One certificate uses the complementary nearest-face and edge projection model. The other 113 use the signed tetrahedron volumes of the actual physical solid. Triangulating the boundary from one corner expresses its volume and first moment as sums of signed tetrahedral determinants. Coplanar face corners and the affine determinant identities constrain those same determinants in every triangulation. The centroid is the physical uniform-volume centroid throughout. [Nearest-point constraints](assigned-face-nearest-points.md) · [Shared signed-volume and corner-deletion constraints](fixed-pentagon-corners.md)

For the latter certificates, removing a vertex of degree three removes its corner tetrahedron. Removing a set of pairwise nonadjacent such vertices removes tetrahedra of disjoint interiors. Their volumes and summed corner coordinates constrain the retained centroid, which gives additional linear identities in the signed volumes multiplied by the Gram entries of the original ten vertices. A candidate would provide positive semidefinite matrices for all these products with nonnegative volume weights. The integer multipliers contradict the normalized root radius. The checker verifies the labels and model conditions of every source independently of the discovery solver.

Extract the new ZIP beside a directory containing the three pinned prerequisite ZIPs. Run <code>python -B -S replay.py PATH_TO_ARCHIVES --workers 3</code>. The checker rebuilds both trees from the seventeen edge bits and all face cycles in each of the 74,526 starting assignments. It checks every new positive definite matrix with exact integer elimination in both pivot orders. The 21,301 positive definite matrices have largest residual 27,939,238 against a common denominator of 10,000,000,000. The exact 114 excluded marks are in <code>excluded.json.gz</code>. Applying just those exclusions leaves 74,412 assignments on 516 layouts. The eight-step path leaves the canonical polar shape list, which now has four members. [Seventeen-edge verifier library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip) · [Signed-volume verifier library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-fixed-pentagon-corners.zip)
