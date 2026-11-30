# Asymmetric maximizers at a positive density of cardinalities

For a set of integers of positive lower natural density, every configuration of $n$ points in the Euclidean plane spanning the maximum possible number of squares has **trivial Euclidean symmetry group**. For these sizes every configuration invariant under any nonidentity isometry has fewer squares than an optimum. We first prove a stronger count gap for circular selections whose centers are close to any symmetry axis of the square grid.

Let $W\subset\mathbb R^2/\mathbb Z^2$ comprise all the mirror lines of the lattice. Under the eight signed coordinate permutations the torus reduces to the closed chamber $0\le u_2\le u_1\le1/2$. The three walls of that chamber represent $W$. They are $u_2=0$, $u_1=1/2$, and $u_1=u_2$. The grid mirrors have equations $x_j\in\tfrac12\mathbb Z$ or $x_1\pm x_2\in\mathbb Z$. Every possible center of a nonidentity square-lattice rotation also belongs to $W$, since half-turn centers have both coordinates in $\tfrac12\mathbb Z$ and quarter-turn centers are among these.

Write $R_n=\sqrt{n/\pi}$. We use the uniform third-term expansion for the square count in an $n$-site disk of center $u$, including any selection on its boundary. The center-dependent coefficient of $R_n^{3/2}$ in that expansion is

$$
P_u(s)=\pi^{-2}\sum_{v\in\mathbb Z^2\setminus\{0\}}
  |v|^{-5/2}\cos(2\pi v\cdot u)\cos(2\pi s|v|-5\pi/4).
$$

The expansion has a uniform residual $o(R_n^{3/2})$. The point $w=(7/32,3/32)$ and the radius $s_*=72231/50$ satisfy

$$
P_w(s_*)>\max_{u\in W}P_u(s_*)+1/50.                 \tag{1}
$$

## Certifying a strict gap on entire mirror lines

To check (1) directly, use the radial weight

$$
f_s(u)=\sum_{p\in\mathbb Z^2}(s^2-|p-u|^2)_+,\qquad
V_s(u)=s^{-3/2}(f_s(u)-\pi s^4/2).
$$

The absolutely convergent Poisson expansion has nonzero Fourier coefficients $s^2J_2(2\pi s|v|)/(\pi |v|^2)$ for $f_s$. This follows by polar integration of the weight; the same first Riesz mean is evaluated by Jayakar and Strichartz. [Jayakar and Strichartz, Lemma 1 and Theorem 2](https://arxiv.org/abs/1206.1613)

Here is an explicit uniform Bessel error estimate for the conversion to $P$. Put $y(x)=\sqrt{\pi x/2}J_2(x)$ and $\omega=x-5\pi/4$. The Bessel equation gives $y''+y=15y/(4x^2)$. The leading asymptotics of $J_2$ and its derivative give $y-\cos\omega=o(1)$ and $y'+\sin\omega=o(1)$ at infinity. Integrate the differential equation with these boundary data against the sine kernel to obtain

$$
|y(x)-\cos\omega|\le \frac{15}{4}\int_x^\infty |y(t)|t^{-2}\,dt .
$$

Writing $M_x=\sup_{t\ge x}|y(t)|<\infty$, we obtain $M_x\le1+15M_x/(4x)$. Thus $|y(x)-\cos\omega|\le4/x$ for $x\ge100$. Substitution in the Poisson series and grouping integer vectors by the maximum of their absolute coordinates give, for $2\pi s\ge100$, the following estimate. [Bessel function and derivative asymptotics](https://dlmf.nist.gov/10.17)

$$
\sup_u|V_s(u)-P_u(s)|\le
\frac{4}{2\pi^3s}\sum_{v\ne0}|v|^{-7/2}
\le\frac{4}{2\pi^3s}\,8\sum_{j\ge1}j^{-5/2}
\le\frac{4}{2\pi^3s}\frac{40}{3}.
$$

The finite verification uses the common denominator $q=800$ for $s_*$, $w$, and every sample point at coordinate increments $1/200$ on the three closed chamber walls. For each integer abscissa $x$, an integer square root locates the first and last ordinates with nonnegative weight, and summing their squares gives $q^2 f_{s_*}(u)$ exactly as an integer.

Between two neighboring sample points $a,b$, the value at $u=(1-t)a+tb$ satisfies

$$
 f_s(u)\le(1-t)f_s(a)+t f_s(b)+N_0 t(1-t)|a-b|^2 ,
$$

where $N_0=(2(\lfloor s\rfloor+3)+1)^2$ covers all lattice sites whose weights can be positive anywhere on the walls. Indeed, adding $|u|^2$ to each summand in $f_s$ makes it the maximum of the convex function $|u|^2$ and the affine function $s^2-|p|^2+2p\cdot u$. Its secant bound gives the displayed estimate term by term. Here $|a-b|^2\le2/200^2$. After this uniform interpolation error and both Bessel errors, the three lower bounds on $P_w(s_*)-\sup_u P_u(s_*)$, with $u$ on each wall in the order above, are respectively larger than $0.0336,0.1402,0.0341$. Deducing $1/50$ uses integer and rational arithmetic throughout. [Exact certificate for all mirror centers](check_reflection_centers.py)

## Transfer to maximizing sets

The series for $P$ converges absolutely and uniformly in $(u,s)$. Thus (1) persists with a smaller fixed margin when $u$ is in a fixed open neighborhood of all of $W$, when the comparison center is sufficiently close to $w$, and when the phases of a sufficiently large finite truncation lie sufficiently close to their values at $s_*$. The last condition has positive lower density along $s=R_n$. Indeed the phases along these samples equidistribute in the compact subgroup traced by the continuous real parameter $s$. Each character has average one if its total frequency is zero. At a nonzero frequency the comparison of $\sum_{n\le X} e^{i\lambda\sqrt n}$ to its integral has error $O_\lambda(\sqrt X)$, by integration of the absolute derivative. The integral itself is $O_\lambda(\sqrt X)$ by substituting $t=\sqrt x$. Finally, Haar measure in the compact subgroup is positive on the relatively open phase neighborhood.

Choose a fixed generic center sufficiently close to $w$, so that a full $n$-point disk exists for each $n$ by taking nearest sites. The uniform expansion proves that on the indicated positive lower density of sizes, every circular selection centered in the neighborhood of $W$ loses at least $b n^{3/4}$ squares relative to this full disk for some fixed $b>0$.

Now let $A$ attain the unrestricted maximum on such a size. By the previous stability theorem, up to similarity $A$ lies in the grid and differs from a full $n$-point disk $D$ of center $u$ and radius $r\asymp R_n$ in at most $O(r^{2/3})$ sites. The discrepant sites have radial distance $r+O(r^{-1/3})$ and $S(A)-S(D)=O(r^{4/3})$, including for this particular comparison disk by the equal number of additions and deletions and their uniform score estimates. Since $r^{4/3}=o(n^{3/4})$, its center stays outside the fixed neighborhood of $W$. [Previous stability theorem and count comparison](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/square-disk-stability.md)

The centroid of $A$ is $u+O(r^{-1/3})$. For the full disk, sum either smooth normalized coordinate $(p_j-u_j)/r$ over its lattice sites. The area integral vanishes by symmetry. The weighted disk discrepancy is $O(r^{2/3})$, uniformly in the center, by the previous preprint's weighted Poisson estimate. This gives a centroid error $O(r^{-1/3})$ after restoring the coordinate scale and dividing by $n$. The edits contribute at most $O(r\cdot r^{2/3}/n)=O(r^{-1/3})$ more. [Weighted disk discrepancy](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/swap-stability-near-disks.md)

Any Euclidean isometry preserving $A$ fixes its centroid. It is also a grid isometry. Indeed the filled interior contains neighbors of a lattice site in each positive coordinate direction. The orthogonal linear part carries both coordinate unit vectors to differences of grid points of length one, hence is a signed coordinate permutation. The translation part is integral because at least one grid site maps to a grid site. A nonidentity reflection or rotation would force the centroid into $W$. This contradicts the established center separation. A nonzero translation or glide reflection has no fixed point. Thus $A$ has trivial symmetry group, as asserted. This conclusion about the unrestricted optimum permits an asymmetric full disk to realize it. Whether a full disk does so for almost every cardinality is Munn's separate open problem. [Original conjecture](https://oeis.org/A051602)
