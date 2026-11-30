# The third term of the maximum number of squares on planar points

Let $D_R(u)=\mathbb Z^2\cap\{x:|x-u|\le R\}$ and $N=N_R(u)=|D_R(u)|$. Write $S(A)$ for the number of nondegenerate squares in $A$, $S(n)$ for its maximum over all planar $n$-point sets, and $D(n)$ for its maximum over full $n$-point lattice disks. Let $c=(\pi-2)/(4\pi)$ and $B(n)=cn^2-n/4$. Define on the square torus

$$
P(r,u)=\frac1{\pi^2}\sum_{v\in\mathbb Z^2\setminus\{0\}}
\frac{\cos(2\pi |v|r-5\pi/4)\cos(2\pi v\cdot u)}{|v|^{5/2}},
\qquad M(r)=\max_{u\in\mathbb R^2/\mathbb Z^2}P(r,u).
$$

The series converges absolutely and uniformly. We prove, uniformly in the disk center,

$$
S(D_R(u))=B(N)+R^{3/2}P(R,u)+O(R^{4/3}\log(2+R)).
\tag{1}
$$

For $r=\sqrt{n/\pi}$, both $S(n)$ and $D(n)$ equal

$$
B(n)+r^{3/2}M(r)+O(r^{4/3}\log(2+r)).
\tag{2}
$$

There are absolute constants $0<b<C$ with $b\le M(r)\le C$ for all $r$. Consequently, for **every** sufficiently large $n$, the positive correction to $B(n)$ has order $n^{3/4}$. Formula (2) identifies the optimizing-center problem to this order. The $O(n^{2/3})$ gap within which exact disk optimality must be decided remains consequential below this order. The passage to arbitrary sets in (2) uses the [earlier discrete stability theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/square-disk-stability.md). The proof of (1) itself concerns lattice disks only.

## A point score on a centered disk

Let $D_0=D_R(0)$, $N_0=|D_0|$. For any lattice site $p$, occupied or not, let $F_{A}(p)$ count squares with vertex $p$ and all three other vertices in $A$. Fix an absolute $C_0>0$. Uniformly for $||p|-R|\le C_0$,

$$
F_{D_0}(p)=(N_0-1)/2-|p|^2+O_{C_0}(1).
\tag{3}
$$

We give the local geometric estimates explicitly. Sites in the annulus $||x|-R|\le C_0$ have at most $O_{C_0}(1+R\delta)$ arguments in any arc of length $\delta$. Indeed their disjoint centered unit cells lie in a bounded-width annulus and an arc enlarged by $O(1/R)$. In particular a bounded number of sites lie within angular distance $K/R$ of any prescribed angle for any fixed $K$. We may take $R$ sufficiently large and treat angles modulo $2\pi$.

Let $p,t$ be distinct annular sites. For a reference disk of radius $R+O(1)$ centered at zero let $c_D(p,t)$ be the number of squares through the two sites with both other vertices in the disk. Except within $O_{C_0}(1/R)$ of the four separations $0,\pi/2,\pi,3\pi/2$, we have

$$
c_D(p,t)=H(\arg p-\arg t),\qquad H(\alpha)=\mathbf1_{\{\cos\alpha>0\}} .
\tag{4}
$$

For the two edge completions, scale to radius one and rotate the arguments of $p,t$ to $0,\phi$. The two new vertices of the chosen completion have squared moduli $3-2(\cos\phi+\sin\phi)+O(1/R)$, or both have $3-2(\cos\phi-\sin\phi)+O(1/R)$ for the other choice. Their crossings of one have simple zeros only at the indicated exceptional angles. Exactly one construction lies inside for acute separation and neither does for obtuse separation. Both edge completions preserve the lattice. If $p,t$ are opposite corners, the two other squared moduli are $1\pm\sin\phi+O(1/R)$. Both can lie inside only for $|\sin\phi|=O(1/R)$, already exceptional. A square with $p,t$ and at least one other annular site forces the separation of $p,t$ within $O(1/R)$ of one of the exceptional angles by the same formulas, irrespective of the fourth point. The constants are uniform over the whole fixed-width annulus. Each pair of distinct sites determines at most three squares.

Set $a=|p|$ and compare $F_{D_0}(p)$ with $F_{D_a(0)}(p)$. The latter is exactly $(N_a(0)-1)/2-a^2$ by the centered boundary incidence identity. Expand the product of three site indicators about $D_a(0)$. The linear term is the signed sum of $c_{D_a(0)}(p,t)$ over the annulus of changed sites, with $c_D(p,p)$ taken to be zero. The terms of degree two and three involve squares containing $p$ and at least two changed points, hence only $O(1)$ squares by (4), the arc count and the three-squares bound. Equation (4) replaces the linear summands by $H$ at cost $O(1)$. The changed annulus is invariant under $t\mapsto-t$, so exactly half its sites contribute apart from $O(1)$ on its two perpendicular radial rays. Thus the linear term equals $(N_0-N_a(0))/2+O(1)$ and gives (3). We use the [exact centered disk identities](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/radial-square-identity.md).

## Moving the disk center

By integer translation take $|u|\le1/\sqrt2$. Put $D=D_R(u)$, $\sigma_p=\mathbf1_D(p)-\mathbf1_{D_0}(p)$, and let $\mu=\sum_p\sigma_p\delta_{\arg p}$ on the circle. All edits lie in a fixed-width annulus and number $O(R)$. Expand the product of the four indicators defining a square around $D_0$. The linear term is $\sum_p\sigma_p F_{D_0}(p)$. The quadratic term is $\frac12\sum_{p\ne t}\sigma_p\sigma_t c_{D_0}(p,t)$. By (4), pairs with exceptional separation number $O(R)$, and each pair occurs in at most three squares. The cubic and quartic terms likewise cost $O(R)$, since any square containing three annular vertices requires an exceptional pair of edited sites. Inserting the diagonal in the quadratic term contributes just $O(R)$. We obtain

$$
S(D)-S(D_0)=\frac{N_0-1}{2}(N-N_0)-\sum_p\sigma_p|p|^2
+\frac12\iint H(\theta-\phi)\,d\mu(\theta)\,d\mu(\phi)+O(R).
\tag{5}
$$

Put $e_\theta=(\cos\theta,\sin\theta)$, $dm(\theta)=R\,u\cdot e_\theta\,d\theta$, and $\nu=\mu-m$. We will establish the uniform bilinear discrepancy bound

$$
\left|\iint H(\theta-\phi)\,d\nu(\theta)\,d\nu(\phi)\right|
\ll R^{4/3}\log(2+R).
\tag{6}
$$

Since $H*m=2R\,u\cdot e_\theta$, expansion of the quadratic term in (5) now gives

$$
\frac12\iint H\,d\mu\,d\mu=2R\int u\cdot e_\theta\,d\mu(\theta)
-\pi R^2|u|^2+O(R^{4/3}\log(2+R)).
$$

On the shell $p=Re_{\arg p}+O(1)$, with $O(R)$ edited points. Also $\sum_{D_0}p=0$. Thus the integral term with coefficient $2R$ is $2u\cdot\sum_{p\in D}p+O(R)$. Use the exact centered identity $S(D_0)=N_0(N_0-1)/4-\sum_{p\in D_0}|p|^2$ in (5). The uniform circle discrepancy $N_R(v)=\pi R^2+O(R^{2/3})$ shows that replacing the count polynomial $N_0(N_0-1)/4+(N_0-1)(N-N_0)/2$ by $N(N-1)/4$ costs $O(R^{4/3})$. Replacing $\pi R^2|u|^2$ by $N|u|^2$ costs $O(R^{2/3})$. Consequently

$$
S(D_R(u))=\frac{N(N-1)}4-\sum_{p\in D_R(u)}|p-u|^2
+O(R^{4/3}\log(2+R)).
\tag{7}
$$

This extends the centered moment identity with a uniform error below the scale of the third term.

## Uniform angular discrepancy of the annulus

For all integers $|j|\le R^{2/3}$ we claim

$$
\left|\int e^{ij\theta}\,d\nu(\theta)\right|\ll R^{2/3},
\tag{8}
$$

with an absolute constant independent of the mode and center. The continuous radial endpoint of the translated disk at angle $\theta$ is $R+s(\theta)$, where

$$
s(\theta)=u\cdot e_\theta+\sqrt{R^2-|u|^2+(u\cdot e_\theta)^2}-R .
$$

The function $s$ and its derivatives of any fixed order are bounded uniformly. The signed continuous area per angle is $R s+s^2/2=R\,u\cdot e_\theta+O(1)$, uniformly. It suffices to estimate the lattice discrepancy for

$$
f(x)=e^{ij\arg x}(\mathbf1_{\{|x-u|\le R\}}-\mathbf1_{\{|x|\le R\}}).
$$

At all frequencies $\xi$ with $\rho=|\xi|\ge1$, the Fourier transform with exponential $e^{-2\pi i x\cdot\xi}$ satisfies

$$
|\widehat f(\xi)|\ll R^{1/2}\rho^{-3/2}.
\tag{9}
$$

Write $\cos(\theta-\arg\xi)=a(\theta)$. The signed polar integral for this transform is the angular integral of $e^{ij\theta}\int_R^{R+s(\theta)}r e^{-2\pi i\rho r a(\theta)}dr$. Choose a smooth partition of the angle circle between regions $|a|>1/2$ and $|a|<3/4$, translated along with the direction of $\xi$. On each of the $|a|>1/2$ arcs integrate in $r$ explicitly. This gives two endpoint terms of phase $j\theta-2\pi\rho(R+t)a(\theta)$, where $t=0$ or $s(\theta)$. Their amplitudes and first angular derivatives are $O(R/\rho)$, by the elementary antiderivative of $r e^{-2\pi i\rho r a}$. The second phase derivative has absolute value $\gg R\rho$, since $a''=-a$ and the terms from $s$ and its derivatives are $O(\rho)$. The second-derivative van der Corput estimate gives $O(R^{1/2}\rho^{-3/2})$. On the other region put $r=R+v s(\theta)$ and integrate over $0\le v\le1$, keeping the sign of $s$. The angular amplitude $s(\theta)(R+v s(\theta))$ and two derivatives are $O(R)$. The first phase derivative for $j\theta-2\pi\rho (R+vs(\theta))a(\theta)$ has magnitude $\gg R\rho$, because $|\sin(\theta-\arg\xi)|$ is bounded below and $|j|\le R^{2/3}$. The second and third derivatives are $O(R\rho)$. Two angular integrations by parts with the smooth partition bound this part by $O(R^{-1}\rho^{-2})$, proving (9).

Convolve $f$ with a smooth compactly supported probability kernel of width $h=R^{-1/3}$. The lattice sum changes by $O(R^{2/3})$. Indeed within distance $O(h)$ of either circle this follows from the $O(R^{2/3})$ count in that thin annulus, obtained by applying the ordinary uniform disk discrepancy to its outer and inner radius, enlarging slightly for boundary points. At all other sites the only possible errors occur in a fixed-width annulus containing $O(R)$ sites, and the angular factor varies by $O(|j|h/R)$ per site. The continuous integral is invariant under smoothing. Poisson summation and (9), using rapid decay of the kernel transform, bound the resulting discrepancy by

$$
O\left(R^{1/2}\sum_{k\in\mathbb Z^2\setminus\{0\}}
|k|^{-3/2}(1+h|k|)^{-3}\right)=O(R^{1/2}h^{-1/2})=O(R^{2/3}).
$$

This proves (8). The ordinary uniform disk discrepancy used here has a [short smoothing proof for circles](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/swap-stability-near-disks.md).

For (6), choose the normalized Fejér kernel of degree $L=\lfloor R^{2/3}\rfloor$ with total integral one. It has mean circular distance to zero $O(\log(2+L)/L)$ by the bound $O(\min(L,1/(L\theta^2)))$. The local angular packing estimate gives $|\nu|(I)\ll1+R|I|$ for any arc $I$, and $\|\nu\|\ll R$. Translating $H$ by an angle $\beta$ changes it on two arcs of length $|\beta|$ up to endpoints. Thus replacing $H$ by its Fejér convolution in (6) costs $O(R+R^2\log(2+L)/L)$. The Fourier coefficients of the convolution vanish for $|j|>L$ and are $O(1/(1+|j|))$ otherwise, by direct integration of $H$. By (8) the convolution contributes $O(R^{4/3}\log(2+L))$. Together these estimates give (6).

## The translated Riesz mean and the optimizing center

Let $E_u(R)=N_R(u)-\pi R^2$. Direct algebra turns (7) into

$$
S(D_R(u))-B(N)=\frac{E_u(R)^2}{2\pi}
+\sum_{p\in\mathbb Z^2}(R^2-|p-u|^2)_+-\frac{\pi R^4}2
+O(R^{4/3}\log(2+R)).
$$

The squared discrepancy is $O(R^{4/3})$. At nonzero dual vector $v$ the Fourier transform of the radial positive-part weight is $R^2J_2(2\pi R|v|)/(\pi|v|^2)$. The coefficients are absolutely summable. Poisson summation for translation by $u$ and the large-argument Bessel expansion give $R^{3/2}P(R,u)+O(R^{1/2})$ for the sum minus its zero frequency, uniformly in $u$. This proves (1). The radial transform and the origin-centered first Riesz mean were obtained in [Jayakar and Strichartz, Lemma 1 and Theorem 2](https://arxiv.org/pdf/1206.1613).

For any full $n$-point disk, its radius $R$ differs from $r=\sqrt{n/\pi}$ by $O(r^{-1/3})$. The function $P$ has a uniform modulus $O(\delta^{1/2})$ for a change $\delta\le1$ in $r$ or $u$. Split the defining series at $|v|=1/\delta$ and bound each change of a trigonometric factor by $\min(2,2\pi|v|\delta)$. Thus the replacement of $R$ by $r$ in the oscillating term costs $O(r^{4/3})$. For the lower bound at the maximizing center choose a generic center within $r^{-1/3}$ of any maximizer of $P(r,\cdot)$. The excluded centers lie on countably many perpendicular bisectors. Its $n$ nearest sites form a full disk and the center perturbation costs another $O(r^{4/3})$. This proves (2) for $D(n)$. The previous theorem $0\le S(n)-D(n)\ll n^{2/3}$ now proves it for the unrestricted maximum.

Finally the continuous function $u\mapsto P(r,u)$ has zero mean on the unit torus and a uniform upper bound in absolute value. Its Fourier coefficients at $(1,0)$ and $(2,0)$ are respectively $\pi^{-2}\cos(2\pi r-5\pi/4)$ and $\pi^{-2}2^{-5/2}\cos(4\pi r-5\pi/4)$. The two cosine factors have no simultaneous zero and their squared sum is bounded below by compactness in $r\bmod1$. Parseval gives a uniform positive lower bound for $\int P^2$. Since $\int P=0$, one has $2\int P_+=\int |P|\ge \int P^2/\|P\|_\infty$. In particular $\max_uP(r,u)$ is uniformly positive, as asserted.
