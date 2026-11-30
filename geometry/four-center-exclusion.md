# A quarter-axis center beats all four half-period centers

There exist a fixed radius $\epsilon>0$, a fixed constant $b>0$ and a positive lower density of integers $n$ for which every $n$-point circular selection centered within $\epsilon$ of $(0,0)$, $(0,1/2)$, $(1/2,0)$ or $(1/2,1/2)$ modulo the square grid has at least $bn^{3/4}$ fewer squares than a competing full $n$-point disk. The comparison holds for arbitrary choices on the outer boundary of the four classes. The competing disk center can be taken in any prescribed neighborhood of $(1/4,0)$. Thus the quarter-turn symmetric and the half-turn symmetric centers are simultaneously excluded, even after allowing a fixed displacement. Both center and displacement are expressed in grid-spacing units.

Use the uniform third-term expansion with the continuous and uniformly convergent function

$$
P_u(s)=\pi^{-2}\sum_{v\in\mathbb Z^2\setminus\{0\}} |v|^{-5/2}\cos(2\pi v\cdot u)\cos(2\pi |v|s-5\pi/4).
$$

Put $w=(1/4,0)$. A direct rational interval certificate shows that at $s_*=638/25$ the gaps $P_w-P_u$ for $u=(0,0),(1/2,1/2),(1/2,0)$ exceed $0.0971,0.5455,0.0659$ respectively. Interchanging the two coordinates gives the same value for the remaining half-period center. In particular every gap is greater than $1/24$. These inequalities include the entire infinite tail.

For completeness the certificate sums over the squared lengths $j\le 196^2$ by enumerating all signed permutations of each nonnegative pair in decreasing order. For a vector $(x,y)$ the center characters in the three competitor classes are $1,(-1)^{x+y},(-1)^x$, and the witness character is $1,0,-1,0$ according to $x$ modulo four. For each length the certificate encloses the square and fourth roots by integer square roots at a common binary denominator $2^{55}$. Machin's arctangent formula gives the enclosing bounds for $\pi$. Reducing the phase in turns before conversion to radians puts it in $[-3.15,3.15]$ radians. Interval evaluation of the degree-24 cosine polynomial has additional absolute error at most $3.15^{26}/26!$. All operations use outward rounding. For an individual profile the discarded terms have absolute value at most

$$
\frac4\pi(1+1/K)^{5/2}(K-1)^{-1/2},\qquad K=196.
$$

Indeed tile the plane by centered unit squares. For a vector $|v|>K$ and a point $x$ in its tile, $|x|\le(1+1/K)|v|$ and $|x|\ge K-1$. Integrating $|x|^{-5/2}$ gives the bound. The code takes twice this error on differences, enlarging $4/\pi$ to $4/3$ and the exponent to $3$. It independently checks the earlier two-center sign witness at $57/5$, giving upper bounds $-0.13066$ and $-0.15380$ for the two quarter-turn-center profiles. [Integer interval checker](check_center_exclusion.py)

The first displayed gaps persist with smaller fixed margins on neighborhoods of the indicated centers because the defining series converges uniformly in $u$ and $s$. For recurrence, fix a common truncation so that its tail for all centers is smaller than one tenth of the margin. In the finite-dimensional torus of the associated radial phases, every sufficiently close return to the point attained at $s_*$ retains the inequalities. For $s=\sqrt{n/\pi}$ these phases equidistribute on the closed subgroup traversed by the real parameter $s$. Indeed each integer character with nonzero combined frequency has average tending to zero, since $\sum_{n\le N}e^{i\lambda\sqrt n}=O_\lambda(\sqrt N)$ for fixed $\lambda\ne0$. The bound follows from comparison to the integral using the integral of the absolute derivative on unit intervals, and from substituting $t=\sqrt x$ in that integral. Constant characters have average one. Haar measure on the subgroup gives every nonempty relative open set positive mass, which proves the positive lower density claim. The uniform error of the third-term expansion is $o(n^{3/4})$. A fixed generic center arbitrarily close to $w$ gives a full disk of each specified cardinality by taking its nearest sites.

The distinction between the center restriction and the unrestricted disk question is essential. Peter Munn's original conjecture permits the disk center to be anywhere. This comparison exhibits full lattice disks beating other disk constructions and leaves exact optimality among all configurations open. [Original conjecture on A051602](https://oeis.org/A051602) · [Disk construction sequence A348469](https://oeis.org/A348469)
