# How much can a polyhedron grow when one wall is removed?

Research directed by Taylor Bereiter. Proof developed with OpenAI Codex. December 2, 2026. Preprint awaiting external review.

Let $P$ be a bounded three-dimensional convex polyhedron of uniform density, with its volume centroid at zero and volume $V$. Write its irredundant walls as $q_i\cdot x\le1$. A facet $F$ of area $A$ at distance $h=1/|q_F|$ from zero has **face-pyramid mass** $b=Ah/(3V)$, the fraction of the volume between the origin and that facet. Write $D$ for the intersection of the remaining halfspaces after deleting its wall. These masses are normalized facet cone volumes. Xiong's work includes related centroid calculations for the two bases of a frustum. [Xiong, Section 3](https://doi.org/10.1016/j.aim.2010.05.016)

**An unbounded deletion requires $b\ge1/6$.** Equality for an unbounded deletion forces $P$ to be a prism, possibly oblique. A homogeneous prism has at least two strictly stable faces. Thus every wall with $b\le1/6$ in a homogeneous body with one strictly stable face has a bounded deletion. More generally, among the facets of any polyhedron with at least seven facets, at most five individual deletions are unbounded: all the facet masses are positive and sum to one. In particular every nine-face body admits at least four bounded wall deletions. [Prism theorem](prisms.pdf)

To prove the threshold, take a recession direction $d$ of $D$. All retained normals satisfy $q_i\cdot d\le0$ and $q_F\cdot d>0$ since $P$ is bounded. Every line parallel to $d$ meeting $P$ has its upper endpoint in $F$. Its perpendicular depth from $F$ to its lower endpoint, measured in units of $h$, is some $L(z)$, indexed by that upper endpoint $z\in F$. If $\mathbb E$ denotes uniform area average on $F$, parallel columns give $V=Ah\,\mathbb E L$. The mean of the dimensionless depth $1-q_F\cdot x$ on $P$ is one, so $\mathbb E L^2/2=\mathbb E L$. In particular

$$b=\frac{\mathbb E L^2}{6(\mathbb E L)^2}\ge\frac16.$$

Equality requires constant depth almost everywhere. Those columns fill a prism with base $F$ and a translated second base. Two full-dimensional closed convex bodies that agree almost everywhere coincide. Conversely, deleting either end wall of a prism attains equality.

### At least six of the nine walls have bounded deletions at seventeen edges

More generally, let a bounded three-polyhedron have $f\ge7$ facets and fewer than $2f-5$ vertices. Then at most three individual wall deletions are unbounded. In the seventeen-edge case with nine faces and ten vertices, at least six wall deletions are therefore bounded. This conclusion holds at every choice of interior origin and requires no equilibrium hypothesis.

Suppose four different wall deletions are unbounded. For each choose a nonzero recession vector $d_i$ with $q_i\cdot d_i>0$ and all other $q_j\cdot d_i\le0$. The four vectors are linearly dependent. Split a nonzero linear dependence into sums of positive multiples on opposite sides, with an empty side interpreted as zero. Their common value has nonpositive scalar product with every $q_j$: use the side omitting $d_j$. Hence it is zero by boundedness of $P$.

Choose a minimal nonempty subcollection admitting a strictly positive dependence. If it contains $k$ vectors they span dimension $k-1$: any second independent dependence could cancel a coefficient of the positive one while leaving the others nonnegative. All other wall normals are perpendicular to this span; their scalar products with its positively dependent generators are nonpositive and sum to zero. The case $k=4$ would force all other normals to vanish. The case $k=3$ puts the other $f-3\ge4$ normals on one line, where at most two irredundant walls can have their normals. Thus $k=2$ and two recession directions are opposite along some axis. Every wall except their two corresponding walls is parallel to that axis.

Project along the axis. The two exceptional planes give affine upper and lower height functions. The projection is a convex polygon where their height difference is nonnegative; it is the intersection of that condition with the halfplanes from the other $f-2$ walls. Each of those walls supplies a distinct polygon side with positive height somewhere in its relative interior, since it is a genuine two-dimensional facet. At a polygon corner each endpoint of the height interval is a vertex of $P$: the fiber is exposed by lifting a linear functional exposing that corner. If the two height functions never coincide, this gives at least $2(f-2)$ vertices. If they coincide at just one polygon corner, it gives at least $2(f-2)-1$. Otherwise the zero-height locus is one full side with two corner endpoints. This side is additional to the $f-2$ positive-height sides and gives at least $2(f-1)-2$ vertices. In each case $P$ has at least $2f-5$ vertices, a contradiction.

The count of six is sharp without balance assumptions. Take the convex hull of the two axis-aligned boxes with opposite corners $0,(2,2,4)$ and $0,(3,2,1)$ together with the point $(0,3,0)$. It has ten vertices and nine facets. Its three coordinate lower walls have unbounded deletions. The other six have bounded deletions. The checker reconstructs this body and confirms that at its uniform centroid it has six strictly stable faces and eight strictly unstable vertices.

### A sharp finite-distance bound

Define two decreasing functions for $t>1$,

$$S(t)=\frac{4(t^2+t+1)}{(t-1)(3t^2+2t+1)},\qquad
B(t)=\frac{3t^2+2t+1}{4(t^2+t+1)^2}.$$

If $D$ permits a point $y$ with $q_F\cdot y=1+S(t)$, then $b\ge B(t)$. The inequality is sharp for every $t>1$. In particular $b<17/196$ implies $q_F\cdot x<45/17$ everywhere in $D$, by taking $t=2$. More generally, if $b<1/6$, take the unique $t_b>1$ with $B(t_b)=b$. Every $x\in D$ satisfies $q_F\cdot x\le1+S(t_b)$.

For the proof put $s=q_F\cdot y-1>0$. Every segment from $y$ to an interior point of $P$ enters through $F$, since the retained halfspaces contain both endpoints. Index these rays by their intersections $z\in F$. At depth $u=1-q_F\cdot x\ge0$ the inverse projection from $F$ multiplies area by $(1+u/s)^2$. If $L(z)$ is the terminal depth on that ray, put

$$U(L)=\int_0^L(1+u/s)^2\,du,\qquad M(L)=\int_0^Lu(1+u/s)^2\,du.$$

Integrating the ray columns gives $1/(3b)=\mathbb E U(L)$ and $\mathbb E M(L)=\mathbb E U(L)$ by centering. The derivative of $M$ with respect to $U$ is $L$, so $M\circ U^{-1}$ is strictly convex. With $U(L_*)=\mathbb E U(L)$, Jensen gives $M(L_*)\le U(L_*)$. The positive-depth average $M(L)/U(L)$ increases strictly from zero to infinity. Hence $L_*\le L_s$, where $M(L_s)=U(L_s)$. Set $t=1+L_s/s$. Integration gives

$$1=s\left(\frac{3(t^4-1)}{4(t^3-1)}-1\right),\qquad
b\ge\frac{1}{3U(L_s)}=\frac{1}{s(t^3-1)}.$$

These are $s=S(t)$ and $b\ge B(t)$. Both displayed functions decrease strictly; $B$ runs from $1/6$ to zero. The centered frustum of a pyramid, with base polygons in length ratio $t$ and the smaller base as $F$, has constant terminal depth from the original apex and gives equality. The formulas are invariant under an invertible affine change about the centroid.

For bounded $D$ let $s=\max_D q_F\cdot x-1$ and $m=(\operatorname{vol}D-V)/V$. The convex hull of $F$ and a maximizing point is an added pyramid of mass $bs$. Conversely, a point $x\in D$ at $q_F\cdot x=t\ge1$ satisfies $x/t\in F$. The added slices have areas at most $t^2A$. Consequently

$$bs\le m\le b\big((1+s)^3-1\big).$$

### Deleting a leaf of a nine-face uphill tree

Suppose $P$ has nine physical faces and a unique strictly stable face. Choose a directed tree of polar uphill comparisons toward that face. An arrow $i\to j$ means $g_i=q_i\cdot q_j-|q_i|^2\ge0$. Delete any nonroot leaf whose wall deletion is bounded. All eight retained walls remain facets because their old relative interiors still exist. At zero the retained tree gives just one strict stable face. At its own volume centroid $C$ the eight-face body has at least two strictly stable faces. Thus some nonroot face $i$ now has a strict resting foot, and its old comparison to its parent $j$ has reversed. [Eight-face theorem, including degenerate contacts](face-nine.pdf)

In fact, at any interior point $C$ the shifted polar vertices are $q_i/(1-q_i\cdot C)$. Clearing their positive denominators shows that the comparison has the sign of $g_i+a_i\cdot C$, where $a_i=|q_i|^2q_j-(q_i\cdot q_j)q_i$. In particular the new centroid satisfies

$$-a_i\cdot C>g_i\qquad\text{for at least one retained nonroot }i.$$

This forces a computable amount of added volume whenever all the retained tree comparisons are strict. Let $h_P(v)=\max_{x\in P}v\cdot x$ and $\eta=\min_i g_i/h_P(-a_i)$ over those nonroot faces. Each $a_i$ is nonzero since distinct polar vertices cannot lie on the same ray and an uphill parent cannot lie on the opposite ray. The added material has some centroid $c$, and $C=mc/(1+m)$. Since $D\subseteq(1+s)P$ and $s\le m/b$, we obtain

$$\eta<\frac{m}{1+m}(1+m/b),\qquad
m>\frac{\sqrt{b^2(1-\eta)^2+4b\eta}-b(1-\eta)}2.$$

Thus a proposed bounded leaf deletion must pass both the lower mass test from the surviving arrows and the upper mass test from its deleted face. The sharp extent bound supplies the latter using only $b$ when $b<1/6$. This argument does not assume an unstable-vertex count.

Run `python -B -S check_leaf_wall_deletion.py` beside `check_opposition_matrix.py` to reproduce the exact prism and frustum equality cases and test each finite deletion of a clipped frustum. The checker also accepts rational halfspace JSON files. It reconstructs both volumes and all facet masses from tetrahedral determinants. [Deletion checker](check_leaf_wall_deletion.py) · [Shared rational geometry routines](check_opposition_matrix.py)
