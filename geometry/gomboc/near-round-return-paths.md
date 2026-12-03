# How soon a highest corner can return to the resting face

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. Research preprint, December 3, 2026, awaiting external mathematical review.

Stand a homogeneous seventeen-edge polyhedron on its sole stable face, and suppose it also has a sole unstable corner in the nondegenerate class. Normalize its centered inradius to one. Let $K$ be its centered circumradius. A **return wall** is a wall whose polar vertex has an uphill comparison to the stable polar vertex. This includes both children of the root in the two small-radius face trees.

**If a highest vertex belongs to a return wall and any uphill path from it reaches the resting face within three steps, then**
$$
K>\frac{315-8\sqrt{1391}}3>5.54.
$$
The uphill path and its endpoint on the resting face may leave the return wall. Throughout $K\le5.5$, the first two steps of every such path still end above the volume centroid. The third endpoint remains more than 0.11 inradii from the resting plane.

On the frozen 55,922-assignment census, the published nine-face radius theorem already excludes the six-plus-two shape at $K\le5.5$. The two eligible shapes occur on 39,694 assignments. The return test on the physical body and its polar excludes 5,763 of these. **At most 33,931 assignments on 508 layouts remain at $K\le5.5$.** With identical top candidates and opposite-extent bounds, the older return inequality would exclude 5,511. The improvement is 252 complete marked assignments on 179 layouts in this radius range. The unrestricted census and the minimum edge count are unaffected.

## Reflection and the endpoint inequality

Put the original center at zero. The resting plane has equation $u\cdot x=1$, where $|u|=1$. Let $v$ be a highest vertex, set $u\cdot v=-A$, and let $v=x_0,\ldots,x_d=y$ be a path with $x_i\cdot(x_{i+1}-x_i)\ge0$. For a return wall $q\cdot x=1$ through $v$, put $f=q/|q|^2$ and $t=u\cdot f$. Then $t\ge1$ by the return comparison $q\cdot(u-q)\ge0$.

The orthogonal half-turn $Lx=2f(q\cdot x)-x$ preserves norms and all path comparisons. It gives
$$
u\cdot Lv=A+2t,\qquad
u\cdot Ly=2t(q\cdot y)-u\cdot y.
$$
The support inequality $q\cdot y\le1$ holds everywhere in the solid. In particular $u\cdot Ly\le2t-1$ for **every** ancestor on the resting face. This is where membership of the ancestor in the return wall becomes unnecessary.

For a unit test vector and any such path, write $\theta$ for the angle from its final point $Ly$ to the test axis $u$. If $u\cdot Lv>0$, the cosine of the angle from $Lv$ to $u$ is positive. At each of the $d$ uphill steps the ratio of consecutive radii is bounded by the cosine of its turn angle when traveling backwards. Multiplying these $d$ factors by the test-angle cosine and applying concavity of $\log\cos$ gives
$$
u\cdot Lv\le |y|\cos^{d+1}\!\left(\frac{\theta}{d+1}\right).
$$
The $d+1$ angles on the right-hand side of the product have sum at least $\theta$ by the spherical triangle inequality.

Write $F(z)=\cos^{d+1}(\arccos(z)/(d+1))$. It is increasing on $[-1,1]$. On $0\le z<1$, putting $\alpha=\arccos(z)/(d+1)$ gives $F'(z)=\cos^d(\alpha)\sin(\alpha)/\sin((d+1)\alpha)\le1$. Thus $F(z)\ge z$ and $\rho F(b/\rho)$ is increasing in $\rho\ge b$ for fixed $b\ge0$. If only $u\cdot Ly\le b$ and $|y|\le K$ are known, for $0\le b\le K$ the same bound $KF(b/K)$ follows: when $|y|<b$, use $u\cdot Lv\le |y|<b$. The function $KF(b/K)$ grows by at most the increment in $b$.

For an ancestor on the table take $b=2t-1$. Since $A+2t\le K$ and $t\ge1$, one has $0<b<K$. Subtracting the increase $2(t-1)$ from the bound at $b$ proves
$$
A+2\le K\cos^{d+1}\!\left(\frac{\arccos(1/K)}{d+1}\right).
$$
Without a return wall the direct test axis $-u$ gives $A\le K\cos^{d+1}(\arccos(-1/K)/(d+1))$. Here $\rho F(-1/\rho)$ increases with $\rho$ since $F>0$ and $F'\ge0$. Both bounds permit replacing $d$ by a larger count by inserting zero turns. The earlier cofacial bound was $K\ge 2+A+(A+1)/d$. [Earlier reflected-path result](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/reflected-uphill-paths.md)

At $d=3$ the right side of the reflected inequality is $(\sqrt K+\sqrt{(K+1)/2})^2/4$. The standing-height theorem gives $A>7/3$. Since the last expression increases with $K$, solving its equality with $13/3$ gives the stated lower bound. [Standing-height theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/stable-face-support-width.md)

## Height of each ancestor, including its distance from the return wall

Write $J(y)=u\cdot y+2(1-q\cdot y)$. When $K\le11/2$, the first, second and third ancestors of a highest vertex on a return wall satisfy, respectively,
$$
J(x_1)<-7/6,\qquad J(x_2)<-9/100,\qquad J(x_3)<89/100.
$$
This implies each height statement above because $1-q\cdot y\ge0$. To verify a proposed upper bound $c$, suppose $J(y)\ge c$. Then $u\cdot Ly\le 2t-c$ since $t\ge1$. For all three listed values, $0\le2t-c<K$ follows from $K\ge A+2t$ and $c>-A$. The same monotonicity argument gives $A+2\le (11/2)F((2-c)/(11/2))$. For $d=1,c=-7/6$ the right side equals $13/3$. For the other two choices it is strictly smaller, as checked using the Chebyshev polynomial. All violate $A>7/3$.

## Binding both tests

The normalized argument also applies to the polar $Q$ about the physical volume centroid. Its stable face corresponds to the physical unstable corner, and it has the same centered ratio $K$. Its origin satisfies $-Q/3\subseteq Q$ by physical centroid asymmetry; homogeneity of the polar is unnecessary. Each possible highest polar vertex corresponds to a physical face missing the unstable root $a$. That face must contain the negative root ray at $-a/B$, where $B$ is the polar standing extent. Take the maximum physical tree depth present on that face in each root branch. The published two-arm angular bound for the two greatest branch depths gives a certified floor on $B$ for this particular face. A floor greater than three rules out the candidate. For maximum depth at most two, every corner projects at most $|a|/8$ onto the negative unit root direction, also ruling out the contact. [Two-arm opposite extent and checker](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/double-width-at-seventeen.md)

On the physical side the seven-plus-one tree permits terminal-wall corners, together with its individually listed off-terminal exceptions. The depth-five fork has all its highest points on a terminal wall. Every test checks all qualifying corner labels, including the endpoints of tied highest edges. On the polar side the code checks every physical face that can still contain the opposite contact. An assignment is excluded if either complete list fails the return test. [Fork highest set](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/fork-entire-highest-set.md) · [Seven-arm contact and parent](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/seven-arm-terminal-parent.md) · [Small-radius face trees](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/width-41-over-8.md)

| At $K\le5.5$, after the two-tree screen | Physical test | Polar test | Distinct combined exclusions |
|---|---:|---:|---:|
| Earlier cofacial return inequality | 5,260 | 349 | 5,511 |
| New return inequality | 5,487 | 375 | 5,763 |

Extract the archive and run `python -B -S check.py`. Two graph reconstructions independently recover the exact physical and polar exclusion sets. The numerical inequalities are verified by rational cosine bounds and by a separate Chebyshev bisection. The pinned nine-face radius proof is bundled; its earlier, larger replay can be run separately. The resulting delta and remaining assignments appear in `near-round-assignments.json.gz`. Its three lists apply only at $K\le5.5$. The 622-site contact list is the input from the fourth-corner proof, archive SHA-256 b69faf2fdcf231ea81b37103817ad803fa2b832a31ec601a8b5d4b8d12f6451a. As an additional control the replay also accepts the larger published list of 742 earlier sites. That gives 5,508 earlier exclusions and 5,760 new exclusions, with the same increment of 252.

[Download the exact replay and marked-assignment lists](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-near-round-return-paths.zip)
