# Six visible walls force every highest corner onto a terminal wall

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

Consider the canonical face tree of a hypothetical uniform seventeen-edge Gömböcedron whose eight nonroot walls have parents \((0,1,2,3,4,5,5,0)\). It splits at wall 5 into terminal walls 6 and 7. **If six walls show positive area from overhead, every highest vertex belongs to wall 6 or wall 7.** If five walls show, the same conclusion holds in 10,435 of the 13,742 marked configurations carrying this tree. Some of the census entries share the same layout. This theorem concerns vertices individually. It permits the endpoints of a highest edge to lie on different terminal walls. It does not increase the unconditional lower edge bound.

The four-visible-wall case has a stronger earlier conclusion: a single terminal wall contains the entire top. That proof also shows that, under any of the allowable menus, an exception requires \(A>577/200\), where \(A\) is the ratio of the centroid-to-top distance to the centroid-to-base distance. In every case \(A\le3\). The six-wall menu has labels 234567, and the five-wall menu has labels 34567. [Earlier deepest-wall result](highest-terminal-siblings.md) · [Overhead classification](overhead-facets.md)

## The two neighboring walls determine a single triangle

Suppose a highest vertex \(p\) avoids walls 6 and 7. Around the uniform volume centroid represent the solid by \(q_i\cdot x\le 1\), with the stable wall normal satisfying \(|q_0|=1\). The polar polygon of the walls at \(p\) contains the ray endpoint \(-q_0/A\). Every wall there belongs to \(\{1,2,3,4,5,8\}\). Its face tree is a path of length five with a one-step side branch. The hull obtained by omitting 5 has negative root-ray reach at most \(1/4\), whereas the ray endpoint has radius at least \(1/3\). Thus \(q_5\) is a corner of this polygon.

Cut off its triangular ear, namely the closed triangle on \(q_5\) and its immediate neighbors in the polar polygon. All other triangles in the resulting triangulation omit \(q_5\). None can contain \(-q_0/A\). Consequently the contact belongs to this one ear, also for a boundary or tied contact. Its two other labels must be a pair from \(\{1,2,3,4,8\}\). In the physical solid they are the walls across the two edges of wall 5 meeting at \(p\). This reduces all possible exceptions to ten triangles across the entire face-tree class.

## Why the contact must carry enough of wall 5

For a tilt \(\beta\), use a unit direction \(u\) tilted toward \(q_1\) from \(q_0\) by at most \(\beta\), stopping at \(q_1\)'s direction if reached first. Let \(C_i\) bound \(-u\cdot q_i/(u\cdot q_0)\). On the long arm, where depth is \(d\ge2\), one may take

\[
 C_i=\max\left(\cos^d(\pi/d),\;\frac{\max(0,\cos((\pi+\beta)/(d+1)))^{d+1}}{\cos\beta}\right).
\]

The first long child has bound zero. For the short arm use \(\cos^2((\pi-\beta)/2)/\cos\beta\). These follow by multiplying the cosine factors of the rooted ascent steps and final projection, with the two possibilities for the first tilt handled in the earlier proof. The checker rounds each bound outwards using rational Taylor series, at \(\beta=\pi/7,\pi/6,\pi/5,\pi/4\). [Two-arm geometry](sharp-two-arm-ray.md)

On an interval \([L,U]\) the contact weights satisfy \(U\sum r_iq_i=-q_0\), \(r_i\ge0\), \(\sum r_i=A/U\). Taking the chosen projection requires \(U\sum r_i C_i\ge1\). The same argument on the true opposition weights \(W_{0i}\), with \(\sum_i W_{0i}q_i=-q_0\), gives \(\sum W_{0i} C_i\ge1\). The true centroid cone masses \(b_i\) satisfy \(\sum b_iq_i=0\) and hence \(\sum_{i>0} b_i C_i\ge b_0\). The ray inequality remains valid after multiplication by each facet mass or a squared vector norm. Independently, the four published fixed probes \(s=q_0+tq_1\) put every other allowed ear label strictly on the near side of the opposite point. Thus \(U\,s\cdot q_5+s\cdot q_0\le0\). [Four rational separating probes](opposite-depth-five.md)

The remaining necessary equations use actual, shared wall centroids, opposition weights and the height moments of the true facets. For example, write \(m_i=q_0\cdot c_i\) at the area centroid \(c_i\) of a wall, and \(Y=q_0\cdot x\) for a uniform point on that wall. The nonnegative slack \(A+Y\) has second moment at most \(3(A+m_i)^2/2\). On a wall at the highest corner its variance is at least \((A+m_i)^2/8\). If the same wall also touches the base, both endpoints are attained and the triangular-section moment formula gives \(6E[Y^2]\ge9m_i^2+3(A-1)m_i+A^2-A+1\). The solver uses the *same* \(A\) across the wall moments. Its square and products with the means are represented by adding the coordinate \(A/3\) to the rank-one matrix of normalized wall-centroid evaluations. Summing the non-slack contact weights recovers \(A/U\), including when some ray weights vanish. Every actual geometry therefore supplies a feasible set of weighted positive semidefinite matrices before the necessary conditions are relaxed. [Shared face-centroid model](five-wall-tree-exclusion.md) · [Actual standing-height moments](six-two-highest-wall.md)

## What the certificates cover

All ten ears are impossible on the six-wall menu. Nine certificates cover the whole interval \([577/200,3]\) for their respective ears. Five contiguous certificates cover ear 135. On the five-wall menu the full range is excluded for ears 125, 158, 258, 358 and 458. The five other ears remain possible in this calculation. A direct traversal of the 13,742 marked layouts finds 8,705 off-base vertex placements on wall 5 outside both terminals before this new test. Six visible walls reduce the count to zero; five visible walls leave 3,586 such placements across 3,307 markings. The other 10,435 markings require terminal highest vertices regardless of roof menu. The remaining placements are possibilities under the restrictions, not examples of a Gömböcedron.

Extract the archive and run `python -B -S check_all_ears.py`. It authenticates the included earlier proof and the atlas inputs, replays both angular cutoffs, checks all interval endpoints, regenerates the 19 new certificates, and recomputes the incidence count. Their 4,636 matrices pass integer elimination in both pivot orders with zero rounding charge. [Standalone proof, coordinates-free atlas, and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-forked-six-roof-highest-vertices.zip)
