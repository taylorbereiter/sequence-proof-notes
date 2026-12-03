# Arbitrarily large axial stretches of a two-corner family

Research directed by Taylor Bereiter. Mathematical development and exact internal verification by OpenAI Codex, 3 December 2026. The coordinates descend from Tancredi Schettini Gherardini's polyhedral construction. External mathematical review is pending.

**Theorem.** Begin with the specified uniform 274-edge solid. Independently move its degree-15 and degree-13 corners anywhere in their common twelve-sided face plane, keeping the other 148 corners fixed and preserving the original face incidences. Choose any one of the three given Cartesian axes and apply any strictly positive stretch factor along that axis. Every resulting solid has at least two strictly stable faces or at least two strictly unstable corners. Thus none qualifies as a mono-monostatic polyhedron. The moving center is the actual uniform volume centroid in every case.

This theorem permits arbitrarily severe elongation or flattening along each of the three named directions. The limit cases of zero thickness and infinite extent are excluded from the physical family. Subsequent rigid motion and uniform rescaling preserve the conclusion. The nine-parameter near-isometry theorem in the bundled predecessor also permits shears and rotations of the distortion axes within its stated singular-value bound. Unrestricted simultaneous distortions at general corner placements are open. Three specific placements have separate complete affine exclusions.

## Compactifying the stretch

For stretch factor \(s>0\) set \(u=1/(1+s^2)\), so \(0<u<1\). Up to positive scale, the physical metric has diagonal entry \(1-u\) along the selected axis and \(u\) along the other two. Its inverse has diagonal entry \(u\) along the selected axis and \(1-u\) along the other two. Write these representative matrices as \(M,N\). Every entry of each matrix is affine in \(u\). The predecessor handles the closed interval \([39/80,41/80]\) since its singular-value threshold is \(\sqrt{41/39}\).

For a fixed face and one of its oriented edges, let \(n\) be the outward normal, \(e\) the edge vector, \(x\) its starting point, and \(g\) the uniform centroid before stretching. The sign deciding whether the perpendicular foot belongs strictly inside the edge in the transformed metric is the sign of

\[
(n^T N n)(e\times n)\cdot(x-g)-[(e\times n)^T N n]\,n\cdot(x-g).
\]

All signs positive on a fixed face certify a strict stable position. At a fixed corner \(v\) whose neighbors are also fixed, the test of each neighboring corner \(w\) is \((v-g)^TM(v-w)>0\). Positivity for all neighbors certifies strict instability since the incident edge rays generate the corner's tangent cone. We use fixed walls and fixed corners only. Either two faces or two corners of the same type suffice.

## Exact coverage

The enclosed predecessor verifies the two planar movement enclosures, their four-dimensional product, and a signed-tetrahedron formula for six times the volume and its first moment. Bisecting the product once in its first parameter gives two boxes covering every admissible placement. In each box the proof encloses the positive mass factor and the three mass-weighted changes of centroid from the original. After multiplication by the mass factor, both displayed tests are linear in these four enclosed quantities for fixed \(u\), and affine in \(u\) for fixed quantities. Lower bounds at the two ends of a metric interval therefore bound its whole interior.

Two calculations verify coverage outside the central interval. One sorts all the rational breakpoints of sufficient edge tests. The second computes the forms separately, checks their values on all 16 corners of the mass and first-moment enclosure, and subdivides each metric line into rational subintervals. The second calculation permits equality only at the nonphysical ends 0 and 1 when the other end is strictly positive. Both retain strict signs for all physical parameters. The result changes neither endpoint of the open prize problem's edge bounds.

Extract and run `python -B -S check.py` with Python 3.10 or later. Only the standard library is needed. [Proof and independent replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-high-valence-axial-stretches.zip)
