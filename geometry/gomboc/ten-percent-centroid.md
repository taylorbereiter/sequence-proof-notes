# A ten-corner solid with one unstable corner needs more than a ten-percent centroid offset

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2026. Computational preprint awaiting external review.

**Theorem.** Let a uniform convex three-dimensional polyhedron have ten corners and a single strictly unstable corner about its volume centroid, in the nondegenerate class. Write $v_i$ for the corners, $g$ for the volume centroid, and $\bar v$ for their arithmetic mean. Then

$$
 \lVert\bar v-g\rVert>\frac1{10}\sqrt{\frac1{10}\sum_{i=1}^{10}\lVert v_i-g\rVert^2}.
$$

The right side is one tenth of the root-mean-square distance of a corner from the center of mass. No assumptions on the numbers of faces or edges are needed. Consequently a 17-edge Gömböcedron cannot have an offset of ten percent or less. Earlier proofs show that any 17-edge prize candidate must have ten corners. The general edge bounds remain 17 and 278. [Ten-corner prerequisite](seventeen-edges.pdf) · [Nine-corner exclusion](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-complete.zip)

## An inscribed simplex and the center of mass

Let $T$ be a simplex in a compact, full-dimensional convex body $P$ in dimension $d\ge2$. Give $P$ uniform density, put $m=V(T)/V(P)$, and let $L$ be any one of the barycentric coordinates for $T$. Thus $L=0$ on one face and $L=1$ at the opposite vertex. Both bounds below are sharp:

$$
 \frac{2-1/m}{d+1}\ \le\ L(g_P)\ \le\ \frac{1/m}{d+1}.
$$

In particular, if $T$ occupies **more than half** of $P$, the centroid lies strictly inside $T$. The threshold is sharp. At equality the centroid can lie on a face of $T$.

For the proof, take a convex cap on one side of a plane, with base area $A$, volume $v$, and perpendicular height coordinate $z$ measured from the plane. Its mean height is at most $dv/((d+1)A)$. To see this, compare its parallel sections with those of a cone on the same base and of the same volume. The actual maximum height is at most the cone height $dv/A$, by inclusion of the cone from the base to a highest point. The $(d-1)$st root of sectional area is concave, by Brunn–Minkowski. For the comparison cone this root is linear. Their difference vanishes at the base and can change sign only from positive to negative. Equal volumes then imply that the cap has no greater first height moment. A cone attains equality.

Normalize $V(T)=1$ and put $D=1/m-1$. In units of $L$, the preceding cap estimate says that on either side of the plane $L=0$, the integral of $|L|$ over a cap of volume $v$ is at most $v^2/(d+1)$ when its base contains the simplex face. Indeed, that face's area times its perpendicular distance to the opposite vertex equals $d$ in this normalization. A nonempty negative cap has volume at most $D$, while the integral of $L$ over $T$ equals $1/(d+1)$. This proves the lower bound after division by $1+D$. Applying the cap estimate on the positive side, of volume at most $1+D$, and omitting the nonpositive remainder proves the upper bound. For sharpness extend one edge beyond an endpoint so that the new simplex has volume $1+D$ and contains $T$. The two endpoint barycentric coordinates of its centroid are $(1-D)/(d+1)$ and $(1+D)/(d+1)$.

## The only remaining ten-corner case

Assume for contradiction that the offset is at most ten percent, and put $x_i=v_i-g$. The earlier exact classification leaves only the rooted path with arms $(0,1,2,3,4,5)$ and $(0,6,7,8,9)$. The unstable corner is 0. The three smallest nonroot projections onto $x_0$ occur at $4,5,9$. These form a true triangular face. With the root they bound a tetrahedron $T$ of volume fraction $M\ge9/16$. The comparisons to each parent are unique, including comparisons to nonadjacent corners. [Proof and exact prerequisite](centroid-separation.md)

In a fan of tetrahedra from corner $a$, the participation weight of another vertex $i$ is the volume fraction of sectors containing it. The weights lie in $[0,1]$, sum to three, and the sum of the weighted $x_i$ is $-x_a$. The proof uses such fans at 0 and 5. From the first, set aside a fixed fraction $m$ of $T$'s volume measured relative to the whole solid, where $m\le M$. The remaining distribution has mass $1-m$. If $u_i$ are its normalized participation weights, the centroid identity becomes

$$
x_0+m(x_4+x_5+x_9)+(1-m)\sum_{i\ne0}u_i x_i=0.
$$

**First suppose $M\le2/3$.** Set $m=9/16$. Group the remaining root sectors by their three base corners. The 84 possible triples receive nonnegative weights summing to one, with zero permitted for an absent triple. For each $i$, the weights of triples containing $i$ sum to $u_i$. The normalized remaining weight at $(4,5,9)$ is at most $(2/3-9/16)/(1-9/16)=5/21$. These facts, both centroid identities, the offset and the path inequalities give an exact contradiction using 122 integer matrices.

**Now suppose $M\ge2/3$.** Set $m=2/3$. The simplex bound gives each of the four barycentric coordinates of the volume centroid at least $1/8$. Its root coordinate is at least $1/4$. Indeed $L_0$ is nonnegative throughout $P$ because the opposite face supports the body, and its maximum $H$ is at least one. Homothety about a maximizing point gives $V\{L_0\ge tH\}/V(P)\ge(1-t)^3$, hence the mean is at least $H/4$.

For any other corner $y$, the volume of $\operatorname{conv}(T,y)$ divided by $V(T)$ is $1+\sum_i[-L_i(y)]_+$. This follows by coning to the visible faces of $T$. It is at most $1/M\le3/2$. Also $L_0(y)\ge0$. Thus $y$ can be written as $3/2$ times a convex combination of all four tetrahedron vertices minus $1/2$ times a convex combination of the three base vertices. Split the barycentric vector into its positive and negative parts, then pad both by the same mass on any base vertex. The six remaining corners obey these relations simultaneously. They give a second exact contradiction using 83 integer matrices. This closes the case of equality at two-thirds as well.

## Checking the computation

Both certificates use dot products in a common Gram matrix with $\lVert x_0\rVert=1$. Multiplication by each genuine nonnegative physical weight gives another positive semidefinite matrix. The weight sums and vector identities give linear equations on their entries. The code checks positive matrices and bounds the integer rounding residual, including the normalization term. The two residual allowances are 693 and 960, respectively, against a contradiction margin of $10^{10}$. A separately written verifier reconstructs every equation and inequality for both cases. The proof uses the earlier tree and angle bounds, the two centroid identities, and the new simplex estimate.

Extract the archive and run `python -B -S check_ten_percent.py`. The replay includes the previous classification, the two new certificates and their independent verification. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-percent-centroid.zip)
