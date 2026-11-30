# The shape and second term of the maximum number of planar squares

Let $S(n)$ be the maximum number of distinct squares spanned by $n$ points in the Euclidean plane. All sizes and orientations count. Let $c=(\pi-2)/(4\pi)$. For sufficiently large $n$, every maximizing configuration, up to a similarity, is a subset of the ordinary square lattice. It differs from some full $n$-point lattice disk in at most $O(n^{1/3})$ sites. Every discrepancy lies within $O(n^{-1/6})$ of that disk's circumference, measured in units of the lattice spacing. The comparison disk may choose its center. We also obtain

$$
S(n)=c n^2-\frac n4+O(n^{5/6}).
$$

A second conclusion uses the specific disk $D_n=\{p\in\mathbb Z^2: |p|\le\sqrt{n/\pi}\}$ from Conjecture 5.5 of Kurz, Munn and van der Sanden, who credit the conjecture to Benoît Jubin. There is an optimal grid configuration $P_n$ for which

$$
d_H(P_n,D_n)+d_H(\mathbb Z^2\setminus P_n,\mathbb Z^2\setminus D_n)\le 2\sqrt2
$$

for all sufficiently large $n$. Here $d_H$ is Euclidean Hausdorff distance. This proves the authors' $O(1)$ Hausdorff formulation of Conjecture 5.5. The proof gives no explicit threshold for $2\sqrt2$. The proposed symmetric-difference estimate against the *origin-centered* disk and Munn's Conjecture 5.2 on *exact* disk optimality for almost every size remain open. [Kurz, Munn and van der Sanden, §5](https://oeis.org/A051602/a051602_2.pdf)

## From near equality to a full lattice disk

We use the previous preprint's sharp leading coefficient $c$ and its structural theorem for sets with square count $(c-o(1))n^2$. The lower bound comes from the lattice construction attributed to Peter Munn with thanks to Benoît Jubin. The following three steps convert the leading coefficient into information about the actual sites. [Leading coefficient and structural theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/84396c3ca54cb8479e41bd10d69cb5db8b2fd0a9/geometry/maximum-square-asymptotic.md)

First, a sequence attaining the leading coefficient has empirical measures converging, after similarities, to uniform area on a disk. The mixed square integral is strictly smaller when opposite pairs of disk radii differ. A layer-cake argument and the stability theorem of Christ and O'Neill transfer this strictness to planar densities. After the limiting disk is normalized to radius one, all but $o(n^2)$ of the ordered adjacent pairs whose geometric completions stay in the disk have both other corners in the set. [Macroscopic disk theorem and proof](disk-profile-stability.md)

Second, the actual point set differs in $o(n)$ sites from a full disk of one affine square lattice. The argument applies to every asymptotically maximizing sequence. Shao's restricted-sumset estimate provides a bounded-doubling core. Proper progression coordinates must have at most two growing directions. Otherwise projections of the lifted configuration would be uniform on disks while a positive proportion of pairs simultaneously completed squares on a sphere, which is impossible. A pair of nearby centers of quarter turns gives translations of order the lattice spacing with $o(n)$ defects. In the resulting bounded collection of lattice translates, near equality in the mixed square integral forces each positive-mass translate to be filled on the same smaller disk. Closure under quarter turns identifies their union with one affine square lattice. Counting square completions extends this filled region to the circumference. [Discrete inverse theorem and proof](discrete-inverse.md)

The full comparison disk may be taken to have exactly $n$ sites. In lattice units its radius is of order $\sqrt n$. Move the center by an arbitrarily small amount to avoid ties. The change at the original radius only affects sites in a width-one annulus, containing $O(\sqrt n)$ sites by square-cell area comparison. Now take the $n$ nearest sites to the new center. These two nested disks differ by $o(n)$ sites since the previous disk had $n+o(n)$ sites.

Third, every exact maximizer is stable under a single exchange. For a set with this property lying within $o(n)$ edits of a full lattice disk, an off-lattice point completes too few squares to justify keeping it in place of a missing disk point. On the lattice the square count gained by inserting a near-boundary point at radius $r$ into a disk of radius $R$ is

$$
\frac{\pi-2}{2}R^2-2R(r-R)+O\big((r-R)^2+R^{2/3}\big).
$$

The $R^{2/3}$ error comes from counting a parity class in an intersection of circular disks. If the number of edits grows faster than $R^{2/3}$, rescale the disputed annulus. The exchange inequalities force its limiting boundary displacement to have only the two first angular Fourier modes. Moving the center absorbs precisely that displacement, contradicting the minimal number of edits over all disk centers. Thus $O(n^{1/3})$ edits suffice and all of them lie in the stated shrinking annulus. The argument by contradiction applies uniformly to maximizing configurations. The local theorem and its lattice estimates are proved in full in the companion note. [Boundary localization and exchange theorem](swap-stability-near-disks.md)

For the centered Hausdorff assertion, choose the origin at a lattice site nearest the center of the comparison disk. Their displacement is at most $1/\sqrt2$. The uniform circle discrepancy gives $R=\sqrt{n/\pi}+O(n^{-1/6})$. Hence $P_n$ contains all grid sites inside radius $\sqrt{n/\pi}-1/\sqrt2-o(1)$ and is contained in the disk of radius $\sqrt{n/\pi}+1/\sqrt2+o(1)$. Near a large radius, moving one diagonal lattice step with its signs chosen inwards decreases the radius by at least $1-O(n^{-1/2})$. The outward step increases it by at least this much. Thus from a site of either occupied set in their difference, one inward step reaches the other set. For sites in the difference of the two complements, one outward step suffices. This gives the two bounds $\sqrt2$ individually. The finitely many smaller sizes with nonempty $D_n$ can be absorbed into the constant in the $O(1)$ assertion, using the original authors' grid realization theorem.

## The second term

Write $B(m)=cm^2-m/4$, and $R=\sqrt{n/\pi}$. For the integer-centered disk $D^0$ of radius $R$ and cardinality $m$, the exact count is

$$
S(D^0)=\frac{m(m-1)}4-\sum_{p\in D^0}|p|^2 .
$$

One obtains this identity by counting the squares incident to an outermost site with Pick's theorem and summing over the concentric shells. The transform of $(R^2-|x|^2)_+$ and the circle discrepancy estimate give $S(D^0)-B(m)=O(R^{3/2})$. An independent averaged argument also gives $\mathbb E S_n(u)=B(n)+O(n^{7/12})$ for the $n$ nearest sites to a uniform center $u$ in the unit cell. Either estimate supplies the reference value needed below. [Exact concentric-shell identity](radial-square-identity.md) · [Translated disk means](mean-disk-squares.md)

Let $D^1$ be any full $n$-point lattice disk. Translate its center by an integer so its distance from the origin is at most $1/\sqrt2$. We compare the two disks along a path which permits the cardinality to vary. In each endpoint choose a radius in the open gap between the farthest included and nearest omitted site. The adjustment at the integer-centered endpoint can be arbitrarily small and keeps the same set. Denote the endpoint centers and radii by $u_j,r_j$. We have $r_j=R+O(R^{-1/3})$. For $0\le t\le1$ put

$$
f_t(p)=(1-t)(|p-u_0|^2-r_0^2)+t(|p-u_1|^2-r_1^2).
$$

The sublevel set $f_t\le0$ is a disk. Its center is $(1-t)u_0+tu_1$ and its squared radius is $(1-t)r_0^2+tr_1^2-t(1-t)|u_0-u_1|^2$. Every site changes membership at most once, by linearity in $t$ and strict endpoint choices. Only $O(R)$ sites change, since both endpoint disks agree away from an annulus of bounded width, whose lattice count is $O(R)$ by an area comparison with unit squares.

At a change, call the current radius $s$. There are $O(R^{2/3})$ sites exactly on the changing circle, by the uniform discrepancy estimate for closed and open disks. Order simultaneous insertions and deletions in any way. Each intermediate set differs from that event's closed disk by at most $O(R^{2/3})$ sites and has size $N=\pi s^2+O(R^{2/3})$. Two distinct sites belong together to at most three squares. Thus the number gained by an insertion, or lost by a deletion, is $(\pi-2)s^2/2+O(R^{2/3})$, by the boundary score above. The corresponding change of $B$ has the same magnitude to this accuracy, since $2c\pi=(\pi-2)/2$. Consequently the total change of $S-B$ is $O(R^{5/3})$. This gives the estimate $S(D^1)=B(n)+O(n^{5/6})$ uniformly in all full $n$-point lattice disks.

Let $D$ now be the closest comparison disk from the exchange theorem, with radius $s$ in lattice units. Pass from $D$ to the optimum by deleting its missing sites and inserting the same number of extra sites. There are $O(n^{1/3})$ changes, all at $|r-s|=O(n^{-1/6})$. Each changed site's score in $D$ equals $(\pi-2)s^2/2+O(n^{1/3})$. Changes already made affect its score by $O(n^{1/3})$, again by the three-squares bound. The common main terms cancel between the additions and removals. In particular, if $D(n)$ denotes the best count over full $n$-point lattice disks, then

$$
0\le S(n)-D(n)=O(n^{2/3}).
$$

Together with the uniform disk estimate this proves the two-term formula.

## How large can the remainder be?

There are a constant $b>0$ and a set of positive lower natural density of integers $n$ for which

$$
S(n)-cn^2+n/4\ge b n^{3/4}.
$$

Indeed, put $E(r)=\#D^0_r-\pi r^2$ for the origin-centered disk. The exact radial identity gives its excess over $B(\#D^0_r)$ as $E(r)^2/(2\pi)+\int_0^r 2tE(t)\,dt$. After division by $r^{3/2}$ this is $P(r)+o(1)$, where

$$
P(r)=\frac1{\pi^2}\sum_{v\in\mathbb Z^2\setminus\{0\}}\frac{\cos(2\pi|v|r-5\pi/4)}{|v|^{5/2}} .
$$

The series is absolutely and uniformly convergent. Its mean is zero and its mean square is positive, since equal frequencies have the same phase. The same two assertions hold on the discrete sample $r=\sqrt{n/\pi}$. For a fixed nonzero frequency the partial exponential sums on this sample are $O(\sqrt N)$ through $n=N$, by comparison with the integral using the integral of the absolute derivative, followed by the substitution $t=\sqrt{x}$. Finite trigonometric sums and uniform approximation give the assertion for $P$ and $P^2$. Boundedness then gives a positive lower proportion of $n$ with $P(\sqrt{n/\pi})$ exceeding a fixed positive constant. To realize each $n$, take a centered disk up to the next complete shell and discard the surplus boundary sites. The circle discrepancy bounds their number by $O(r^{2/3})$ and the positive shell radius is $\sqrt{n/\pi}+O(r^{-1/3})$. The boundary score estimate shows that the excess changes by $O(r^{4/3})$. Uniform continuity of $P$ finishes the claim. The full calculation, including the Fourier coefficients, appears with the exact identity. [Concentric shells and their oscillations](radial-square-identity.md)

## Distance in point replacements

For any $n$-point planar configuration $A$, let $k_*(A)$ denote the fewest single-point replacements needed to reach a full $n$-site disk in any affine square lattice. There are absolute constants $b_0,C>0$ such that

$$
D(n)-S(A)\ge b_0 k_*(A)^2-Cn^{2/3}.
$$

For $k_*(A)\le\eta n$, apply the local quadratic stability theorem in a minimizing lattice. The minimum is attained because the available edit distances are integers and there is at least one candidate. In this range the theorem directly compares $S(A)$ to the full-disk maximum. For $k_*(A)>\eta n$ the qualitative discrete inverse theorem gives a uniform gap of at least $\delta n^2$ below $D(n)$ for all sufficiently large $n$. Otherwise a sequence with normalized counts tending to at least the disk coefficient $c$ would attain $c$ by the universal upper bound, and would have $k_*(A)=o(n)$. Use $k_*(A)\le n$ and reduce $b_0$ to combine the ranges. The constant $C$ can be enlarged for the remaining finite sizes. In particular a set falling $\Delta$ squares short of the true optimum requires at most $O(n^{1/3}+\sqrt\Delta)$ replacements. [Local quadratic estimate and proof](discrete-quadratic-stability.md)

## Scope and attribution

These results describe both the limiting shape and the locations of possible deviations in an exact optimum. Determining whether the deviations can be removed without loss for a density-one set of cardinalities is still open. The disk constructions and conjectures are due to the original authors. This AI-assisted preprint was developed with OpenAI Codex at the direction of @taylorbereiter. Proofs were checked internally. The finite programs test specified identities and examples. External mathematical review and independent priority assessment are pending.
