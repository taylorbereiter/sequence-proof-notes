# Where the fourth corner of wall 5 can lie

Research directed by Taylor Bereiter. Mathematical development, computation and internal verification by OpenAI Codex. Research preprint awaiting external mathematical review.

In a hypothetical nondegenerate homogeneous 17-edge Gömböcedron, stand the solid on its unique stable face and consider its canonical seven-plus-one face tree. The labels along its long arm run from the stable face 0 through wall 7. Suppose a highest corner \(P\) is outside walls 6 and 7. The previously verified atlas then gives the physical chain \(X\to P\to Y\) on face 5, where the three walls incident to \(X\) are 3, 4 and 5, exactly walls 2, 3 and 5 meet at \(P\), and \(Y\) lies on walls 2, 5 and 6.

**If wall 5 is a quadrilateral, its fourth corner is outside the standing face.** The theorem excludes 56 choices of highest corner on 22 layouts. At the 57,063-assignment checkpoint, 678 off-terminal positions were still possible. The new result leaves 622. It does not by itself eliminate an entire assignment.

At the subsequent census of 56,518 assignments, 613 of the 622 remaining locations have a surviving assignment. To reproduce the intersection, retain a row of `remaining-sites.json.gz` exactly when its first four entries (layout, physical tree mask, unstable vertex and stable face) are present in the newer census. Its `remaining.json.gz` stores the surviving stable faces as a bit mask. [Updated census and encoding](shared-parent-choices.md) · [Complete quadrilateral proof and site lists](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seven-arm-fourth-corner.zip)

## The area centroid at a quadrilateral ridge

The corners of wall 5 are \(X,P,Y,B\) in order. Its sides \(BX\) and \(YB\) abut walls 4 and 6, respectively. This follows from the true facet adjacencies 4/5 and 5/6, the trihedral vertex \(X\), and the other side \(PY\) leaving \(Y\). The binding reconstruction checks each cyclic order and both adjacencies.

Let \(C\) be its uniform area centroid. Then \(D=X+P+Y+B-3C\) is the intersection of its diagonals. Indeed, subdividing at \(XY\) shows that \(3C-X-Y\) is a convex combination of \(P\) and \(B\), by the triangle centroid formula. Therefore \(D\) belongs to \(PB\). The other diagonal triangulation proves \(D\in XY\).

The canonical face assignment locates the nearest point \(Z\) of wall 5 on \(BX\), and the nearest point \(W\) of wall 6 on \(YB\). Endpoints are allowed. In particular both points belong to wall 5. The variational inequality for projection onto a convex set gives \(Z\cdot(T-Z)\ge0\) for every \(T\) on wall 5. Planar centroid asymmetry puts \((3C-T)/2\) on the same wall, so also \(Z\cdot(3C-T-2Z)\ge0\). The point \(W\) obeys the projection inequalities at both \(Y\) and \(B\). These inequalities use the true volume centroid as origin.

The certificate couples all these relations to the previously verified apex-pyramid and face-centroid constraints. Every Gram matrix is made from actual wall normals and physical points. Splitting a positive matrix of weight \(4b_5\) with a segment's barycentric coefficient and its complement encodes the segment relation after dotting it with each common vector. The two diagonal representations use the same \(D\) and the same area centroid. Here \(b_5\) is the true origin-to-wall pyramid volume fraction and \(4b_5\le1\). Imposing \(B\) on the stable face gives a contradiction throughout the closed interval \(29/10\le A\le3\); earlier results cover the other heights. There are 326 exact positive definite matrices with zero rounding charge.

## A polar inequality along the same ridge

Write \(q_i\cdot v=1\) for the true face planes. Let \(E\) and \(F\) be the perpendicular projections of zero onto the lines through \(q_5,q_2\) and \(q_5,q_3\), respectively. Both lie strictly inside the corresponding segments. In fact \(q_5\) is shorter than \(q_2\) and \(q_3\); an additional weak uphill arrow from 5 to 2 or 3 would create a loop containing a vertex at depth at most three, excluded by the earlier nine-face short-cycle theorem. [Nine-face short cycles](nine-face-short-cycles.md)

The perpendicular foot on the physical line \(PY\) is \(E/|E|^2\). This point belongs to the intersection of the two supporting planes and is perpendicular to their common line. By \(P\cdot(Y-P)\ge0\), it lies on the extension from \(Y\) through \(P\), possibly at \(P\). As \(q_3\cdot P=1>q_3\cdot Y\), this gives \(E\cdot q_3\ge |E|^2\). Also \(E\cdot q_5=|E|^2\); thus \(E\cdot F\ge|E|^2\). The projections are distinct because the supporting polar triangle \(235\) is genuine, and both projections are interior to different edges. Consequently

\[
 |F|^2-|E|^2\ \ge\ |F-E|^2>0.
\]

In particular at \(q_5\) the normalized inward radial slope toward \(q_2\) is strictly larger than toward \(q_3\), and the triangle angle between these directions is acute. To see the angle claim, write \(d_j=q_j-q_5\), \(a=-q_5\cdot d_2>0\) and \(b=-q_5\cdot d_3>0\). Substituting \(E=q_5+a d_2/|d_2|^2\) in \(E\cdot(q_3-q_5)\ge0\) gives \(a\,d_2\cdot d_3\ge b|d_2|^2\). Finally, the opposite contact \(-q_0/A\) lies in triangle \(235\). The same half-plane inequality on its three corners implies \(-q_0\cdot E\ge A|E|^2\). These gradient inequalities are separate analytic consequences; the count of 56 uses only the quadrilateral certificate.

## Exact replay and scope

Extract the archive and run `python -B -S replay.py`. The verifier replays the parent, recalculates the new matrix sums in two pivot orders, checks 81 exact rational quadrilaterals and a three-dimensional gradient example, and reconstructs the site lists from the original faces. The nine-face short-cycle theorem used by the separate gradient observation concerns loops after forgetting arrow directions. The quadrilateral exclusion uses the physical nearest points and the centroid.

The earlier parent had 742 off-terminal sites, including 208 with a quadrilateral wall 5. The current ledger has 678 off-terminal sites, including 192 with a quadrilateral wall 5. The same 56 sites meet the fourth-corner hypothesis in both ledgers. Every affected assignment has at least one corner on wall 6 or 7 outside the standing face, which falls outside this exclusion. The list of newly excluded complete assignments is empty. These surviving labels indicate geometric possibilities under the tested conditions. Their realizability remains open.

`excluded-sites.json.gz` and `remaining-sites.json.gz` give layout, physical tree mask, unstable vertex, stable face and highest vertex in the atlas's physical labeling. `terminal-alternatives.json.gz` gives the first four labels followed by all terminal vertices outside the standing face. `excluded-complete-marks.json.gz` contains the exact empty list. The input is the frozen 57,063-assignment ledger, SHA-256 `e1f359edb8049be51bde57498cf78fda144353fb729b9bc883db663163e5122d`. The included seven-arm terminal-parent prerequisite has SHA-256 `eae79d86347d936484e07d0647d4393a6ca30de1cb6c6dc1a618a199caf79b56`.
