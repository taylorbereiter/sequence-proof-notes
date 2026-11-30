# The square maximum under a symmetry constraint

Let $S_{\rm sym}(n)$ be the largest number of squares spanned by $n$ arbitrary planar points invariant under at least one nonidentity Euclidean isometry. Write $R=\sqrt{n/\pi}$ and $B(n)=((\pi-2)/(4\pi))n^2-n/4$. Use the center profile $P_u(R)$ of the uniform disk expansion on the torus $\mathbb T^2=\mathbb R^2/\mathbb Z^2$. Define the following closed subsets of this torus.

* For even $n$, $W_n$ consists of all square-lattice mirror lines: $u_j\in\tfrac12\mathbb Z$ for at least one coordinate, or $u_1\pm u_2\in\mathbb Z$.
* For odd $n$, $W_n$ consists of the mirrors that contain lattice sites: $u_j\in\mathbb Z$ for at least one coordinate, or $u_1\pm u_2\in\mathbb Z$.

Then

$$
S_{\rm sym}(n)=B(n)+R^{3/2}\max_{u\in W_n}P_u(R)+O(R^{4/3}\log(2R)).
$$

In particular there is a positive lower natural density of $n$ at which the true optimum exceeds the best symmetric configuration by at least $b n^{3/4}$ for some absolute $b>0$. This is a count gap for all symmetric planar configurations. It follows by the explicit positive-density gap to all the mirror lines. [Mirror certificate and recurrence](asymmetric-maximizers.md)

The maximum $S_{\rm rot}(n)$ among configurations with a nonidentity orientation-preserving symmetry has the same formula with $W_n$ replaced by

$$
U_n=\begin{cases}
\{(0,0)\},&n\ {\rm odd},\\
\{(1/2,0),(0,1/2),(1/2,1/2)\},&n\ {\rm even}.
\end{cases}
$$

These points are taken modulo the lattice. For all sufficiently large $n$, an optimizing configuration of either restricted problem is similar to a subset of the square lattice.

## The comparison with a closest disk

We record the quantitative geometric facts used in the proof. In any fixed copy of the unit square lattice, take a closest full $n$-site disk $D$ to an arbitrary $n$-point set $A$, measured by the number $k=|A\setminus D|$ of point replacements. Allow points of $A$ off the lattice. The previous preprint's quadratic stability argument gives the following slightly more precise formulation, with absolute $b_0,C,\eta>0$:

$$
S(A)\le S(D)-b_0 k^2+C R^{4/3}
\quad (k\le\eta n,\ n\ \hbox{sufficiently large}).              \tag{1}
$$

Here is why the same argument compares to the particular closest disk. In its contradiction proof the assumed sequence has $k=o(n)$ and $k/R^{2/3}\to\infty$. The proof requires $S(A)-S(D)\ge-o(k^2)$ first for the depth estimate (its equation (3)) and then for the nonnegative lower bound on the limiting quadratic variation (its equation (6)). These are the only uses of near-optimal square counts. With that assumption unchanged, the proof forces the discrepancy to agree up to $o(k)$ with translating the center of $D$, contradicting that $D$ is closest. Equivalently, there exist $M,b_0,\eta>0$ for which $S(A)\le S(D)-b_0k^2$ when $M R^{2/3}\le k\le\eta n$ and $n$ is large. Otherwise one could choose a violating sequence with $M\to\infty$, $\eta,b_0\to0$ and $n\to\infty$. Below this range, the elementary depth estimate itself gives $S(A)-S(D)\le O_M(R^{4/3})$ and absorbs the $b_0 k^2$ term. This works for any minimizing $D$. [Local quadratic proof](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/discrete-quadratic-stability.md)

We will also use its elementary depth estimate. Let $r$ be the radius of $D$, $u$ its center, and $s$ the number of off-lattice additions. For each removed lattice point $p$, set $L(p)=r-|p-u|$ and for each added lattice point put $L(p)=\min(|p-u|-r,r)$. Then $r\asymp R$ and

$$
S(A)-S(D)\le -s(\pi-2)r^2/2-c_0r\sum_{p}L(p)
                   +O(kR^{2/3}+k^2),                           \tag{2}
$$

where the sum is over lattice edits. This follows by summing the first-order point scores of the additions and deletions. Each pair of edited sites contributes at most a constant to the upper error, as two sites belong together to at most three squares. A lattice deletion costs at least $(\pi-2)r^2/2+c_0 r L(p)-O(R^{2/3})$. A lattice addition gains at most $(\pi-2)r^2/2-c_0 r L(p)+O(R^{2/3})$. An off-lattice addition completes no square from three lattice sites. These uniform estimates follow from the circular lens calculation in the previous preprint. [One-point score bounds](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/swap-stability-near-disks.md)

## Constructing symmetric sets

Given $u\in W_n$, choose a mirror line $L$ of the appropriate type containing it. Perturb $u$ by at most $R^{-1/3}$ along $L$ to a center $u'$ at which the only possible tied distances arise from a mirror pair. Indeed for every other distinct pair of sites its perpendicular bisector meets $L$ in at most one point. The uniform half-Hölder estimate changes the profile by $O(R^{-1/6})$. When $L$ has no lattice site, $n$ is even and every distance level has two points. Taking the $n$ nearest sites gives a full reflection-invariant disk. When $L$ contains sites, levels have one or two points. If no level straddles the threshold, again take the full $n$-site disk. Otherwise the full disk stopping just before the tied pair has size $n-1$. Add the closest unoccupied lattice site on $L$ to this disk. This singleton preserves reflection symmetry and its radial distance is within $O(1)$ of the circumference, because the sites on $L$ are spaced by at most $\sqrt2$. Its square score is $2cn+O(R)$, where $c=(\pi-2)/(4\pi)$, by the near-boundary lens estimate. Also $B(n)-B(n-1)=2cn+O(1)$, and changing $\sqrt{(n-1)/\pi}$ to $R$ costs $O(R)$ in the third term by the uniform half-Hölder estimate. The uniform disk expansion now gives the stated lower bound for $S_{\rm sym}(n)$ by maximizing in $u$.

For $S_{\rm rot}$ take $u\in U_n$. At an integral center keep the central site. At a nonintegral half-period center there is no central site. All other points form two-element orbits under the half-turn. Include every complete inner shell and then enough pairs in the next tied shell to attain $n$. The parity in $U_n$ makes this possible. The expansion for arbitrary partial circular selections applies and gives the rotational lower bound.

## Restricting the center and paying for edits

In either restricted problem a maximizing set $A$ exists, since counts are integers in a bounded nonempty set. The lower constructions and the bounded profile give $S(A)\ge B(n)-O(R^{3/2})$. The unrestricted maximum is $B(n)+O(R^{3/2})$. The global edit estimate of the preceding preprint therefore locates $A$, after similarity, within $k=O(R^{3/4})$ replacements of a full $n$-point disk $D$ in a square lattice, which we normalize to the unit square lattice. Choose a closest disk in this lattice. Equations (1) and (2) apply. Since $S(D)-S(A)=O(R^{3/2})$ in absolute value and $kR^{2/3}+k^2=O(R^{3/2})$, (2) excludes all off-lattice points for large $n$. [Global quantitative edit estimate](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/square-disk-stability.md)

Every isometry $g$ preserving $A$ now preserves its lattice. The disk $D$ contains $\gg n$ sites $p$ for which $p,p+(1,0),p+(0,1)$ all lie in its interior. Only $O(k)$ such triples can fail to belong to $A$, so some triple belongs to $A$. Its image has integral vertices and orthonormal unit sides, forcing the linear part of $g$ to be a signed coordinate permutation. Its translation part is integral as well. Both $D$ and $gD$ are within $k$ replacements of $A$, so they differ in at most $4k$ sites and intersect. Their centers are at most $2r$ apart, because their radii are equal. With all their sites consequently within $3r$ of $u$, their centroids differ by $O(k/R)$. A full disk centroid differs from its geometric center by $O(R^{-1/3})$, by applying the weighted disk discrepancy estimate to each normalized linear coordinate $(p_j-u_j)/r$. Therefore

$$
|u-gu|\ll k/R+R^{-1/3}.                                      \tag{3}
$$

This argument uses only the bounded disks to compare centroids and allows outlying sites in $A$ before (2) is applied.

A nonidentity finite-set symmetry fixes the centroid of the set. It is either a reflection or a rotation of order two or four. The distance from $u$ to its fixed set is at most a constant times $|u-gu|$. For a reflection this puts $u$ within the bound in (3) of a grid mirror; if $n$ is odd, at least one orbit must be a fixed lattice site, so this mirror contains sites. For a rotation, the square of any quarter-turn is a half-turn with the same fixed point $z$, and the center of a grid half-turn satisfies $2z\in\mathbb Z^2$. If $n$ is odd there must be a fixed site for this half-turn and hence $z$ is an integer point. Thus (3) puts $u$ within $O(k/R+R^{-1/3})$ of $W_n$.

For the purely rotational question and even $n$ an integral rotation center is impossible in a restricted optimizer of large size. The integral fixed point $z$ would have to be absent by parity. By (3) it is within $o(r)$ of the disk center and therefore a deleted interior point with $L(z)\gg r$. Its term in (2) would alone force $S(A)-S(D)\le -c_1R^2+O(R^{3/2})$, a contradiction. This proves the sharper restriction of $u$ to a neighborhood of $U_n$ in the rotational case.

Finally the uniform half-Hölder estimate shows

$$
R^{3/2}P_u(R)\le R^{3/2}\max_{v\in W_n}P_v(R)
                    +O(R\sqrt{k}+R^{4/3}).
$$

Combine the disk expansion with (1). The possible increase $O(R\sqrt{k})$ is canceled to sufficient accuracy by the edit penalty: for fixed constants the supremum of $C_1R\sqrt{k}-b_0 k^2$ over $k\ge0$ is $O(R^{4/3})$ by substituting $k=R^{2/3}x$. This yields the required upper bound. Replacing $W_n$ by $U_n$ gives the rotational result. The proof also gives $k=O(R^{2/3}\sqrt{\log(2R)})$ for either kind of restricted optimum by comparing this upper inequality to the matching lower construction.
