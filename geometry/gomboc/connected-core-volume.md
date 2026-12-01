# Seven connected corners must leave out more than 5% of the mass when they include the unique unstable corner

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Research note awaiting external mathematical review.

Let $P$ be any full-dimensional homogeneous convex three-polyhedron with a unique strictly unstable corner. From every other corner choose an incident edge with nonnegative outward radial derivative about the volume centroid. The distances increase strictly along the chosen edges, forming a tree rooted at the unique unstable corner. For every possible such tree, and every connected set of its corners, the convex hull $K$ of the selected corners satisfies the following bounds. No assumption about the number of stable faces, total edge count, or aspect ratio is necessary.

| Selected corners | Minimum fraction of $P$ outside their hull | If they include the unique unstable corner |
|---:|---:|---:|
| 7 | more than 3% | more than 5% |
| 8 | more than 0.7% | more than 1% |

This applies in particular to every seventeen-edge prize candidate. If three simple, pairwise nonadjacent corners can be removed while leaving seven connected corners including the unstable one, their three corner tetrahedra together must have more than one twentieth of the total volume. The inequality also applies when the removed material has a more complicated shape. The proof strengthens our previous radius-dependent estimate by measuring the shift of the actual volume centroid against *all* the core's squared vertex distances together. [Earlier displacement and radial dip theorem](small-core-peak-margins.md) · [Simultaneous simple-corner cuts](seventeen-edge-corner-cores.md)

## Exact displacement theorem

For $n=7,8$ set $D_7=432$ and $D_8=11025$. Center the vertices $x_i$ of a homogeneous $n$-vertex solid at its own centroid. If a tree rooted anywhere on its vertices is uphill about a reference point $c$, then

$$D_n |c|^2>\sum_i |x_i|^2.$$

Here uphill means $(x_i-c)\cdot(x_j-x_i)\ge0$ for every child $i$ with parent $j$. The tree may use any vertex pairs. To prove the result, assume the reverse weak inequality and normalize $\sum_i|x_i|^2=1$. Use the Gram matrix of the physical vectors $x_i$, the reference point vector $c$, and a perpendicular auxiliary unit vector. Every entry has absolute value at most one. The constraints $D_n|c|^2\le1$ and each weak uphill inequality are linear in these entries.

At each selected apex $h$, averaging the centroids of the tetrahedra in a triangulation coned from $h$ gives $x_h+\sum_{i\ne h}w_{hi}x_i=0$, with $0\le w_{hi}\le1$ and $\sum w_{hi}=3$. For each $h,i$ add the two Gram matrices multiplied by $w_{hi}$ and by $1-w_{hi}$. They are positive semidefinite, sum to the original Gram matrix, and satisfy its homogeneous linear inequalities. The matrices weighted by $w_{hi}$ sum to three copies of the base matrix at each $h$. The checker enforces the centroid relation dotted with every physical vector and with $c$. These are all necessary conditions on true bodies. The integer certificates prove these conditions inconsistent, one certificate for each of the 48 rooted shapes at seven vertices and each of the 115 at eight vertices. Certificates using a smaller denominator prove the requisite bound as well.

The replay reconstructs the equations and inequalities from each parent array. Its integer dual multipliers and fraction-free positive definiteness test use the same rounding error bound as in the previous proof. It independently generates every rooted tree shape, verifies the matching certificate and checks the quoted percentage roundings with rational arithmetic. [Proof of the integer contradiction and tree enumeration](small-core-peak-margins.md)

## Converting displacement into missing mass

Write $M=1-|K|/|P|$, $b=|g_P-g_K|$ and $R=\max_{v\in P}|v-g_P|$. If $K$ is lower-dimensional, $M=1$. Otherwise its selected corners are all vertices, and its restricted tree is uphill about $g_P$. Root it at the selected member nearest to the original root in tree distance. Let $T=\sum_{x\in\operatorname{vert}K}|x-g_K|^2$. The displacement theorem gives $\sqrt{D_n}\,b>\sqrt T$. Splitting the mass between $K$ and its complement shows $b\le RM/(1-M)$.

If the original root is selected, it is at distance $R$ from $g_P$, because every farthest corner is strictly unstable. Let $h$ be this vertex, now in coordinates centered at $g_K$. Cauchy–Schwarz in its apex identity and $\sum_{i\ne h}w_{hi}^2\le3$ give $T\ge4|x_h|^2/3$. The triangle inequality gives $|x_h|\ge R-b$. Therefore

$$ M>\frac{2}{\sqrt{3D_n}+4}.$$

For seven vertices the right side is exactly $1/20$. For eight it exceeds $1/100$.

For a subset possibly omitting the root we need a width estimate. In any dimension $d$, a convex subset $K$ of a convex body $P$ retaining a fraction $1-M$ of its volume retains a fraction at least $1-M^{1/d}$ of its width in **every** direction. To see this, normalize the projection interval of $P$ to $[0,1]$, and write that of $K$ as $[l,1-r]$. Set $s=l+r$. For $s>0$ split $P$ at projection $l/s$. Shrink the lower piece about a minimizing point by the factor $s$ and the upper piece about a maximizing point by the same factor. Both copies lie in $P$ by convexity. Their projections lie respectively in $[0,l]$ and $[1-r,1]$, outside the open slab containing the interior of $K$. Their disjoint interiors have combined volume $s^d|P|$, so $s^d\le M$. The case $s=0$ is immediate. A simplex with a parallel cut leaving the slab adjacent to its base attains equality.

Take the direction of a farthest corner of $P$ from $g_P$. The width $W_P$ in this direction is at least $4R/3$. Indeed, triangulate from that farthest corner and suppose the opposite support distance is $a$. In each tetrahedron the projected centroid is at least $(R-3a)/4$. The total mean is zero, hence $a\ge R/3$. In the same direction, $K$'s two extreme projected vertices give $T\ge W_K^2/2$ by the squared difference inequality. Consequently

$$\frac{M}{1-M}>\frac{4}{3\sqrt{2D_n}}(1-M^{1/3}).$$

The left-hand side increases and the right-hand side decreases with $M$. Testing $M=3/100$ for seven vertices and $M=7/1000$ for eight gives the strict mass floors in the table.

## Reproduction

Extract the archive and run Python 3 with `python -B -S replay.py`. The verification uses only the standard library. This result supplies cut-mass inequalities over whole classes of possible solids. Determining the least edge count still requires an attaining solid and matching exclusions. [Exact certificates and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-connected-core-volume.zip)
