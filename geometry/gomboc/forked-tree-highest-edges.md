# Where the highest edge can lie on the forked face tree

Research directed by Taylor Bereiter. Mathematical development, exact computation and internal review by OpenAI Codex. December 3, 2026. External mathematical review is pending.

Stand a uniform seventeen-edge Gömböcedron on its unique resting face. Consider the canonical face tree whose nonroot walls have parents \((0,1,2,3,4,5,5,0)\). The long branch forks at wall 5, with terminal walls 6 and 7. **Every highest edge is contained in a single terminal wall.** If the highest point is a single corner outside both terminal walls, exactly five walls show from overhead. This covers all three possible roof menus, including edges whose endpoints might otherwise occupy different terminal walls. [Previous six-wall theorem](six-roof-terminal-vertices.md) · [Four visible walls](highest-terminal-siblings.md)

The five-visible-wall case also gives a restriction on the designated unstable corner. Across all 13,742 marked cases of this fork, **if the unstable corner is a highest point when the solid stands on its stable face, it lies on a terminal wall**. A marked case specifies a layout, a rooted tree of actual edges and a resting face in the fixed atlas. These conclusions constrain the geometry of a possible seventeen-edge example. Its existence remains open.

## The edge has only two supporting walls

Write each physical wall as \(q_i\cdot x\le1\) about the uniform volume centroid, and scale so \(|q_0|=1\) for the resting face. Let \(A=\max_{x\in P}(-q_0\cdot x)\). A previous theorem excludes a topmost face parallel to the base. The top is therefore one point or one edge. For a highest edge with supporting walls \(i,j\), the direction \(-q_0/A\) lies on the dual segment \([q_i,q_j]\). At every endpoint of that edge it also belongs to the dual face of the endpoint. These inclusions hold for the same physical geometry and height. [Exclusion of a parallel top face](no-parallel-resting-face.md)

Suppose the highest edge lies in neither terminal wall. The two available labels omit 6 and 7. Omitting 5 as well would leave only four long-branch steps and one short-branch step, whose convex hull reaches at most \(1/4\) of the root radius in the opposite direction. The uniform centroid gives \(1/A\ge1/3\). Thus the edge must have walls \(5,j\), with \(j\in\{1,2,3,4,8\}\). The sharper five-plus-one estimate puts every such edge in \(577/200<A\le3\). [Two-arm bound](sharp-two-arm-ray.md) · [Application to this tree](highest-terminal-siblings.md)

With six visible walls, every highest vertex is known to lie on 6 or 7. The endpoints of an exceptional edge would occupy different terminal walls. If both belonged to either one, convexity would put the entire edge in that wall. The two sibling labels can be exchanged without changing the tree or its six-wall roof menu. Choose the endpoint on wall 6 and use its true supporting equalities for walls \(5,j,6\). The coefficients representing \(-q_0/A\) need use only \(q_5,q_j\). This separates the two normals determining the opposite ray from the additional wall incident at the chosen endpoint. On the five-wall roof use an endpoint and impose equalities only for \(5,j\).

## Second moments on actual walls

Let \(c_i\) be the area centroid of wall \(i\), let \(b_i\) be the volume fraction of the pyramid from the physical centroid to that wall, and put \(U_i=4b_i\). Fix an extra wall direction \(h\). On each actual facet let \(Y=q_h\cdot x\) with uniform area measure, \(m_i=E_iY=q_h\cdot c_i\), and \(v_i=U_i E_i(Y^2)/9\). The centered solid has \(-3\le Y\le1\), so \(0\le v_i\le U_i\). The divergence theorem applied to \((q_h\cdot x)^2 e\), for an arbitrary fixed vector \(e\), gives

\[
\sum_i U_i E_i(Y^2) q_i=0.
\]

The volume integral of its divergence vanishes because the physical centroid is zero. On wall \(h\) the factor \(Y^2\) is exactly 1. The verifier introduces the two nonnegative Gram weights \(v_i\) and \(U_i-v_i\) for each of the eight other facets. It imposes this single vector identity across all the walls.

The scalar bounds include \(E_iY^2\ge m_i^2\), the pointwise inequality \((1-Y)(3+Y)\ge0\), and the planar Berwald upper bound \(E_i f^2\le3(E_i f)^2/2\) for either of the nonnegative affine functions \(f=1-Y,3+Y\). If wall \(i\) meets wall \(h\), a point of the former attains \(Y=1\). Then \(8E_i(1-Y)^2\ge9(1-m_i)^2\) by the planar lower moment bound. The actual nonnegative weights satisfy every added constraint. [Planar and spatial moment inequalities](support-pair-covariance.md)

## One tilted projection for all walls

Choose the test direction \(u\) by tilting from \(q_0\) toward \(q_1\) until reaching its direction or a fixed maximum tilt \(\beta\). Put \(T_i=(u\cdot q_i)/(u\cdot q_0)\). Then \(T_0=1\) and \(T_1\ge q_0\cdot q_1\), since the tilt adds a nonnegative horizontal contribution. On every other label, the previously verified two-arm angular bounds give \(T_i\ge-C_i(\beta)\). The nine area-centroid opposition rows simultaneously satisfy \(\sum_i W_{hi}q_i=-q_h\). Projecting that equality gives

\[
\sum_{i\ge2,\ i\ne h}C_i W_{hi}
\ \ge\ W_{h0}+W_{h1}(q_0\cdot q_1)+T_h,
\qquad W_{hh}=0.
\]

Use the lower bound for \(T_h\) on its right. The same reasoning applies to the true normal balance \(\sum U_iq_i=0\) and to the representation of the opposite ray, including after multiplying by any facet mass. All rows use the same geometry. Four rationally bounded tilts and the earlier fixed probes are included. [Angular bounds](sharp-two-arm-ray.md) · [Opposition rows](nine-face-pyramid-masses.md)

## How to check the marked cases

At a highest vertex outside both terminals the dual polygon must contain wall 5. A triangle omitting 5 cannot reach the opposite ray. A triangulation can therefore rule out the vertex if all its triangles through 5 have been excluded at the given height. In cyclic order around the vertex, starting at 5, the fan of triangles at 5 consists of a subsequence joining its first neighbor to its last. The checker tests for such a subsequence using the excluded triangles. The intervening pieces omit 5.

For a highest edge in walls \(5,j\), the ray belongs to their segment and thus belongs to every triangle \(5,j,k\) with an additional true wall \(k\) incident to either endpoint. The weight on \(k\) can be zero. A single excluded triangle therefore rules out the entire edge in its proven height interval. The checker applies all of these restrictions at one common height, partitioning the range at every certificate endpoint. Every certificate uses closed intervals. Treating each open interval using its closed endpoints safely includes ties.

In the 13,742-mark atlas, 831 placements put the designated unstable root off the resting face on wall 5 outside both terminals. Its two neighboring walls on facet 5 give only triangles 158 (one placement), 258 (three), 358 (sixteen) and 458 (811). All four are impossible for every allowable roof. Thus a highest unstable root must be on 6 or 7. Five visible walls leave 2,689 candidate highest corners outside both terminals in 2,484 markings. For the other 11,258 markings, a single terminal wall must contain the entire highest set in every roof menu. No entire marked case is eliminated by these restrictions alone.

Extract the companion into a new directory and run `python -B -S check_fork_top_edges.py`. The checker authenticates and replays the bundled predecessor, reconstructs the new necessary equations, checks the moment formulas on three uniform solids, and enumerates the marked features from the original atlas. All 5,060 new positive matrix tests pass in both pivot orders with zero rounding charge. The certificates consist of fourteen edge proofs and six triangle proofs, with subdivisions of the height range where needed. The model search uses floating-point optimization. Replay needs only the Python standard library. [Companion archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-forked-tree-highest-edges.zip)
