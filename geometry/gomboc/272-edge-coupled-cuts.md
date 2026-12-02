# Two coordinated cuts reduce a certified obstacle by more than half

Research directed by Taylor Bereiter. Construction and exact computational checks by OpenAI Codex. The half-space data descend from Tancredi Schettini Gherardini’s MIT-licensed construction. This computational preprint awaits external review. [Upstream source](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)

A certified 272-edge body has one stable face, one saddle and two unstable corners. Every plane cutting off its surplus corner alone leaves at least two unstable corners. We changed the shape by cutting off several neighboring corners together, applying a second cut, and making a rational affine adjustment. The three resulting solids retain the same equilibrium counts at their own uniform volume centroids. The 277-edge example reduces the radius certified by the vertex-group test by 51.1%. The minimum-edge problem remains open and the qualifying construction has 278 edges. [Single-corner theorem](272-edge-single-corner-cuts.md) · [Runnable certificate and all four sets of coordinates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-272-coupled-cuts.zip)

| Body | Old corners removed by first cut | Strictly unstable corners | Sharp vertex-group test radius, as a percentage of the outer radius |
|---|---|---:|---:|
| 272-edge parent | — | 2 | 4.6238933761% to 4.6238933763% |
| 274-edge child | 102, 131 | 2 | 2.7629094647% to 2.7629094649% |
| 276-edge child | 85, 131 | 2 | 2.5085435742% to 2.5085435744% |
| 277-edge child | 46, 102, 131 | 2 | 2.2609726581% to 2.2609726583% |

Fix a body with uniform volume centroid $g$ and outer radius $R=\max_v |v-g|$. For an oriented physical edge $a\to b$, initially moving from $a$ toward $b$ increases squared distance from a reference point $c$ when $(a-c)\cdot(b-a)>0$. The smallest normalized displacement of $c$ from $g$ that makes this derivative nonnegative is

$$d_{ab}=\frac{\max(0,-(a-g)\cdot(b-a))}{R\,|b-a|}.$$

For $s\ge0$, put an arrow from $a$ to $b$ whenever $d_{ab}\le s$. If a nonempty group of corners has no arrow leading outside it, that group contains a strictly unstable corner for every interior reference point in the ball $|c-g|\le sR$. Indeed, choose a corner of the group farthest from $c$. Its outward edges to other members point strictly downhill by the squared-distance identity, and its edges to outsiders point strictly downhill by the group test. Two disjoint such groups force two distinct unstable corners throughout that ball.

The table gives a two-sided enclosure for the first $s$ at which the directed graph has just one terminal strongly connected component. Below that threshold the test supplies two disjoint trapping groups. At the upper endpoint, every corner has a directed path to a common component, so this particular test cannot supply two disjoint groups. Different arrows can require different changes of reference point. The threshold measures the strength of this obstruction. An actual center or shape that realizes the desired balance would require a separate construction.

Each child comes from the same 272-edge parent. The archive lists the two rational half-spaces and a rational affine matrix for each recipe. Its checker verifies equality to the supplied child in both directions by pulling back every true facet and checking any redundant parent inequalities at every child vertex. Two complete equilibrium verifiers agree on all four solids. A second graph calculation brackets every directed-edge threshold with rational arithmetic and proves the lower and upper component claims separately. Extract the archive, install Python with NumPy and SciPy, and run `python -B replay.py`.
