# How many squares fit in a planar domain?

Fix a planar region of area one. Sample square positions using planar area for the initial vertex and planar area for the side vector. A disk maximizes the resulting square count, uniquely up to translation and sets of measure zero. The deficit from the maximum controls the square of the area by which the shape differs from a disk. More generally, a disk maximizes the integral counting copies of any fixed finite pattern on a circle under orientation-preserving similarities.

Kurz, Munn and van der Sanden proposed the disk extremum in §5.1 of their January 2022 manuscript and suggested Steiner symmetrization. Their displayed measure and their lattice asymptotic specify different integrals. We compute both disk values, disprove the displayed numerical inequality for its stated measure, and prove the sharp bound for the integral that gives the lattice asymptotic. The integer extremal problems in Conjectures 5.2 and 5.5 remain separate. [Original definitions, Theorem 5.3 and Conjecture 5.6](https://oeis.org/A051602/a051602_2.pdf)

## Two measures on squares

Write $z$ for the center in the complex plane and $w=r e^{i\theta}$ for the vector from the center to a vertex. Put

$$
F_D(z,w)=\prod_{j=0}^3 {\bf1}_D(z+i^j w).
$$

Use $dA$ for planar Lebesgue measure and $0\le\theta<\pi/2$. The displayed formula in §5.1 uses

$$
H(D)=\int F_D(z,re^{i\theta})\,dA(z)\,dr\,d\theta .
$$

The claimed bound is $c_\square=1/4-1/(2\pi)$. Already the disk $B$ of radius $R=1/\sqrt\pi$ gives a counterexample. For $0\le r\le R$ all centers with $|z|\le R-r$ are admissible in every orientation. Hence $H(B)\ge\pi^2R^3/6=\sqrt\pi/6>c_\square$.

For the exact value, fix the orientation using the disk's rotation symmetry. By its eight reflections and rotations it suffices to use the center sector $0\le y\le x$. There the most distant vertex is $(x+r,y)$, so $0\le r\le\sqrt{R^2-y^2}-x$. Integrating first in $r$ and then in $x$ gives

$$
H(B)=2\pi\int_0^{R/\sqrt2}(\sqrt{R^2-y^2}-y)^2\,dy
=\frac{4\pi R^3}{3}(\sqrt2-1).
$$

In contrast, let $P_\lambda=\lambda D\cap\mathbb Z^2$ for a bounded Jordan-measurable $D$ of positive area. A square is counted four times by specifying an initial vertex $p$ and the side vector $s$ pointing to the next vertex in counterclockwise order. The remaining vertices are $p+is$ and $p+(1+i)s$. In the variables $(z,w)$ take $p=z+w$ and $s=(i-1)w$. The real Jacobian of this change to $(p,s)$ is $|i-1|^2=2$. It follows that the coefficient per $\lambda^4$ for the number of lattice squares is

$$
S(D)=\tfrac12\int_{\mathbb C^2}F_D(z,w)\,dA(z)\,dA(w)
=\int F_D(z,re^{i\theta})\,dA(z)\,2r\,dr\,d\theta .
$$

Indeed, sum the product of the four vertex indicators on the mesh $1/\lambda$ in $(p,s)$. The zero side contributes only $O(\lambda^2)$ terms before scaling. Every other summand represents a counterclockwise traversal. The product is bounded with bounded support, and its discontinuities lie in four inverse images of $\partial D$ under surjective linear maps. These have measure zero by Fubini. The Riemann sums give $\#\mathrm{squares}(P_\lambda)=\lambda^4 S(D)+o(\lambda^4)$ and $|P_\lambda|=\lambda^2|D|+o(\lambda^2)$. The factor $2r$ incorporates both the side-coordinate and polar Jacobians.

## Rearrangement for points on a circle

Let $a_j=e^{i\theta_j}$, with at least two distinct $a_j$, and let $D_j$ be measurable sets of finite area. Write $D_j^*$ for the centered disk of the same area. Then

$$
\int_{\mathbb C^2}\prod_j{\bf1}_{D_j}(z+a_j w)\,dA(z)dA(w)
\ \le\ \int_{\mathbb C^2}\prod_j{\bf1}_{D_j^*}(z+a_j w)\,dA(z)dA(w).
$$

To prove this put $u=z+w$ and $v=i(z-w)$. The real determinant has absolute value $|-2i|^2=4$, and for every real angle $\theta$ one has

$$
z+e^{i\theta}w=e^{i\theta/2}
\big(\cos(\theta/2)\,u-\sin(\theta/2)\,v\big).
$$

Rotate the $j$th set by $-\theta_j/2$. The arguments of the resulting indicators are now linear combinations of $u,v\in\mathbb R^2$ with real scalar coefficients. Theorem 3.4 of Brascamp, Lieb and Luttinger simultaneously rearranges these indicators to indicators of centered disks and increases the integral in the weak sense. Rotation preserves area, so the rearranged sets are exactly $D_j^*$. Reverse the change of variables. Two distinct vertices already give an integrable majorant by a nonsingular change of variables. For unbounded sets one may also truncate first and take increasing limits. A similarity of the reference circle reduces any other finite concyclic pattern to this case. [Brascamp, Lieb and Luttinger, Theorem 3.4](https://doi.org/10.1016/0022-1236(74)90013-5)

Taking the four square vertices and $D_j=D$ yields $S(D)\le S(D^*)$. To compute $S(B)$, let $I=2S(B)$ and designate $A=z+w$ and $A'=z-w$ as opposite vertices. Apart from a null set of ties, exactly one of the four vertices is farthest from the origin. By symmetry restrict to $A$ farthest and multiply the integral by four. This cancels the Jacobian $1/4$ for integration in $(A,A')$.

Fix $A=(t,0)$ with $0\le t\le R$. If $A'=(h,k)$, the squared distances of its two neighboring vertices from the origin are $(t^2+h^2+k^2\pm2tk)/2$. Their distances are at most $t$ precisely when $h^2+k^2+2t|k|\le t^2$, which also ensures $|A'|\le t$. This is a lens cut out by two disks of radius $\sqrt2\,t$ at center separation $2t$. Its area is $(\pi-2)t^2$ by subtracting the two right triangles from the two circular sectors. Thus

$$
I=\int_0^R 2\pi t(\pi-2)t^2\,dt
=\tfrac{\pi}{2}(\pi-2)R^4,\qquad
S(B)=\left(\tfrac14-\tfrac1{2\pi}\right)|B|^2 .
$$

This proves the proposed constant for the lattice interpretation, for every measurable finite-area set. Whether the disk maximizes the literal $H$ with its correct disk value is a different question.

## Uniqueness and quantitative stability

Let $B$ be a disk with $|B|=|D|$. There is an absolute $c>0$ such that

$$
c_\square |D|^2-S(D)\ \ge\ c\,\inf_{t\in\mathbb R^2}|D\mathbin{\triangle}(B+t)|^2 .
$$

It suffices by dilation to take unit area. For the square choose the four real row directions $(1,0),(0,1),(1,-1)/\sqrt2,(1,1)/\sqrt2$, changing the signs of rows and rotating their corresponding sets as necessary. The sets are $D,iD,e^{-i\pi/4}D,e^{i\pi/4}D$. Every pair of rows is independent, so the tuple is nondegenerate in Definition 2.1 of Christ and O'Neill. For their one-dimensional admissibility test in Definitions 2.5–2.6, rescale the four equal half-widths to 1. The four strips cut out a regular octagon. The unit normal to each strip reaches its boundary strictly inside the other three. For the horizontal row at coordinate $t$ near 1 the other three strips cut out the interval $|v|\le\sqrt2-t$, of length $2(\sqrt2-t)$. Its left derivative at 1 is strictly negative. Symmetry gives the same check for every row. This verifies strict admissibility. [Christ and O'Neill, Definitions 2.1–2.7 and Theorems 1.1 and 2.1](https://arxiv.org/pdf/1712.00109)

Their Theorem 2.1 bounds the deficit below by a positive constant times $\Delta^2$, where $\Delta$ is the least possible maximum symmetric-difference error of these four sets to four compatible translates of a common centered ellipse $E$ of area one. The functional differs from theirs by the constant factor $1/8$. To pass from ellipses to disks, the first two sets $D,iD$ show, by the triangle inequality and rotation invariance, that $|E\triangle(iE+t)|\le2\Delta$ for some $t$. The infimum defining $\Delta$ is attained. The centered overlap of $E$ and $iE$ is largest: if $K=E\cap(iE+t)$, central symmetry gives $(K-K)/2\subset E\cap iE$, and Brunn–Minkowski gives $|(K-K)/2|\ge|K|$. Thus $|E\triangle iE|\le2\Delta$.

Let $a,b$ denote the semiaxes of $E$, and take $B$ centered, of radius $\sqrt{ab}$. The two quadratic inequalities for $E\cap iE$ imply $(a^{-2}+b^{-2})|x|^2\le2$. Hence $E\cap iE\subset B$, and equal areas give $|E\triangle B|=2|E\setminus B|\le|E\triangle iE|$. Combining with the translate approximating $D$ yields $\inf_t|D\triangle(B+t)|\le3\Delta$, as required. Equality in the square maximum forces $\Delta=0$, so $D$ agrees almost everywhere with a translated disk.

## The minimum-density version

The same section of the source asks about integrating the minimum of a density over the four vertices. Use the lattice measure, let $f\ge0$ have integral one and support of measure at most one, and put $E_t=\{f>t\}$. By layer cake and Tonelli, the weighted count is $\int_0^\infty S(E_t)\,dt$. This is at most $c_\square\int_0^\infty |E_t|^2\,dt\le c_\square\int_0^\infty |E_t|\,dt=c_\square$. Uniform density on the unit-area disk attains it. Equality forces $|E_t|\in\{0,1\}$ for almost every $t$; nesting and normalization then give $f={\bf1}_E$ almost everywhere for an area-one set $E$. The equality case above makes $E$ a disk up to translation and null sets.

These conclusions concern continuous domains and the leading coefficient of fixed shapes sampled on a dilating square lattice. They give no universal sharp asymptotic bound for arbitrary finite point configurations. [Independent numerical and exact finite checks](check_square_measure.py)
