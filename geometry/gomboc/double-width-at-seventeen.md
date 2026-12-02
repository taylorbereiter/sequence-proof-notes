# A seventeen-edge Gömböcedron must extend more than twice as far on one side

Research directed by Taylor Bereiter. Mathematical development and exact checks by OpenAI Codex. December 3, 2026. Research note awaiting external review.

Suppose a convex polyhedron of uniform density has seventeen edges and the two nondegenerate balance positions required by the Gömböc prize. In some direction, the distances from its volume centroid to the two parallel supporting planes have ratio at least
\[
                       \sec^7(\pi/7)=2.075064056\ldots>83/40.
\]
Thus if every pair of opposite supporting planes is within a factor **2.075** about the center of mass, the solid needs **at least eighteen edges**. These ratios survive every invertible affine deformation. The previously published unrestricted seventeen-edge threshold was 1.933. The minimum edge count without a shape restriction remains open. [Earlier asymmetry bound](centered-asymmetry.md) · [Exclusion below seventeen](seventeen-edges.pdf) · [Exact recount](check_double_width.py)

## How far the solid extends opposite a chosen face or corner

Write the solid about its centroid as \(P=\{x:q_j\cdot x\le1\}\), with corners \(x_i\). Its polar \(Q=\operatorname{conv}\{q_j\}\) has the same centered asymmetry
\[
        s(P)=s(Q)=\max_{i,j}(-q_j\cdot x_i).
\]
Indeed, this maximum is the smallest \(s\) such that \(-P\subseteq sP\), and the inequalities from every reflected corner are sufficient. The maximum is also the largest ratio of opposite support distances, attained in a true facet-normal direction of \(P\).

For any corner \(p\) of either \(P\) or \(Q\), write its opposite radial boundary point as \(-kp\), \(k>0\). Then \(\max_j(-q_j\cdot p)=1/k\) for a physical corner, and \(\max_i(-p\cdot x_i)=1/k\) for a polar corner. When a corner tree or a face tree is rooted at \(p\), every arrow from a child \(x\) to a parent \(v\) has \(x\cdot(v-x)\ge0\). The [sharp two-arm bound](sharp-two-arm-ray.md) applies to the entire hull when the longest root branch has depth \(m\) and all other root branches have depth at most \(n\). It gives \(k\le C_{m,n}\) even with branching beneath the root children. For a single root branch of depth \(m\), the proof using the tilt up to \(\pi/m\) gives \(k\le\cos^m(\pi/m)\).

For long-branch depth seven and other depth at most one, \(C_{7,1}=\cos^7(\pi/7)\). To see this directly in the two-arm formula, at the right endpoint \(b=\pi/7\) the long-arm support is \(\cos^8(\pi/7)>81/256\), while the short-arm support is \(\cos^2(3\pi/7)<1/4\). Hence there is no crossing. For long depth six and other depth at most two, the same test gives \(C_{6,2}=\cos^6(\pi/6)=27/64\). At \(b=\pi/6\) the short-arm support is \(\cos^3(5\pi/18)<(\sqrt{2}/2)^3\), while \((\sqrt{3}/2)^7>(\sqrt{2}/2)^3\). A still shorter side branch can only make the hull smaller.

There is an even simpler estimate when every vertex of a rooted tree has depth at most six, with any branching. For any such vertex, test projection on \(-p/|p|\). Pad to six turns, and multiply their cosine factors and the cosine of the last angle to the test axis whenever the endpoint's projection is positive. These seven angles total at least \(\pi\). Concavity of \(\log\cos\) bounds the normalized projection by \(\cos^7(\pi/7)\). It bounds the opposite radial point in the hull as well.

## Why one of the two roots always works

In the verified seventeen-edge classification any candidate has ten corners and nine faces. Its compatible trees appear among 74,694 marked assignments on 519 layouts. The possibilities below refer to the depths of the branches from the indicated root. These counts treat each assignment once. [Tree-pair census and arithmetic prerequisites](peak-path-and-pentagon-census.md)

| Branch depths from the resting face | Assignments | Source of the width bound |
|---|---:|---|
| Seven and one | 29,642 | Resting-face opposite extent is at least \(\sec^7(\pi/7)\) |
| Six and one | 26,468 | Resting-face opposite extent is at least \(64/27\) |
| Six and two | 18,468 | Resting-face opposite extent is at least \(64/27\) |
| One eight-step branch | 76 | Corner tree has branch depths six and three |
| One eight-step branch | 40 | Corner tree has branch depths five and four |

In the final two rows every corner has depth at most six from the unstable corner. The elementary projection estimate supplies the same global bound there. In the middle two rows the support ratio already reaches \(64/27\), about 2.370, in the direction perpendicular to the resting face.

There is a further local test for the seven-and-one face tree. Number the faces along its long branch from 1 through 7. If a physical corner farthest from the resting plane is incident to neither face 6 nor face 7, the polar face representing that corner lies in the five-and-one prefix. Its opposite contact \(-kq_0\) lies on that face, so the ratio of the opposite support distance to the resting-plane distance is at least \(\sec^5(\pi/5)>2.88\). At \(b=\pi/5\), the long support \(\cos^6(\pi/5)\) exceeds the one-step support \(\cos^2(2\pi/5)\), giving the stated prefix limit. If just face 7 is absent, the corresponding ratio is at least \(64/27\). Both conclusions apply in case of tied farthest corners. [Identification of physical farthest corners with polar contacts](dominant-face-path.md)

The standard-library checker independently reconstructs the trees for every assignment from the physical edge mask and its complementary face edges. It checks the complete aggregate against all 112 stored tree pairs, and certifies the strict decimal bound with rational trigonometric intervals. Its optional <code>extent(m,n)</code> function provides conservative rational bounds for other branch depths. Run it with the [frozen census ZIP](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-path-joint-census.zip) as its argument.

    python -B -S check_double_width.py gomboc-peak-path-joint-census.zip
