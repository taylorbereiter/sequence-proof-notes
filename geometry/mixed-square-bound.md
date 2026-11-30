# A sharp mixed square inequality and a boundary bound for finite point sets

Let $c=(\pi-2)/(4\pi)$. For four planar sets of finite area let

$$
T(E_0,E_1,E_2,E_3)=\int_{\mathbb C^2}{\bf1}_{E_0}(x){\bf1}_{E_1}(y)
{\bf1}_{E_2}(y+i(y-x)){\bf1}_{E_3}(x+i(y-x))\,dA(x)dA(y).
$$

The four arguments trace the vertices of a counterclockwise square. The sharp inequality is

$$
T(E_0,E_1,E_2,E_3)\ \le\ 4c\sqrt{|E_0||E_1||E_2||E_3|}.
$$

Four equal centered disks attain equality. A zero-area input gives a zero integral by Fubini and surjectivity of each argument.

## Four radii

Parametrize the vertices as $z+i^j w$, with $x=z+w$, $y=z+iw$. The absolute real Jacobian taking $(z,w)$ to $(x,y)$ is $2$. The change $u=z+w$, $v=i(z-w)$ gives

$$
z+e^{i\theta}w=e^{i\theta/2}
(\cos(\theta/2)u-\sin(\theta/2)v).
$$

The outer rotation can be absorbed into the set at each vertex. The Brascamp–Lieb–Luttinger rearrangement theorem for real scalar linear combinations now allows replacing each $E_j$ by the centered disk of the same area. [Brascamp, Lieb and Luttinger, Theorem 3.4](https://doi.org/10.1016/0022-1236(74)90013-5)

Define $V(t)$ as the four-real-dimensional volume in $(z,w)$ of the intersection $|z+i^jw|<\exp(t_j)$ for $0\le j<4$. Then $\log V$ is concave on $\mathbb R^4$. Indeed, the domain in $\mathbb C^4\times\mathbb C^2$ defined by

$$
|e^{-\tau_j}(z+i^jw)|<1\qquad(0\le j<4)
$$

is pseudoconvex. One explicit plurisubharmonic exhaustion is the sum of the squared Euclidean norm of all variables and the four terms $-\log(1-|e^{-\tau_j}(z+i^jw)|^2)$. Each fiber at fixed $\tau$ is a bounded nonempty balanced domain of volume $V(\operatorname{Re}\tau)$. Its unweighted diagonal Bergman kernel at the origin equals the reciprocal of this volume. For any holomorphic square-integrable $f$ on the fiber, averaging under the simultaneous circle rotation gives the constant $f(0)$ by the one-variable mean-value identity; Cauchy–Schwarz bounds the evaluation functional, and the constant function attains equality. Berndtsson's Theorem 1.1 therefore makes $-\log V(\operatorname{Re}\tau)$ plurisubharmonic. Restrict to complex lines parallel to real vectors to get convexity in the real variables. [Berndtsson, *Subharmonicity properties of the Bergman kernel*, Theorem 1.1](https://doi.org/10.5802/aif.2223)

The volume is invariant under cyclic permutation of the four entries (rotate $w$ by $i$). Jensen applied to the four shifts of $t$ gives

$$
V(t)\le V(\bar t,\bar t,\bar t,\bar t)=V(0)e^{4\bar t},\qquad
\bar t=(t_0+t_1+t_2+t_3)/4.
$$

For a disk $B$ of area one, $T(B,B,B,B)=4c$ by the disk calculation in the linked manuscript. Thus for disk radii $r_j$ the bound is $4c\prod_j(\sqrt\pi\,r_j)$, as claimed. [Disk calculation](https://github.com/taylorbereiter/sequence-proof-notes/blob/42ccd10e10f756b5a589920d8da041f5b903d948/geometry/squares-in-a-planar-domain.md)

## Separate windows on residue classes

Let $G$ be a discrete abelian group with an endomorphism $i$ satisfying $i^2=-1$. For a finitely supported family of finite-area planar sets $D_g$, write $a_g=|D_g|$. For $g,h\in G$ put $k=h+i(h-g)$ and $\ell=g+i(h-g)$. Then

$$
\sum_{g,h}T(D_g,D_h,D_k,D_\ell)
\ \le\ 4c\left(\sum_g a_g\right)^2.
$$

The mixed bound reduces this to Cauchy–Schwarz for the functions $\sqrt{a_ga_h}$ and $\sqrt{a_ka_\ell}$ of $(g,h)$. The opposite directed edge map $(g,h)\mapsto(k,\ell)$ is an involution, so each function has squared norm $(\sum_g a_g)^2$. The same proof with Tonelli applies to an abelian locally compact group with Haar measure whenever the inputs are measurable and the rotation $i$ is continuous: in initial-point and side coordinates the transformation is a shear followed by side negation, hence preserves product Haar measure.

In particular fix $q\in\mathbb N$ and $G=\mathbb Z[i]/q\mathbb Z[i]$. For residue $g$, retain the points $a\equiv g\bmod q$ of $\lambda D_g$, with each $D_g$ bounded Jordan measurable and $\sum a_g>0$. The number $n_\lambda$ of retained points is $(\lambda/q)^2\sum a_g+o(\lambda^2)$. Counting ordered adjacent points in the two fixed congruence classes gives a Riemann sum with mesh $q/\lambda$ in four real dimensions. The remaining two vertices lie in classes $k,\ell$ and impose the other two indicators. The product has bounded support and discontinuity set of measure zero by the four surjective linear maps. Degenerate adjacent pairs account for $n_\lambda$. Thus the limiting number of geometric squares divided by $n_\lambda^2$ exists and is at most $c$. One can replace $q\mathbb Z[i]$ by any nonzero Gaussian ideal. This covers genuinely different shapes in the different classes.

## A finite bound in terms of missing neighbors

Let $A\subset\mathbb C$ have $n$ points, and $S(A)$ be the number of its nondegenerate squares. For $v\ne0$ define

$$
B_v=\{a\in A:\ a+v(s+it)\notin A
\text{ for some }s,t\in\{-1,0,1\}\}.
$$

Then

$$
4S(A)+n\ \le\ 4c n^2+2n|B_v|-|B_v|^2 .
$$

Scale by $1/v$. Use $G=\mathbb C/\mathbb Z[i]$ as a discrete abstract group, supported on the finitely many cosets met by the rescaled set. In each fiber form $D_g$ from the unit half-open square cells centered at its actual points, all in the original complex coordinates. These cells are disjoint within each fiber, so $\sum_g |D_g|=n$. Fix a qualifying ordered adjacent pair $(a,b)$ whose two opposite vertices $d=a+i(b-a)$, $e=b+i(b-a)$ lie in the interior set $A\setminus B_v$ (in rescaled coordinates). Perturb $a,b$ independently within their cells. The perturbations of $d,e$ have both components between $-3/2$ and $3/2$, so the perturbed vertices lie in the unions of the nine occupied cells in the corresponding opposite fibers, up to null boundaries. This ordered pair contributes a full unit of volume in the preceding integral. Distinct ordered pairs give disjoint products of cells or distinct ordered fiber labels. The omitted qualifying ordered pairs number at most $2n|B_v|-|B_v|^2$, since their opposite ordered edge has at least one endpoint in $B_v$ and determines the entire square. Counting the degenerate pairs gives the displayed inequality.

A second form averages the perturbations within the cells. Define $b_v=|A\triangle(A+v)|+|A\triangle(A+iv)|$. Then

$$
4S(A)+n\ \le\ 4c n^2+\frac n3 b_v .
$$

In the rescaled coordinates, choose two independent uniform displacements $\xi,\zeta$ in the centered unit square. The displacements of the opposite vertices are $\xi+i(\zeta-\xi)$ and $\zeta+i(\zeta-\xi)$. Round both components of both displacements to the nearest integer. Ties have measure zero. For any fixed rounded value $\Delta$ at a designated opposite vertex, at most $n|A\triangle(A+v\Delta)|/2$ of the original qualifying pairs lose that vertex. Indeed its old value is in $A$ and its translated value is outside $A$, so there are precisely $|A\triangle(A+v\Delta)|/2$ possible old values in the original scale. Specifying the other opposite vertex gives at most $n$ choices of the original ordered edge. The union bound adds the losses of the two vertices.

Each real coordinate of either opposite displacement is a signed sum of three independent uniforms on $[-1/2,1/2]$. Its rounded coordinate belongs to $\{-1,0,1\}$. The probability that it equals $1$ is $1/6$, the volume of a unit simplex after shifting the coordinates and reflecting them at their upper ends. The probability that it equals $-1$ is the same. For each of the two opposite vertices the triangle inequality for symmetric difference under translations therefore gives

$$
\mathbb E |A\triangle(A+v\Delta)|\le
\mathbb E|\operatorname{Re}\Delta|\ |A\triangle(A+v)|
+\mathbb E|\operatorname{Im}\Delta|\ |A\triangle(A+iv)|=b_v/3.
$$

Integrating the surviving pairs over the displacements gives a lower bound for the summed fiber integral: the disjoint adjacent cell products are integrated in exactly these variables. Its upper bound is $4cn^2$. This proves the second form, with no independence assumption between the two opposite displacements.

Hence any sequence for which $b_{v_n}=o(n)$ in some nonzero Gaussian step satisfies the disk bound asymptotically. This allows changing step, period, shape and number of fibers along the sequence. Uniformly large translation differences in every step are possible for arbitrary finite point sets. For example a generic set with distinct nonzero directed differences has at most one point in common with any nonzero translate, even though it spans no squares. The boundary term alone therefore gives no universal sharp asymptotic estimate.

The finite checker integrates the cell displacements with rational arithmetic and tests configurations with different windows on different residue classes. [Exact cell integrations](check_square_window_integrals.py)
