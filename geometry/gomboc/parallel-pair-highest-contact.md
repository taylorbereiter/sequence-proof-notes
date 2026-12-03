# Where a 17-edge solid with two parallel face pairs can reach its greatest height

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex. December 4, 2026. External mathematical review is pending.

**Subsequent result.** Bounds on how a uniform solid distributes its mass between each pair of parallel walls exclude all 303 assignments described here under the two-pair hypothesis. [Proof that at most one pair can be parallel](at-most-one-parallel-pair.md)

**A qualifying 17-edge solid with two pairs of parallel faces must occur among 303 marked assignments on 117 layouts.** The previous test had left 372 assignments on 137 layouts. The unrestricted 17-edge census still contains 54,780 assignments on 506 layouts. A marked assignment specifies a layout, a choice of uphill edges and the candidate resting face and unstable corner. Distinct assignments can describe the same layout. Existence within this list remains open. [Previous two-pair census](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/parallel-pair-common-axis.md) · [Unrestricted census](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layouts-165-and-362.md)

## Locating the highest corner

Put the solid on its stable face and use its uniform volume centroid as origin. Write the support planes as $q_i\cdot x=1$ and normalize $\|q_0\|=1$ on the resting face. At a highest corner $x$ put $A=-q_0\cdot x$. The facet of the polar corresponding to $x$ contains the point $-q_0/A$. The previous height theorem puts every such corner on wall 6. In the polar, triangulate its contact polygon as a fan from label 6. At least one closed triangle covers the point, including when it lies on a diagonal. The previous table has 23 permitted triples. Keeping triples containing 6 and omitting co-incident opposite walls gives 17 candidates. The following argument leaves 346, 356, 456, 468, 568. A triple names three canonical face labels. The exclusion applies to a triangle covering this particular point. Other triangles can still occur on the boundary of the polar. [Height theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/entire-top-on-wall-six.md) · [Original contact model](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/six-two-highest-wall.md)

## Coupling the face centroids

The two pairs are $q_2=-s q_8$ and $q_4=-t q_7$ with $11/9<s<19/9$ and $1/3\le t<1$. For a pair $q_a=-r q_b$ use a containing closed interval $[l,h]$. The Gram matrix $G$ on the normals and the scaled highest point $2x/41$ admits positive semidefinite copies $P=G/(1+r)$ and $Q=rG/(1+r)$. They satisfy $P+Q=G$ and $P_{aj}+Q_{bj}=0$. The paired normals also give $G_{aa}+(l+h)G_{ab}+lhG_{bb}\le0$ by expanding $(r-l)(r-h)G_{bb}\le0$. This inequality holds in each nonnegatively weighted physical copy. On a contact wall $q_b\cdot x=1$ forces $q_a\cdot x=-r$, and contact on wall $a$ instead gives $q_b\cdot x=-1/r$. Known signs of scalar products supply the corresponding one-sided interval bounds. [Parallel-face theorem and interval derivation](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/parallel-face-pairs.md)

For each face $i$, use its actual area centroid $c_i$ and pyramid-volume fraction $b_i$. Set $U_i=4b_i$ and $w_{hi}=(27/40)U_i(1-q_h\cdot c_i)$, including $w_{ii}=0$. Direct substitution gives

$$40(w_{ai}+r w_{bi})=27 U_i(1+r).$$

Multiplication by $G_{bj}$ replaces $rG_{bj}$ with $-G_{aj}$. The result is linear in the Gram matrices weighted by $w_{ai},w_{bi},U_i$. It holds also when column $j$ is the scaled centroid $2c_i/41$, because those three blocks then refer to the same face. In the separate scalar moment block for face $i$, the entries $q_a\cdot c_i/3$ and $q_b\cdot c_i/3$ have exactly the same proportionality. The interval quadratic therefore holds for their products as well. On either face of the pair the counterpart's evaluation can further be bounded by $[-h,-l]$ or $[-1/l,-1/h]$ before scaling. The checker adds these conditions to the published contact model separately for each triangle and for both pairs.

## Verification and the remaining assignments

15 exact certificates rule out 12 of the 17 triangle types. A proof can cover a whole ratio rectangle at once or all four closed rectangles formed by bisecting the two ratio intervals. A partial cover contributes no exclusion. For each previously admitted axial sign pattern, the census visits each possible highest corner. Every triangulation of its incident polar polygon must contain a permitted triangle whose three axial signs can contain the sign of $-q_0$. The checker implements this test twice, by recursive subdivision and by enumerating triangulations through removal of polygon ears. The resulting assignment list is included in the archive.

Extract the archive and run `python -I -B -S contact_replay.py --full`. Standard Python suffices. The checker authenticates and reruns the preceding common-axis calculation, regenerates the new inequalities and checks 3,720 integer matrices in each of two pivot orders. The SHA-256 of the uncompressed, sorted assignment list is `093dfc12507f76fba3c17b43dbb6a0d474d8138e5137042d394f18acaaf6759d`. [Download the exact checker, certificates and surviving assignments](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-parallel-pair-highest-contact.zip)

The archive has 34,821,799 bytes and SHA-256 `5b3329490eb55b7ba8c75c3be0afb8dfc58375968dc1dcfa2e72f169caf4cb0f`.
