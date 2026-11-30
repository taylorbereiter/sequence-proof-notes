# The macroscopic shape of nearly optimal square configurations

Let $c=(\pi-2)/(4\pi)$. Suppose $A_n$ consists of $n$ distinct planar points and its square count satisfies $S(A_n)/n^2\longrightarrow c$. There exist centers $z_n\in\mathbb C$ and radii $r_n>0$ such that the empirical probability measures of $(A_n-z_n)/r_n$ converge weakly to normalized area on the unit disk. This applies to the full sequence without an assumption on its diameter, spacing, lattice representation or initial weak limits. Outlying points of vanishing proportion may be arbitrarily distant.

The result concerns the distribution of points on the scale of the configuration. It leaves open the frequency with which a full lattice disk is an exact optimizer at a specified cardinality. We use the mixed square inequality, the bounded-doubling structure theorem for nearly extremal configurations, and the square-count stability theorem for individual planar sets. [Asymptotic maximum and structure theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/84396c3ca54cb8479e41bd10d69cb5db8b2fd0a9/geometry/maximum-square-asymptotic.md) · [Mixed inequality](https://github.com/taylorbereiter/sequence-proof-notes/blob/c80ab8ffc29c5de312cd23baabdc19ec847b80a7/geometry/mixed-square-bound.md) · [Stability for planar sets](https://github.com/taylorbereiter/sequence-proof-notes/blob/42ccd10e10f756b5a589920d8da041f5b903d948/geometry/squares-in-a-planar-domain.md)

For adjacent vertices $p,q$ write $x_0=p$, $x_1=q$, $x_2=q+i(q-p)$ and $x_3=p+i(q-p)$. Let $T(E_0,E_1,E_2,E_3)$ be the planar area integral over $(p,q)$ of the four respective indicators. In particular $T(E,E,E,E)=4S(E)$ in the continuous normalization of the linked results. Write $B_r$ for the centered radius-$r$ disk.

## Alternating radii

There is an absolute $\gamma>0$ such that for all $r,s>0$,

$$
\frac{T(B_r,B_s,B_r,B_s)}{|B_r||B_s|}
\le 4c-\gamma\min\{1,|\log(r^2/s^2)|^2\}.
\tag{1}
$$

Use $x_j=z+i^jw$. With $u=z+w$, $v=i(z-w)$, the two opposite constraints at indices $0,2$ become $|u|,|v|<r$. Those at indices $1,3$ are $|u-v|,|u+v|<\sqrt2 s$. The real Jacobian gives $dA(p)dA(q)=\tfrac12dA(u)dA(v)$. On the unit sphere in $\mathbb C^2$ with normalized angular measure put

$$
a=\big||u|^2-|v|^2\big|,\qquad b=\big|2\operatorname{Re}(u\bar v)\big|.
$$

The pair $(a,b)$ has density $2/(\pi\sqrt{1-a^2-b^2})$ in the positive quarter of the unit disk. Indeed, under the uniform measure on the three-sphere the squared radius $|u|^2$ is uniform in $[0,1]$ and the argument difference of $u,v$ is independently uniform. These facts follow by polar coordinates in each complex variable. Thus $(|u|^2-|v|^2,2\operatorname{Re}(u\bar v),2\operatorname{Im}(u\bar v))$ is uniform on the two-sphere (uniform height and azimuth). Projection of its two hemispheres and then taking absolute coordinates gives the stated density.

Along such a ray the maximal squared radius is $2\min(r^2/(1+a),s^2/(1+b))$. The unit four-ball has volume $\pi^2/2$, so the normalized integral on the left of (1) equals

$$
F(t)=\mathbb E\min\left\{\frac{e^t}{(1+a)^2},\frac{e^{-t}}{(1+b)^2}\right\},
\qquad t=\log(r^2/s^2).
$$

The equal-disk calculation gives $F(0)=4c=1-2/\pi$. We use the established joint log-concavity in the logarithms of the four disk radii, derived from Berndtsson's Theorem 1.1 in the mixed inequality linked above. Thus $F$ is log-concave by taking radii $e^{t/4},e^{-t/4}$ alternately. Symmetry makes $F$ even, hence nonincreasing on $[0,\infty)$.

Define the symmetric measure $\omega$ as the pushforward of $d\mathbb P/((1+a)(1+b))$ by $z=\log((1+a)/(1+b))$. Then $F(t)=\int e^{-|t-z|}\,d\omega(z)$. For $|z|\le1/100$ and $1/32\le a\le1/2$, the value $b=(1+a)e^{-z}-1$ is positive and $a^2+b^2<1$. Since $|db/dz|=1+b$, $\omega$ has a density on this interval bounded below by

$$
\frac2\pi\int_{1/32}^{1/2}\frac{da}{1+a}\ \ge\ \frac5{8\pi}.
$$

The measure has no atom at zero since $a=b$ has planar measure zero. By symmetry and splitting the kernel at $z=t$, for $0\le t\le1/100$ we get

$$
F(t)=F(0)\cosh t-2\int_0^t\sinh(t-z)\,d\omega(z)
\le F(0)-\left(\frac{13}{4\pi}-1\right)(\cosh t-1).
$$

The coefficient is positive. Inequality (1) now follows from $\cosh t-1\ge t^2/2$ and monotonicity beyond $t=1/100$.

## Stability for planar probability densities

For $f\ge0$ of integral one in the plane define

$$
\Phi(f)=\int_{\mathbb C^2}\min_{0\le j<4} f(x_j)f(x_{j+1})\,dA(p)dA(q)
$$

with cyclic indices. If $\Delta=4c-\Phi(f)$, then

$$
\inf_{B\ {\rm disk}}\left\|f-\frac{{\bf1}_{B}}{|B|}\right\|_1
\le C\Delta^{1/4}
\tag{2}
$$

for an absolute $C$. In particular all equality cases are uniform densities on disks up to planar null sets.

Let $E_t=\{f>t\}$, $a_t=|E_t|$, $g_t={\bf1}_{E_t}/a_t$ when $0<a_t<\infty$, and let $d\beta(t)=a_t\,dt$ on $t>0$. This is a probability measure and $f=\int g_t\,d\beta(t)$. Using the identity

$$
\min_j f(x_j)f(x_{j+1})=\min(f(x_0),f(x_2))\min(f(x_1),f(x_3))
$$

and layer cake at separate levels $t,s$, express $\Phi(f)$ as the integral of $T(E_t,E_s,E_t,E_s)/(a_t a_s)$ against $\beta\otimes\beta$. Brascamp–Lieb–Luttinger rearrangement in the square variables from the mixed inequality bounds this term by its centered-disk counterpart. By (1),

$$
\int\min\{1,\log^2(a_t/a_s)\}\,d\beta(t)d\beta(s)\le\Delta/\gamma .
$$

The sets are nested, so $\|g_t-g_s\|_1=2(1-e^{-|\log(a_t/a_s)|})$. Cauchy–Schwarz and averaging now give some $s$ with $\|f-g_s\|_1\le C\sqrt\Delta$. Also $\Phi$ is $8$-Lipschitz in $L^1$ on probability densities. Indeed the difference of the two minima is at most the sum of four differences of products; each adjacent pair of vertex variables preserves the edge-space measure, and $\|f\otimes f-g\otimes g\|_1\le2\|f-g\|_1$.

Therefore $4c-\Phi(g_s)\le\Delta+C\sqrt\Delta$. For a normalized indicator $g_s$ its functional is $T(E_s,E_s,E_s,E_s)/a_s^2$. The quantitative disk stability theorem for planar sets, a consequence of the theorem of Christ and O'Neill, bounds the squared normalized area distance from $E_s$ to a disk of the same area by a constant times this deficit. Combine both estimates to obtain (2); $\Delta$ ranges between $0$ and $4c$. At equality, a level can be selected with zero first error and the single-set equality condition gives a disk. [Christ and O'Neill](https://arxiv.org/pdf/1712.00109)

## Applying density stability to finite configurations

We give the details of the change of scale. For any fixed $0<\eta<1/2$, the bounded-doubling result in the preprint gives a subset $U_n\subset A_n$ of size $m\ge(1-\eta)n$ such that $U_n$ together with its three quarter turns has sumset of size at most $K_\eta n$ for all large $n$. Writing $Q(A)=4S(A)+|A|$ for qualifying ordered adjacent pairs including the zero side, removing $t$ points loses at most $4nt$ qualifying pairs, by counting each of their four possible missing vertices. Thus $Q(U_n)/m^2\ge4c-O(\eta)-o(1)$ for sufficiently small $\eta$.

We use the following intermediate construction of §§2 and 4 in the same preprint. Under the given doubling bound there is a nonzero step $v_n$ such that $U_n$ has bounded expansion after adding a centered square of Gaussian lattice steps of radius $L_n\to\infty$ at step $v_n$. Scale by $1/v_n$. Lift each point $a$ to $([a],a)$ in $H\times\mathbb C$, with label its class modulo $\mathbb Z[i]$ and $H$ the countable subgroup generated by those classes and their quarter turns. For some dyadic scale $D_n$ the histogram $f_D$ on this space spreads each point's mass uniformly on its $D_n$-cell in its own label, using the same unshifted grid on every layer. The smoothing argument before equation (3)'s application in §2 proves

$$
Q(U_n)/m^2\le \Phi_H(f_D)+o_\eta(1)
$$

where $\Phi_H$ is the same four-edge minimum integrated over counting measure in the two labels and area in the two planar variables. The error tends to zero with $n$ for the chosen fixed doubling bound.

Put $h_D(x)=\sum_g f_D(g,x)$, the probability density in the plane. We have $\Phi_H(f_D)\le\Phi(h_D)$. Indeed the sum over the starting labels of the minima is at most the minimum of the four sums. At each adjacent edge the sum of products equals $h_D(x_j)h_D(x_{j+1})$ because the corresponding transformation on the two labels is bijective. By (2), $h_D$ is within $O((\eta+o_\eta(1))^{1/4})$ in $L^1$ of uniform area on some disk; enlarge the tolerance by $1/n$ if the infimum is not attained.

The cell size is small compared to the radius $R$ of this disk, as follows from its curved boundary. After translation and rescaling take the unit disk and mesh $d=D_n/R$. For $1/2\le x\le3/4$, write $y(x)=\sqrt{1-x^2}$. In the upper half-plane the disk above a fixed such $x$ is the segment $[0,y(x)]$. On the intersection of any vertical mesh strip with that horizontal range, of length $w$, the histogram is independent of $x$ for each fixed $y$. Even among unrestricted functions of $y$ alone the least $L^1$ approximation error to the normalized disk within that strip equals $\pi^{-1}\int|y(x)-y(x_{\rm mid})|\,dx$, where $x_{\rm mid}$ is the strip interval's midpoint: at each ordinate the median of the binary target minimizes absolute error. Since $|y'(x)|\ge1/2$, this integral divided by $\pi$ is at least $w^2/(8\pi)$. There are at most $2+1/(4d)$ such strips. Cauchy–Schwarz and $\sum w=1/4$ give a lower bound $c_0\min(d,1)$ for an absolute $c_0>0$, independently of grid offset. Thus $D_n/R=O((\eta+o_\eta(1))^{1/4})$ for small fixed $\eta$.

Restoring the normalized points of $U_n$ from $h_D$ moves mass by at most $\sqrt2D_n/R$, since each unit of point mass was smeared inside its own cell. In the bounded-Lipschitz distance (test functions bounded by one with Lipschitz constant at most one), the full set differs from the normalized core by at most $2\eta$. Combining these comparisons after the selected similarity gives error at most $O(\eta^{1/4})+o_\eta(1)$. The infimum over similarities consequently tends to zero, since $\eta$ can be arbitrarily small. Choosing a similarity within $1/n$ of the infimum proves weak convergence. A final rotation may be dropped since the limiting disk is rotationally invariant.

## Uniformity on residue classes

Suppose also $A_n\subset\mathbb Z[i]$, and fix a nonzero modulus $q\in\mathbb Z[i]$. Label the original points by their residues in $G=\mathbb Z[i]/q\mathbb Z[i]$ before the above normalization in the plane. Along any subsequence with limiting residue masses, these masses are uniform on a single coset of a subgroup $K\le G$ closed under multiplication by $i$. Within each occupied class the normalized points converge to the same uniform area distribution on the whole disk. Both the coset and subgroup may depend on the chosen subsequence.

To prove this, take a weakly convergent subsequence of the joint probability measures on $G\times\mathbb C$ and normalize as above so the projection in the plane has density $\mathbf1_B/|B|$ on the unit disk $B$. Tightness follows since $G$ is finite. The limits on individual layers therefore have densities $f_g$ with sum $\mathbf1_B/|B|$. Take any further weak limit $\nu$ of the subprobabilities on ordered qualifying pairs; it exists along a subsequence by tightness and has mass $4c$. These pairs are invariant under cyclically changing the starting edge, and their measure is dominated by the empirical ordered pair product. Passing to the limit gives this same invariance and domination by the limit pair product. Consequently $4c\le\Phi_G(f)\le4c$, and $\nu$ is absolutely continuous in the plane pair variables.

For each $g$ with mass $m_g=\int f_g>0$, we claim $\Phi(f_g)=4c m_g^2$, where $\Phi$ extends by homogeneity. In the two-layer-cake proof of $\Phi_G(f)\le4c$ in §1 of the linked preprint, every starting-label pair has a nonnegative gap between its rearranged mixed bound and its original integral, and the additional Cauchy–Schwarz gap after summation is nonnegative. The pair $(g,g)$ has all four labels $g$; its integrated mixed upper bound is $4c m_g^2$. Equality globally forces its individual gap to vanish. Equation (2) and its equality case make $f_g$ a constant times a disk indicator.

Every one of those disks lies in $B$ up to null sets. Each proper subdisk meets the circumference of $B$ in at most one point. Finitely many proper subdisks therefore miss a neighborhood of some boundary point. As the sum of the densities is constant throughout $B$, the coefficients of the disks equal to $B$ already sum to the whole constant there. No proper subdisk can then carry positive mass. Thus $f_g=m_g\mathbf1_B/|B|$ for all $g$.

Write $R=1+i$, $L=\{g:m_g>0\}$, and use opposite labels $k=-ig+Rh$, $\ell=g+i(h-g)$. In the uncolored pair space the submeasure $\nu$, summed over labels, is supported where all four planar vertices are in $B$ up to null sets, by invariance and the marginal supports. The measure with density $\mathbf1_{\{x_0,x_1,x_2,x_3\in B\}}/|B|^2$ dominates it there and has the same mass $4c$. For the same reason each individual starting-label pair has limiting density

$$
\frac{m_gm_h}{|B|^2}{\bf1}_{\{x_0,x_1,x_2,x_3\in B\}}.
\tag{3}
$$

Indeed each density is at most the right side and their sum equals the sum of the right sides. Equivalently the label contribution to $\Phi_G(f)$ gives $\sum_{g,h}\min(m_g,m_k)\min(m_h,m_\ell)=1$. Each summand is at most $m_gm_h$. For every $g,h\in L$ equality forces $m_k\ge m_g$ and $m_\ell\ge m_h$; applying the opposite-edge involution gives equalities. In particular the rotation $g\mapsto-ig+Rh$ about every $h\in L$ preserves the support and its weights. Composing two such rotations in opposite senses shows invariance under translation by $R(h-h')$ for every $h,h'\in L$. The additive subgroup $K$ generated by $L-L$ is invariant under $i$ (rotate both entries around any occupied $h$). Thus $L$ is contained in one coset of $K$ and is a union of cosets of $RK$, on each of which $m_g$ is constant.

There is a second domination relation. The map taking an ordered qualifying edge to its ordered first and opposite vertices is injective: a directed diagonal fixes the intervening counterclockwise vertex. This remains true at a zero side. Consequently the pushforward of the empirical qualifying-pair measure to this pair is bounded by the empirical product, and this assertion passes to the limit. The planar change from $(p,q)$ to $(p,-ip+Rq)$ has real Jacobian $2$. Testing (3) after this change on a small neighborhood of $(0,0)$ where the four recovered planar vertices all belong to $B$, for $g\in L$ we find

$$
\frac12\sum_{h:\,-ig+Rh=k} m_h \le m_k .
$$

Summing in $k$ over $g+RK$ includes every $h\in L$ on the left because $k=g+R(h-g)$. It follows that every occupied coset of $RK$ has mass at least $1/2$. The group $K$ is a cyclic Gaussian module: its inverse image in $\mathbb Z[i]$ is an ideal containing $(q)$, hence is principal. So $K/RK$ is a quotient of $\mathbb Z[i]/(1+i)$ and has size one or two. If it has two elements, both cosets must occur because $L-L$ generates $K$. Their masses are each $1/2$. If it has one element, the single coset has mass one. In both cases $m$ is uniform on the full translate of $K$. This gives the assertion for the original residue-mass subsequence as all possible further weak limits are the stated one.

Without any lattice assumption the same limit-of-submeasures proof without labels gives (3) with $m_g=m_h=1$. In particular among adjacent pairs of normalized points whose two other corners both lie in the unit disk, all but $o(n^2)$ actually have both corners among the points. The assertion follows by applying weak convergence to the ideal four-corner window: its boundary has zero planar pair measure since the four vertex maps are surjective.
