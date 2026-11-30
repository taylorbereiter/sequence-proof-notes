# A local inverse theorem for square-rich lattice disks

Write $S(A)$ for the number of nondegenerate squares on a finite planar set $A$, with all orientations and sizes allowed. Call $A$ stable under a single exchange if replacing one point by any new point never strictly increases $S(A)$. Every exact maximizer has this property. Take the square lattice to have spacing one; other square lattices follow by a similarity. An $n$-point disk means all lattice sites in some disk, with no omissions. Write

$$
k(A)=\min_{D:\ |D|=|A|}|A\setminus D|,
$$

where the minimum is over these lattice disks, including arbitrary centers, and write $n=|A|$. A generic fixed center has distinct distances to all lattice sites, so there are candidates for every $n$.

**Theorem.** There are absolute $\eta>0$, $C<\infty$ and $n_0$ such that any stable $n$-point set with $n\ge n_0$ and $k(A)\le\eta n$ lies in the lattice and satisfies $k(A)\le C n^{1/3}$. There is a closest disk $D$ such that every point of $A\mathbin\triangle D$ lies within $C n^{-1/6}$ of its circumference.

Thus exact maximizers must either differ from every disk in a positive fraction of the points or differ from some disk only in a shrinking annulus. This is a conditional geometric refinement of the asymptotic square-count theorem. Neither the existence nor the frequency of exact full-disk maximizers follows from this assertion. [Original discrete conjectures §5](https://oeis.org/A051602/a051602_2.pdf)

## The score of a point in a disk

For any $P$ and candidate $p$, occupied or not, let $F_P(p)$ count squares with vertex $p$ whose other three vertices belong to $P$. Two specified distinct points belong together to at most three squares: one using them as opposite corners and two using them as adjacent corners. Consequently adding or removing $m$ sites changes $F_P(p)$ by at most $3m$. If $A$ is stable, for every occupied $p$ and unoccupied $q$,

$$
F_A(p)\ge F_{A}(q)-3 . \tag{1}
$$

Indeed removing $p$ changes the candidate score at $q$ by at most three.

Let $D$ be a full disk of center $u$ and radius $R$. Gaps between distances permit choosing a radius with no boundary sites without changing $D$. For a lattice candidate $p$ at distance $r$ from $u$, the opposite vertex $q$ ranges over a translate of the index-two lattice $(1+i)\mathbb Z[i]$: the two adjacent corners $(p+q\pm i(p-q))/2$ are integral precisely when $p,q$ have the same parity modulo $1+i$. Translate and rotate coordinates so $u=0$, $p=(r,0)$. The region of permissible opposite corners is

$$
\Omega_R(r)=\{(x,y):x^2+y^2\le R^2,\ x^2+(|y|+r)^2\le2R^2\}.
$$

These inequalities test the other three vertices. Exclude the degenerate pair $q=p$ if present. The region decreases with $r$. Uniformly for $9R/10\le r\le11R/10$ its area determines the candidate score with error $O(R^{2/3})$:

$$
F_D(p)=\tfrac12|\Omega_R(r)|+O(R^{2/3}).
\tag{2}
$$

The same estimate holds for counting lattice points in all translated disks of comparable radii, without the factor $1/2$ for the full lattice. Here and below we take $R\ge2$. A proof including the weighted disk estimate used later is given below.

Put $d_0=(\pi-2)R^2/2$. At $r=R$ the first disk constraint in $\Omega$ is redundant, and the other two disks are a lens of area $(\pi-2)R^2$. For $r\ge R$ its exact area is $2(a^2\arccos(r/a)-r\sqrt{a^2-r^2})$, $a=\sqrt2R$, of derivative $-4\sqrt{a^2-r^2}$. For $r=R-t<R$ with $0<t\le R/10$, the part of that lens outside the disk $|q|\le R$ has area $O(t^2)$. Indeed there $2r|y|\le R^2-r^2$, hence $|y|=O(t)$, and $R^2<x^2+y^2\le 2R^2-r^2=R^2+O(Rt)$ then gives $\big||x|-R\big|=O(t)$. Thus in either direction near the boundary,

$$
F_D(p)=d_0-2R(r-R)+O\big((r-R)^2+R^{2/3}\big).
\tag{3}
$$

Fix a sufficiently small absolute $\gamma>0$. Monotonicity of the regions in $r$, with their orientation held fixed, extends the comparison outside $|r-R|\le\gamma R$. One can bound from below the score deeper inside by counting $\Omega_R((1-\gamma)R)$ in its appropriate oriented, translated parity lattice, and from above the score farther outside using $\Omega_R((1+\gamma)R)$. This gives absolute $c_0,C_0>0$ such that for lattice sites at radii $r_-\le R\le r_+$,

$$
F_D(p_-)-F_D(p_+)\ge
c_0 R\big((R-r_-)+\min(r_+-R,R)\big)-C_0 R^{2/3}.
\tag{4}
$$

In particular the minimum score of an occupied disk point is at least $d_0-O(R^{2/3})$.

## A first localization

We argue on sequences with $k=k(A)=o(n)$, taking a closest $D$. Then $n=\pi R^2+O(R^{2/3})$. If $A$ contains an off-lattice $y$, every incident square in $A$ has at least one other off-lattice point: any three lattice vertices of a square force the fourth into the lattice. Thus $F_A(y)\le3(k-1)$. After removing $y$, restoring a missing $x\in D\setminus A$ creates at least $F_D(x)-3k$ squares with lattice vertices. This contradicts stability for all sufficiently large $n$. Hence $A$ is contained in the lattice.

The $k$ deletions and additions give $|F_A(p)-F_D(p)|\le3k$ for each $p$: there are at most $3k$ losses and at most $3k$ gains. Combine (1) and (4) for every missing $x$ and added $y$. If $k>0$, every edited site is in

$$
\big||p-u|-R\big|\le C_1\big(k/R+R^{-1/3}\big).
\tag{5}
$$

Indeed the minimum in (4) is unsaturated for large $n$, since $k=o(R^2)$. When $k=0$ the claim is empty. In particular a single strictly improving exchange from a full disk must have its two sites within $O(R^{-1/3})$ of the boundary, by applying (4) directly to its score gain.

## The distribution of sites in a thin annulus

In the rest of the proof suppose, for contradiction, that $k/R^{2/3}\to\infty$. Put $d=k/R$, so $d/R\to0$ and $R^{-1/3}=o(d)$. For all lattice sites in a fixed expanded strip use coordinates

$$
\theta=\arg(p-u)\in\mathbb R/(2\pi\mathbb Z),\qquad z=(|p-u|-R)/d .
$$

For every fixed $T>0$ the measure assigning mass $1/k$ to every site with $|z|\le T$ converges weakly to $d\theta\,dz$ on the cylinder $\mathbb T\times[-T,T]$. Here $d\theta$ is ordinary angular length. To check this, first test a smooth angular function times an interval $a\le z\le b$. Use the difference of two angularly weighted disk counts at radii $R+ad$ and $R+bd$. Choose a smooth radial cutoff identically one near radius $R$ and zero near the origin, both on the scale $R$. The weighted estimates below give error $O_\phi(R^{2/3})=o(k)$. Their integrals in polar coordinates give $k(b-a)\int\phi(\theta)d\theta+o(k)$. Endpoints have normalized mass tending to zero, by sandwiching in an enlarged strip. Approximation proves the stated weak convergence. This also implies uniform smallness of the mass in short angular arcs of varying centers as the length tends to zero, by compactness of the circle.

Define the signed angular measure $\mu_n$ by placing $1/k$ at the angle of each added point and $-1/k$ at the angle of each deleted point. Its total mass is zero, its variation at most two. By (5), all its sites lie in a fixed strip. Pass to a subsequence on which it converges weakly to $\mu$. The strip limit dominates the variation on angular sets, so $\mu$ has bounded density. Moreover for $H(\alpha)={\bf1}_{\{|\alpha|_{\mathbb T}<\pi/2\}}$ the functions $H*\mu_n$ converge uniformly to $H*\mu$. Indeed interval indicators are approximable by continuous cutoffs, uniformly over translated intervals by the small-arc property just proved. The limit is continuous.

## Changes in the score

For every lattice candidate with $|z|\le T$, uniformly,

$$
\frac{F_A(p)-d_0}{k}=-2z+(H*\mu)(\theta)+o(1).
\tag{6}
$$

The unperturbed term follows from (3) since $d^2=o(k)$. For a fixed candidate $p$ let $c_D(p,t)$ count squares through $p,t$ whose other two vertices lie in $D$, with $c_D(p,p)=0$. Expand the three membership indicators at the vertices other than $p$, about their values for $D$. The linear term of $F_A(p)-F_D(p)$ is

$$
\sum_{t\in A\triangle D}\sigma_t c_D(p,t),
$$

where $\sigma_t=1$ for an addition and $-1$ for a deletion. The error is bounded by an absolute constant times the number of squares through $p$ containing at least two other edited sites. This bound may count squares with their fourth site outside both sets, which only weakens the estimate.

Outside small angular neighborhoods of $\theta+j\pi/2$, $j=0,1,2,3$, one has $c_D(p,t)=H(\theta-\arg(t-u))$ for all sufficiently large $n$, uniformly over the fixed strip. To see this, rescale the disk to the unit disk, with limiting sites $p=1$ and $t=e^{i\phi}$. The two adjacent-vertex constructions have squared radii $3-2(\cos\phi+\sin\phi)$ and $3-2(\cos\phi-\sin\phi)$ respectively, equal at the two remaining vertices of each construction. Thus exactly one of the two constructions works when $0<|\phi|<\pi/2$, and neither works when $\pi/2<|\phi|<\pi$. Adjacent completions always preserve the lattice. The diagonal construction with two distinct unit-radius endpoints can have both other corners in the disk only when the endpoints are antipodal; this also follows from the formula for $\Omega_R$. Strict inequalities away from the exceptional angles persist uniformly by compactness.

For a square through $p$ containing two further edited sites, after rescaling, three vertices approach the unit circle. Every subsequential limit either collapses or is a square inscribed in that circle, since three distinct square vertices determine its circumcircle. Thus the other edited sites in such a square can only have angles tending to $\theta+j\pi/2$, uniformly as above. Each candidate and each distinct edited site participate jointly in at most three squares, so the total nonlinear error is $o(k)$ by the angular smallness estimate. The same estimate handles the linear contribution at exceptional angles. This proves (6).

## Stability fixes the boundary up to translation

Let $\lambda_n=\min_{p\in A}F_A(p)$ and $\tau_n=(d_0-\lambda_n)/k$. By (3), (5), the lower bound inside the disk, and $|F_A-F_D|\le3k$, the numbers $\tau_n$ are bounded; for the upper bound on $\lambda_n$ use any added site. Pass to a subsequence with $\tau_n\to\tau$ and put

$$
g(\theta)=\tfrac12\big(\tau+(H*\mu)(\theta)\big).
$$

Every occupied site has score at least $\lambda_n$. Every unoccupied site has score at most $\lambda_n+3$ by (1). Accordingly (6) forces all sites of the strip with $z<g(\theta)-o(1)$ to be occupied and all with $z>g(\theta)+o(1)$ to be unoccupied. More precisely one can take a uniform error tending to zero in both inclusions. Enlarge $T$ in (6) to exceed both $\sup|g|+1$ and the localization constant. The cylinder count converges to area, and the graph of continuous $g$ has cylinder measure zero. Subtracting the original occupancy $z\le0$ shows

$$
d\mu(\theta)=g(\theta)\,d\theta,\qquad \int_{\mathbb T}g=0 .
$$

Integrating the equation for $g$ gives $\tau=0$. On a Fourier mode $e^{im\theta}$ with $m\ne0$, convolution by $H$ in ordinary angular measure has multiplier $2\sin(m\pi/2)/m$. The multiplier equals two only at $m=\pm1$. Since $2g=H*g$ and $g$ is continuous and real, $g(\theta)=a\cos\theta+b\sin\theta$.

Take a generic center $u'=u+d(a,b)+o(d)$ and the $n$ nearest lattice sites. This is a full disk $D'$ of radius $R'=R+O(R^{-1/3})=R+o(d)$ by the uniform disk count at the two centers. Its radial boundary in the old scaled coordinates converges uniformly to $z=g(\theta)$, by the cosine formula and $d/R\to0$. It agrees with $A$ away from the fixed strip and, within it, disagrees only in a shrinking neighborhood of that graph. The lattice measure convergence yields $|D'\triangle A|=o(k)$, contradicting that the original closest disk had $|D\triangle A|=2k$. This precludes any sequence with $k=o(n)$ and $k/n^{1/3}\to\infty$.

The uniform constants in the theorem now follow by contradiction: if they did not exist one could choose counterexamples with $n\ge j$, $k\le n/j$ and either an off-lattice point or $k>j n^{1/3}$. The first localization excludes the former and the compactness argument excludes the latter. Finally insert $k=O(n^{1/3})$ in (5) to obtain the shrinking annulus conclusion.

There are consequently at most $\exp(O(n^{1/3}))$ such stable configurations of size $n$ up to translations of the lattice. To see this, put $R_0=\sqrt{n/\pi}$, translate the center into the fundamental unit square, and approximate it on a mesh of spacing $R_0^{-1/3}$. There are $O(R_0^{2/3})$ choices of mesh center. The true radius is $R_0+O(R_0^{-1/3})$, uniformly by the disk discrepancy. For any single mesh center, only a fixed-width multiple of $R_0^{-1/3}$ around radius $R_0$ is undecided. This annulus contains $O(R_0^{2/3})$ sites by applying the disk discrepancy at both radii (expand it slightly for boundary sites). Every configuration in question is determined by a subset of these sites. The constants in this reduction are existential.

## The centered Hausdorff metric of Conjecture 5.5

The source uses the reference set $D_n=\mathbb Z^2\cap B(0,\sqrt{n/\pi})$ and sums the Hausdorff distances of the occupied and unoccupied sites. The theorem above conditionally gives both distances at most $\sqrt2$ for all sufficiently large $n$. More precisely, suppose a sequence of stable sets is within $o(n)$ changes of full $n$-point disks in square lattices that may vary with $n$. Apply a similarity to each so its lattice is $\mathbb Z^2$. Translate the resulting configuration by a lattice vector so a closest disk has center $u$ in $[-1/2,1/2]^2$. Set $R_0=\sqrt{n/\pi}$. Uniform disk discrepancy gives $|R-R_0|=O(R^{-1/3})$, and $|u|\le1/\sqrt2$. The shell conclusion therefore gives the inclusions of lattice sites

$$B(0,R_0-b_n)\cap\mathbb Z^2\ \subseteq\ A\ \subseteq\ B(0,R_0+b_n)\cap\mathbb Z^2,\qquad b_n=1/\sqrt2+O(n^{-1/6}).$$

For $|x|=R_0+O(1)$, let $e$ be a diagonal unit-grid step whose coordinates have the signs of those of $x$ (either sign at a zero coordinate). Its length is $\sqrt2$, and $|x\pm e|=|x|\pm(|x_1|+|x_2|)/|x|+O(1/R_0)$, uniformly. Hence its inward or outward radial displacement is at least $1-O(1/R_0)>b_n$. For a point of $A\setminus D_n$, the inward step lands in $D_n$ and the outward step lands outside $A$. For a point of $D_n\setminus A$, the inward step lands in $A$ and the outward step lands outside $D_n$. These four implications give the asserted Hausdorff bounds. An unconditional upgrade requires the initial $o(n)$-edit hypothesis for optimizers. The proof gives the sharp stated numerical upper bound only from some $n$ onward and makes a separate, moving-center assertion about symmetric difference. [Conjecture 5.5](https://oeis.org/A051602/a051602_2.pdf)

## Lattice estimates used in the proof

For completeness the estimates above use the classical smoothing argument for curved boundaries. On the unit scale consider a disk of radius in a fixed compact subinterval of $(0,\infty)$, or the intersection in (2) rescaled by $R$. In the latter family the origin is inside a fixed ball contained in every region, and the boundary consists of a bounded number of circular arcs with their radii bounded above and below. For any fixed smooth amplitude $\psi$ with bounded derivatives on a neighborhood of these domains,

$$
\left|\int_K \psi(x)e^{-2\pi i\xi\cdot x}\,dx\right|
\ \ll_\psi (1+|\xi|)^{-3/2}.
$$

Two integrations by parts in the $\xi$ direction reduce the first boundary term to circular arc integrals times $O(|\xi|^{-1})$, with the remaining terms $O(|\xi|^{-2})$. A circle phase has either its first derivative bounded away from zero or its second derivative bounded away from zero, after dividing by $|\xi|$ and splitting into a fixed number of intervals. The first derivative integration-by-parts estimate or van der Corput's second derivative estimate bounds each arc integral by $O_\psi(|\xi|^{-1/2})$, uniformly in arc endpoints and frequency direction. This argument allows translations, rotations and uniformly bounded small homotheties of the shapes.

Convolve at physical radius $h=R^{-1/3}$ with a nonnegative smooth unit-mass bump. For the constant amplitude, the sums of the mollified indicators of $(1\pm Ch/R)RK$ bound the raw sum from above and below using the common inradius. The zero frequencies differ by $O(Rh)$. For a nonnegative smooth weight $\psi((x-u)/R)$ at radius comparable to $R$, the analogous comparison changes the weight at most $O_\psi(h/R)$ per site, hence the total by $O_\psi(Rh)$ since a bounded multiple of the radius-$R$ disk contains $O(R^2)$ sites. Signed weights follow by differences of nonnegative weights. After Poisson summation, absolute summation of the nonzero frequencies gives

$$
O_\psi\left(R^{1/2}\sum_{\xi\in\Lambda^*\setminus\{0\}}
|\xi|^{-3/2}(1+h|\xi|)^{-3}\right)
=O_\psi(R^{1/2}h^{-1/2})=O_\psi(R^{2/3}).
$$

The area errors are of the same order. Both lattices here are fixed up to rotation and translation, of covolume one or two. This proves (2) and the weighted disk estimates. The checker verifies the finite parity-lens, angular interaction and score-variation formulas. The asymptotic square-count constant and the finite counterexample at 452 are established in the preceding preprint. [Exact checks](check_swap_stability.py) · [Previous square-count results](https://github.com/taylorbereiter/sequence-proof-notes/releases/tag/v2026.11.30.10)
