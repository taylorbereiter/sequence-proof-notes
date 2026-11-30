# The asymptotic maximum number of squares spanned by planar points

Let $S(n)$ be the largest number of distinct nondegenerate squares whose vertices belong to a set of $n$ points in the Euclidean plane. The squares may have arbitrary orientation and size. We prove

$$
\lim_{n\to\infty}\frac{S(n)}{n^2}=c,\qquad c=\frac{\pi-2}{4\pi}.
\tag{1}
$$

The lower bound is Peter Munn's lattice disk construction, with the version in Theorem 5.3 of Kurz, Munn and van der Sanden credited to Munn with thanks to Benoît Jubin. That paper gave the upper coefficient $1/8$. Ábrego, Elekes and Fernández-Merchant identified existence of the normalized limit as open for nontrivial similarity patterns. The new part of (1) is the matching upper bound for **arbitrary** finite planar sets in the square case. The exact optimizing configurations at individual sizes, and Munn's Conjecture 5.2 about their frequency, are stronger questions. [Original paper, §1 and §5](https://oeis.org/A051602/a051602_2.pdf) · [The normalized-limit question](https://www.csun.edu/~ba70714/publications/structural.pdf)

For two adjacent vertices $p,q\in\mathbb C$ set $x_0=p$, $x_1=q$, $x_2=q+i(q-p)$, $x_3=p+i(q-p)$. Let $Q(A)$ count ordered pairs $(p,q)\in A^2$ for which all four vertices belong to $A$, including the case $p=q$. Each nondegenerate square has four counterclockwise starting edges, so $Q(A)=4S(A)+|A|$. The map

$$
T(p,q)=(q,q+i(q-p))
$$

cycles the four edges, satisfies $T^4=1$, and preserves Lebesgue measure on $\mathbb C^2$. Its complex determinant is $i$. Write $R=1+i$, so $x_{j+2}=-i x_j+R x_{j+1}$ cyclically.

## 1. A continuous estimate for four edge densities

For measurable planar sets $D_j$ of finite area, we use the sharp inequality

$$
\int_{\mathbb C^2}\prod_{j=0}^3{\bf1}_{D_j}(x_j)\,dA(p)dA(q)
\le 4c\prod_{j=0}^3 |D_j|^{1/2}.
\tag{2}
$$

Here is a derivation. Parametrize the vertices by $x_j=z+i^jw$, with $p=z+w$, $q=z+iw$. Passing from $(z,w)$ to $(p,q)$ has real Jacobian 2. With $u=z+w$, $v=i(z-w)$,

$$
z+e^{i\theta}w=e^{i\theta/2}\big(\cos(\theta/2)u-\sin(\theta/2)v\big).
$$

Absorb the rotations into the sets. The arguments are now real scalar linear combinations of two planar vectors, so the Brascamp–Lieb–Luttinger theorem bounds the integral above by that for four centered disks of matching areas. [Brascamp–Lieb–Luttinger, Theorem 3.4](https://doi.org/10.1016/0022-1236(74)90013-5)

Let $V(t)$ denote the volume in $(z,w)$ cut out by $|z+i^jw|<e^{t_j}$ for four real numbers $t_j$. Its logarithm is concave. Indeed the family $|e^{-\tau_j}(z+i^jw)|<1$ in $(\tau,z,w)\in\mathbb C^4\times\mathbb C^2$ is pseudoconvex: add the squared norm of all variables to the sum of the four plurisubharmonic barriers $-\log(1-|e^{-\tau_j}(z+i^jw)|^2)$ to obtain an exhaustion. Every fiber is bounded and balanced. Its diagonal Bergman kernel at zero is $1/V(\operatorname{Re}\tau)$: circular averaging of a holomorphic function gives its value at zero, Cauchy–Schwarz gives the evaluation bound, and constants attain it. Berndtsson's theorem shows that $-\log V(\operatorname{Re}\tau)$ is plurisubharmonic, hence convex as a function of the real coordinates. Jensen's inequality for the four cyclic shifts of $t$, which leave $V$ unchanged, gives $V(t)\le V(0)\exp(\sum_j t_j)$. [Berndtsson, Theorem 1.1](https://doi.org/10.5802/aif.2223)

For four equal disks of radius $r$, the integral in $(p,q)$ equals $4c(\pi r^2)^2$. For a direct computation, in $(z,w)$ take opposite vertices $a=z+w$, $b=z-w$, a change with absolute real Jacobian 4. By symmetry take $a$ to be the farthest of the four from the disk center and multiply by four, canceling that Jacobian. Ties occur on a null set. Given $a=(t,0)$ with $0\le t\le r$, the admissible $b=(h,k)$ satisfy $h^2+k^2+2t|k|\le t^2$ by the two other corner constraints; this also implies $|b|\le t$. The intersection of the two disks of radius $\sqrt2\,t$ at center separation $2t$ has area $(\pi-2)t^2$. Integrate against $2\pi t\,dt$ and multiply by 2 to return to $(p,q)$. This gives (2), including its constant. [Detailed calculation and mixed inequality](https://github.com/taylorbereiter/sequence-proof-notes/blob/c80ab8ffc29c5de312cd23baabdc19ec847b80a7/geometry/mixed-square-bound.md)

We need (2) with discrete labels. Let $H$ be a countable abelian group with an automorphism $i$ squaring to negation, and put $\Gamma=H\times\mathbb C$ with counting measure times Lebesgue measure, written $dx$. Vertex formulas and $T$ apply componentwise. For any probability density $f$ on $\Gamma$,

$$
\int_{\Gamma^2}\min_{0\le j<4}\big(f(x_j)f(x_{j+1})\big)\,dp\,dq\le 4c .
\tag{3}
$$

In fact the minimum equals $\min(f(x_0),f(x_2))\min(f(x_1),f(x_3))$. Represent the first minimum by a layer-cake integral in $s$ and the second in $t$. Put $a_{g,s}=|\{x\in\mathbb C:f(g,x)>s\}|$. For a fixed ordered label pair $(g,h)$ the opposite ordered labels are $(k,\ell)=(h+i(h-g),g+i(h-g))$. Equation (2) bounds the planar integral at the two levels by $4c\sqrt{a_{g,s}a_{h,t}a_{k,s}a_{\ell,t}}$. The map $(g,h)\mapsto(k,\ell)$ is an involution. After summing over all labels, Cauchy–Schwarz bounds the sum of the square roots by $(\sum_g a_{g,s})(\sum_h a_{h,t})$. Integrating in $s,t$ gives (3) by Tonelli and $\int f=1$.

## 2. Smoothing point sets with controlled expansion along a square grid

Suppose $A$ runs through finite sets of $m\to\infty$ points. Assume that for some nonzero $v$ and integer $L\to\infty$, both allowed to depend on $A$, and a fixed constant $K$,

$$
\big|A+v\{u+iw:u,w\in\mathbb Z,\ |u|,|w|\le L\}\big|\le K m .
\tag{4}
$$

We prove $\limsup Q(A)/m^2\le4c$. Divide by $v$ so $v=1$. Let $H$ be the countable subgroup of $\mathbb C/\mathbb Z[i]$ generated by the residues of $A$ and their quarter turns. Embed $a\in A$ as $([a],a)$ in $\Gamma=H\times\mathbb C$. The embedding respects the four vertex formulas. Let $\mu$ be uniform probability on the embedded set, and $\nu$ the restriction of $\mu\otimes\mu$ to qualifying pairs. Thus $\|\nu\|=Q(A)/m^2$, $\nu\le\mu\otimes\mu$, and $T_*\nu=\nu$ including the degenerate pairs.

On each planar layer use the same half-open dyadic grids with origin zero. For dyadic integer $d\ge1$ let $f_d$ spread the mass in each cell uniformly over its area $d^2$. A unit cell in a layer contains at most one atom, since the layer's atoms lie in a translate of $\mathbb Z[i]$. Consequently $\|f_1\|_2^2=1/m$. At a larger integer scale $d\le L$, each occupied $d$-cell contains $d^2$ positions of that same translated lattice. All of them belong to the enlargement in (4) by reference to any occupied point in the cell. Cells with different labels account for disjoint lattice positions. Hence the measure of the support of $f_d$ is at most $Km$.

For dyadic $\ell\le D$ we have $\|f_\ell-f_D\|_2^2=\|f_\ell\|_2^2-\|f_D\|_2^2$ by cell averaging. Put $b=\lfloor\sqrt{\log_2 L}\rfloor$. Use the successive scales $1,2^b,2^{2b},\ldots,2^{b^2}$. At one adjacent pair $\ell,D$, the squared difference is at most $1/(mb)$. Their supports are contained in the occupied $D$-cells, so

$$
\|f_\ell-f_D\|_1\le\sqrt{K/b},\qquad D/\ell=2^b .
\tag{5}
$$

Set $h=\sqrt{\ell D}$. In the two continuous coordinates of the ordered edge space take the product uniform distribution on two centered squares of side $h$. Average its four pushforwards by $T^j$, $0\le j<4$, to give a probability kernel $J_h$ with zero label displacements. It is $T$-invariant, is supported at coordinate displacement $O(h)$, and changes by $O(|y|/h)$ in $L^1$ under any continuous translation $y\in\mathbb R^4$ of norm $O(h)$. The last assertion follows for a cube by bounding boundary strips, and for each of its four fixed linear images by a change of variables.

Write $M=(\mu\otimes\mu)*J_h$ and $F=f_D\otimes f_D$ as densities on the edge space. They satisfy $\|M-F\|_1=o_K(1)$ as $L\to\infty$. To see this, couple each $\mu$ atom to its uniform $\ell$-cell, keeping its label. Its displacement is $O(\ell)$, so passing to $(f_\ell\otimes f_\ell)*J_h$ costs $O(\ell/h)$ in $L^1$. Passing to $(f_D\otimes f_D)*J_h$ then costs at most $2\sqrt{K/b}$ by (5). Finally, translating a nonnegative $D$-cell histogram by a vector of length $O(h)$ changes it in $L^1$ by at most $O(h/D)$ times its mass, by summing the symmetric differences of the individual cells. Applying this in each factor and averaging removes $J_h$ at cost $O(h/D)$. Both ratios tend to zero.

The density of $\nu*J_h$ is invariant under $T$ and is dominated by $M$ and each of its four cyclic transforms. The transformations preserve the product measure, both on the discrete labels and in the plane. Replacing their minimum by the minimum of the four transforms of $F$ incurs at most $4\|M-F\|_1$ in the integral, since the difference of two minima is bounded by the sum of the four absolute differences. The latter minimum is precisely the integrand in (3). Convolution preserves the mass of $\nu$. Thus $Q(A)/m^2\le4c+o_K(1)$, proving the assertion.

## 3. Which pieces of a large set can share a square?

A sum or difference of sets in this section denotes a Minkowski sum or difference. For a scalar $\lambda$, the notation $\lambda\cdot X$ denotes scalar multiplication of the individual elements of $X$. Write $E(X,Y)$ for the number of equal sums $x+y=x'+y'$ and $E(X)=E(X,X)$. We use Cauchy–Schwarz in the form $E(X,Y)\le\sqrt{E(X)E(Y)}$, by counting equal differences, and $E(X)\le |X|^3$.

Consider any sequence of $n$-point sets with $n\to\infty$ on which $Q(A)/n^2$ tends to its limsup. Fix $\epsilon>0$. Split each set into disjoint pieces $C_1,\ldots,C_k$ and a remainder $Z$ with the following properties:

* $k$ is bounded in terms of $\epsilon$; each $|C_j|\gg_\epsilon n$ and $|C_j-C_j|\ll_\epsilon n$.
* $E(Z)\le\epsilon n^3$.

Indeed, while the remaining set $W$ has $E(W)>\epsilon n^3$, it has $|W|\ge\epsilon^{1/3}n$ and $E(W)\ge\epsilon |W|^3$. The Balog–Szemerédi–Gowers theorem extracts a subset of size $\gg_\epsilon n$ and difference set of size $O_\epsilon(n)$. Remove it and repeat; the extracted pieces are disjoint. [Balog–Szemerédi–Gowers in this difference-set form](https://doi.org/10.1007/s00493-024-00092-5)

The ordered squares meeting $Z$ number at most $4\epsilon^{1/4}n^2$. With $x_0\in Z$, the equation $x_2=-ix_0+Rx_1$ has at most $\sqrt{n E(-i\cdot Z,R\cdot A)}$ solutions with $x_1,x_2\in A$, by Cauchy–Schwarz on its sum representations. Dilations preserve self-energy, giving the asserted bound by a union over four cyclic positions.

Pass to a subsequence with fixed $k$. For each of the finitely many ordered four-tuples of piece indices, take a further common subsequence on which its square count divided by $n^2$ converges. Counts tending to zero contribute $o_\epsilon(n^2)$ in total for this subsequence. The following equivalence relation concerns sequences of sets along this same subsequence. Write $X\sim Y$ when $|X-Y|=O(n)$ for the sets under discussion. All have size comparable to $n$ and self-difference of size $O(n)$; the constants may depend on the fixed subsequence and on $\epsilon$. This is an equivalence relation by Ruzsa's triangle inequality

$$
|X-Z|\,|Y|\le |X-Y|\,|Y-Z| .
$$

It is invariant under simultaneous multiplication by any fixed nonzero scalar. For any such small-difference set $X$, each fixed iterated sum or difference of copies of $X$ has cardinality $O(n)$ by Plünnecke–Ruzsa. In particular $X\sim-X$, $X\sim 2\cdot X$ and $X\sim-4\cdot X$. To see the stated cardinality bounds directly from the standard inequality, use $|X+(-X)|=O(n)$ as the small sumset and take fixed sums and differences of the summand $-X$. [Petridis, Plünnecke–Ruzsa inequalities](https://arxiv.org/abs/1101.3507)

Multiplication by $R$ acts on the classes generated by $R^a\cdot C_j$. Since $R^4=-4$, this action permutes a finite set of classes in cycles of orders $1,2,4$. If an ordered four-tuple of pieces gives a positive limiting square count divided by $n^2$, its four classes occur successively around one such cycle. To prove this, choose any adjacent positions with pieces $P,Q$, and examine the vertex after them. Among at most $n$ choices of its value there is some $s$ allowing $\gg n$ representations $s=-ip+Rq$. Distinct ordered pairs in this position determine the entire square, so they give distinct representations. Put $X=-i\cdot P$, $Y=R\cdot Q$, $I=X\cap(s-Y)$. Then $|I|\gg n$. Ruzsa's inequality gives

$$
|X+Y|\le\frac{|X-I|\,|I+Y|}{|I|}
\le\frac{|X-X|\,|Y-Y|}{|I|}=O(n).
$$

It follows that $Q\sim(i/R)\cdot P=(R/2)\cdot P\sim R\cdot P$. Apply this at each of the four positions. This implication only uses tuples with positive limiting counts; it requires no converse.

A cycle of order two is impossible. If $X\sim R^2\cdot X$, then $R^2=2i$ yields $X\sim i\cdot X$. We explain why this implies $X\sim R\cdot X$. With $X$, $-X$, $i\cdot X$ and $-i\cdot X$ all equivalent, their union $B$ has $|B-B|=O(n)$ by summing pairwise cross-difference sizes. Every fixed iterated difference or sum of $B$ has size $O(n)$. Because $R\cdot X\subset X+i\cdot X\subset B+B$, this gives $|X-R\cdot X|=O(n)$, as required.

Within a cycle of order four the union of the pieces in its $j$th class has size $m_j$ (possibly zero). Write $m=\sum_{j=0}^3m_j$. For a fixed starting class consider all qualifying ordered squares following the required class order. At each of the four adjacent edges an ordered pair determines the whole square, so their number is at most $\min_j m_jm_{j+1}\le m^2/16$. The last inequality follows by bounding the minimum by the geometric mean of the four products and then applying the arithmetic–geometric mean inequality to the $m_j$. Summing over the four possible starts gives at most $m^2/4$. Here $1/4<4c$, since $\pi>8/3$.

## 4. Cycles of order one contain a large square grid after addition

Let $U$ be the union of pieces in a class fixed by $R$, and put $m=|U|$. All the pieces in this class and their quarter turns and negatives are equivalent: multiplication by $i=R^2/2$ preserves the class. Form $B=U\cup iU\cup(-U)\cup(-iU)$. The cross-difference bounds between its finitely many pieces imply $|B-B|=O(m)$ since $m\gg_\epsilon n$. It is symmetric and invariant under $i$, so in particular $|B+B|=O(m)$.

The Freiman–Green–Ruzsa theorem for torsion-free abelian groups gives a proper generalized arithmetic progression $P$ containing $B$, with bounded rank and size $O(m)$. The additive subgroup of $\mathbb C$ generated by $B$ has no nontrivial finite subgroup, so there is no finite subgroup factor in the theorem. As $|P|\ge m\to\infty$, a longest coordinate has length tending to infinity. Denote its nonzero generator by $v$ and let $J=\{jv: j\in\mathbb Z,\ |j|\le L\}$ with $L$ equal to that length minus one. The expanded progression satisfies $|P+J-P|=O(m)$ by bounding each coordinate range by at most four times its original length; properness gives the original product of lengths $|P|$. Also $|B+J|=O(m)$ by the same coordinate count. Since $iB=B$, $|B+iJ|=|B+J|$. Ruzsa's triangle inequality, with intermediate set $B$, now gives

$$
|U+J+iJ|\le |B+J+iJ|
\le \frac{|B+J-B|\,|B+iJ|}{|B|}=O(m).
$$

This is (4), with long axes in the same scale and some constant fixed along the subsequence. Section 2 gives $Q(U)\le(4c+o(1))m^2$. [Green and Ruzsa, Freiman's theorem in an arbitrary abelian group](https://arxiv.org/abs/math/0505198)

## 5. Conclusion

Apart from the $4\epsilon^{1/4}n^2$ allowance for the remainder and the $o_\epsilon(n^2)$ from zero-limit tuples, all nondegenerate or degenerate qualifying pairs follow one of the cycles just analyzed. Each cycle of total size $m$ contributes at most $(4c+o(1))m^2$, with a uniform $o(1)$ across the finitely many cycles along the chosen subsequence. The cycles partition the pieces; thus $\sum m^2\le n^2$. The original limsup is unchanged by passage to this subsequence, and hence it is at most $4c+4\epsilon^{1/4}$ for the ordered count. Let $\epsilon$ tend to zero, remove the $n$ degenerate pairs, and divide by four. Together with the lattice disk lower bound this proves (1).

There is also a structural consequence. For each $0<\eta<1$ there exist $\delta>0$, $K<\infty$ and $n_0$ such that every set $A$ of $n\ge n_0$ points with $S(A)\ge(c-\delta)n^2$ contains a subset $U$ of size at least $(1-\eta)n$ for which $B=\bigcup_{j=0}^3 i^j U$ satisfies $|B+B|\le Kn$. To prove this, suppose the statement fails and take counterexamples with $n\to\infty$, $\delta\to0$ and proposed $K\to\infty$. If every fixed class has mass at most $(1-\eta)n$, the contributions of all cycles together are at most $\max\{4c(1-\eta),1/4\}n^2+o(n^2)$, by summing each mass times this common bound per point. The coefficient is strictly smaller than $4c$. Choose $\epsilon$ so that the remainder allowance is smaller than that gap. On the subsequence from §3 some fixed class must then have size greater than $(1-\eta)n$ for all sufficiently large $n$. Its signed rotated union has sumset size $O(n)$ by §4, uniformly among the finitely many fixed classes on that subsequence, a contradiction.

## 6. A finite exception to the circular construction

Conjecture 5.1 of Kurz, Munn and van der Sanden asks whether some maximum at **every** size is realized by taking all lattice points strictly inside a circle and any desired subset of its boundary. At $n=452$ the answer is negative. The set

$$
D=\{(x,y)\in\mathbb Z^2:(16x-5)^2+(16y-6)^2\le36637\}
$$

has 452 points and 18,453 squares. Removing $(-5,11)$ destroys 83 squares. Adding $(12,3)$ to the remaining set creates 84, giving 18,454 squares on 452 points. An exhaustive certificate gives an upper bound of 18,453 for every 452-point circular selection, including every choice among ties.

Here is the finite reduction. If a circular selection $A$ occurs at any center, its possible centers form the nonempty intersection of the closed half-planes $|u-a|\le|u-b|$ for $a\in A$, $b\in\mathbb Z^2\setminus A$. This intersection is bounded, by using four omitted points sufficiently far in opposite coordinate directions from a fixed member of $A$. On the bounded region just obtained all but finitely many omitted points give redundant constraints. At an extreme point of the resulting polygon (allowing segments and singletons), two linearly independent comparisons are tight. Both equalities must occur at the common farthest included and nearest excluded distance. The same selection therefore occurs on a circle passing through at least three lattice sites at the 452nd distance.

By symmetry put the center in $0\le u_y\le u_x\le1/2$. The 452nd lattice distance at zero is $\sqrt{145}$, and this order statistic changes by at most $|u|$ under translation. Thus all possible tied sites have norms within $\sqrt2$ of $\sqrt{145}$. Enumerate the 404 sites with norms in $[10,15]$, which contains that full interval, and solve rationally for their triple circumcenters in the fundamental triangle. Of 27,048 distinct triple centers, 281 have at least three sites at the 452nd distance. Taking the full interior and enumerating subsets at the boundary yields 5,584 choices, including repetitions. Count the squares by testing the two completed vertices of each diagonal and identifying the pair of diagonals of each square. The largest resulting count is 18,453. This finite disproof does not determine $S(452)$ itself. [Certificate, full reduction and reproduction instructions](https://github.com/taylorbereiter/sequence-proof-notes/blob/v2026.11.30.10/geometry/circle-counterexample-452.md)

Equation (1) gives an asymptotic, with no effective rate stated. Whether full lattice disks are exactly optimal for almost every integer $n$ (Conjecture 5.2), and how closely nearly optimal sets must resemble disks geometrically, remain open. The result is an AI-assisted research manuscript directed and released by @taylorbereiter. Internal proof checks and reproducible finite calculations accompany it; external specialist review and worldwide priority are unverified.
