# The perimeter term for squares in a randomly translated lattice disk

Write $D_R(u)=\mathbb Z^2\cap\{|x-u|\le R\}$, let $N_R(u)$ be its cardinality, and let $S_R(u)$ count its nondegenerate squares. Take $u$ uniformly on the unit torus. Put $Q_R=4S_R+N_R$, $c=(\pi-2)/(4\pi)$, and $Z_3=\sum_{0\ne k\in\mathbb Z^2}|k|^{-3}$. As $R\to\infty$,

$$
\mathbb E Q_R=4c\pi^2R^4+\frac{Z_3}{\pi^2}R+O(R^{1/2}). \tag{1}
$$

The linear correction has a simple sign even after comparison with the actual number of points:

$$
\mathbb E (Q_R-4cN_R^2)=
\frac{R}{\pi^2}\sum_{k\ne0}
\frac{1-4c\cos^2(2\pi R|k|-3\pi/4)}{|k|^3}
+O(R^{1/2}). \tag{2}
$$

In particular the mean on the left is bounded above and below by positive constant multiples of $R$ for all large radii. The calculations concern translates of a disk. The leading disk constant and the boundary-lens construction used below appear in Theorem 5.3 of Kurz, Munn and van der Sanden, credited there to Peter Munn with thanks to Benoît Jubin for the proof version. [Plane point sets with many squares](https://oeis.org/A051602/a051602_2.pdf)

## The intersection kernel

For a square of side vector $s$ and a unit-radius disk, the allowed starting vertices have area $F(|s|)$. Put its center at the origin, rotate $s$ to the horizontal and use the center $(x,y)$ of the square as the variable. The four vertices all belong to the disk exactly when $(|x|+|s|/2)^2+(|y|+|s|/2)^2\le1$. Thus

$$
F(d)=4\int_{d/2}^{\sqrt{1-d^2/4}}\left(\sqrt{1-x^2}-d/2\right)dx
=\pi-2d\sqrt{1-d^2/4}-4\arcsin(d/2)+d^2
$$

on $0\le d\le\sqrt2$, with $F=0$ beyond this interval. Its derivative there is $F'(d)=-4\sqrt{1-d^2/4}+2d$. Counting ordered starting edges and integrating their starting vertex over a unit cell gives the exact identity

$$
\mathbb E Q_R=\sum_{s\in\mathbb Z^2} R^2 F(|s|/R). \tag{3}
$$

The zero frequency of $f(x)=F(|x|)$ is $\int_{\mathbb R^2}f=4c\pi^2$. This is the continuously integrated disk count with ordered starting edges; it also follows by integrating the displayed elementary expression against $2\pi d\,dd$. The side $s=0$ in (3) accounts for $N_R$.

## Fourier expansion

Use the transform with exponential $e^{-2\pi i x\cdot\xi}$ and write $\rho=|\xi|$. At zero the radial Laplacian satisfies $-\Delta f=4/|x|-4+O(|x|)$, with no atom at zero since $rF'(r)\to0$. At the outer endpoint both $F$ and $F'$ vanish, so its distributional Laplacian has no boundary measure. Subtract $4g(x)$ with $g(x)=e^{-|x|}/|x|$. The radial profile $h=-\Delta f-4g$ is piecewise smooth with a possible finite jump at $\sqrt2$, decays exponentially at infinity, and satisfies $\int_0^\infty r^{1/2}|dh(r)|<\infty$ by the explicit formula at zero. Since $(rJ_1(2\pi\rho r))'=2\pi\rho rJ_0(2\pi\rho r)$ and $|J_1(t)|\ll t^{-1/2}$,

$$
|\widehat h(\xi)|\le C\rho^{-3/2}\int_0^\infty r^{1/2}|dh(r)|.
$$

This follows by integration by parts in the radial transform, including the jump through the Stieltjes measure. The Laplace transform of $J_0$ gives $\widehat g(\xi)=2\pi/\sqrt{1+4\pi^2\rho^2}=\rho^{-1}+O(\rho^{-3})$. Consequently

$$
\widehat f(\xi)=\pi^{-2}\rho^{-3}+O(\rho^{-7/2}) \qquad(\rho\ge1).
$$

Poisson summation in (3), with both series absolutely convergent, proves (1). For instance, one can use the continuous periodization of the compactly supported $f$ and its absolutely convergent Fourier series.

Likewise the Fourier coefficients of the disk count on the unit torus are $\pi R^2$ at zero and $R J_1(2\pi R|k|)/|k|$ at nonzero $k$. By Parseval and the Bessel expansion $J_1(t)=\sqrt{2/(\pi t)}\cos(t-3\pi/4)+O(t^{-3/2})$,

$$
\mathbb E(N_R-\pi R^2)^2=\frac R{\pi^2}\sum_{k\ne0}
  |k|^{-3}\cos^2(2\pi R|k|-3\pi/4)+O(1).
$$

The summed error is bounded by a constant times $\sum_{k\ne0}|k|^{-4}$. Subtract this variance with coefficient $4c$ in (1) to obtain (2). The factor $1-4c$ is positive. [Fourier expansion for translated convex sets](https://doi.org/10.1007/s12220-020-00479-y) · [Bessel large-argument expansion](https://dlmf.nist.gov/10.17.E3) · [Laplace transform](https://dlmf.nist.gov/10.22.E49)

In particular the normalized quantity $M(R)=\mathbb E(Q_R-4cN_R^2)/R$ has **no limit** as $R\to\infty$. More precisely its mean over continuous radii in $[T,2T]$ tends to $\mu=(1-2c)Z_3/\pi^2$, and

$$
\lim_{T\to\infty}\frac1T\int_T^{2T}(M(R)-\mu)^2\,dR
=\frac{2c^2}{\pi^4}\sum_{j\ge1}\frac{r_2(j)^2}{j^3}>0,
$$

where $r_2(j)$ is the number of lattice vectors of squared length $j$. Indeed the oscillating part in (2), after division by $R$, is the sine series with coefficient $2c\,r_2(j)/(\pi^2j^{3/2})$ at frequency $4\pi\sqrt j$. It converges uniformly and absolutely. Integrate finite truncations and their squares using orthogonality in the mean of distinct frequencies, then bound the tails uniformly. Since $M$ is bounded and its limiting variance is positive, pointwise convergence at infinity is impossible.

## Consequences for fixed-size full disks

Write $D(n)$ for the greatest number of squares in a full lattice disk containing exactly $n$ points. For all large $R$ some generic center supplies

$$
4D(n)+n-4cn^2\gg R,\qquad n=\pi R^2+O(R^{2/3}).
$$

Indeed the mean in (2) has that size, and the usual uniform disk discrepancy bounds all the translate counts. Hence (with $n\asymp R^2$) the remainder $D(n)-cn^2+n/4$ is at least a positive constant times $\sqrt n$ at unboundedly many $n$, including one within $O(X^{1/3})$ of each large $X$.

There are in fact $\gg X^{5/6}$ such cardinalities in each large dyadic interval $[X,2X]$, possibly with a smaller fixed positive coefficient of $\sqrt X$. For generic centers one may add or delete the outermost site. The same lens estimate in the next paragraph gives $D(n+1)-D(n)=c((n+1)^2-n^2)+O(1+n^{1/3})$ by extending an optimizing $n$-disk and restricting an optimizing $(n+1)$-disk. Every full disk has an open interval of radii from its last included distance to its first excluded distance; perturbing its center slightly gives a generic center with the same site set. The envelope remainder therefore varies by $O(X^{1/3})$ per step. Divide $[X,2X]$ into blocks of length a sufficiently large constant times $X^{1/3}$. In the middle half of each full block the previous paragraph gives a remainder at least a fixed positive constant times $\sqrt X$. It stays above half that threshold for $\gg X^{1/6}$ adjacent sizes in the same block. Summing yields the assertion. This counts positive errors relative to a numerical benchmark, not counterexamples to disk optimality.

There is also a mean at *fixed* cardinality. For almost every fixed center all lattice distances are distinct, since ties lie in countably many lines. Write $S_n(u)$ for the square count of its $n$ nearest sites. When adding the next site to a $k$-nearest disk, its increment differs from $c((k+1)^2-k^2)$ by $O(1+k^{1/3})$ uniformly. Here are the geometry and error estimate. Translate and rotate so the center is zero and the added site is $p=t$. If $q=x+iy$ is the opposite endpoint, the other corners $(p+q\pm i(p-q))/2$ are integral precisely when $q$ belongs to the same coset of the rotated parity lattice as $p$. Each corner lies in the disk exactly when $x^2+(y\pm t)^2\le2t^2$ with the respective sign. Adding both inequalities gives $|q|\le t$. The two circular caps form a lens of area $(\pi-2)t^2$ by the elementary area formula for their sectors and triangles. Its lattice covolume is two, and excluding the zero side costs one. The disk and lens counts are their areas divided by the relevant covolume plus $O(1+t^{2/3})$. Thus the increment is $(\pi-2)t^2/2+O(1+t^{2/3})$ and $k=\pi t^2+O(1+t^{2/3})$, which proves the claim.

For the count estimate, at unit scale both bodies are convex, contain a fixed neighborhood of zero, and have boundaries consisting of at most two circular arcs. The divergence theorem expresses their Fourier transforms at $\xi\ne0$ as $O(|\xi|^{-1})$ times bounded-amplitude oscillatory integrals along those arcs. Splitting each circular phase into intervals with a nonvanishing first or second directional phase derivative, integration by parts and the second derivative test give the bound $O((1+|\xi|)^{-3/2})$, uniformly under rotations. Smooth the indicator of a dilation $tK$ with a compactly supported smooth probability kernel of width $b=t^{-1/3}$. For outer and inner bounds first replace $t$ by $t\pm Cb$, which furnishes the necessary inclusions because $K$ has fixed positive inradius. The area cost is $O(tb)$, and Poisson summation bounds the sum of the nonzero Fourier modes by $O(t^{1/2}b^{-1/2})$ using the displayed decay and the rapid decay of the smoothing transform. The two errors give $O(t^{2/3})$. The sum bound holds on both dual lattices uniformly in rotation and translation.

Take $\pi R^2=n$ and telescope the residual $S_k-ck^2+k/4$ between $N_R(u)$ and $n$. The intermediate counts are $O(n)$ uniformly. Cauchy--Schwarz and the variance bound give $\mathbb E|N_R-n|=O(R^{1/2})$. This yields

$$
\mathbb E S_n(u)=cn^2-\frac n4+O(n^{7/12}).
$$

Here the radius-comparison error has size $O(R^{2/3+1/2})$, and (2) supplies only $O(R)$ at the chosen fixed radius. This mean statement does not evaluate the envelope $D(n)$ to perimeter accuracy at each $n$.
