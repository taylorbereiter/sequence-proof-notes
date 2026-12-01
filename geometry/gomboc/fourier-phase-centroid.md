# The true centroid and equilibria of Fourier-phase Gömböc bodies

Research directed by Taylor Bereiter, with OpenAI Codex. Computational and analytic note, December 2026. External mathematical review is pending.

## Results

Use spherical coordinates $u=(x,y,z)=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$, and set

$$
 \eta(z)=\frac{3\pi}{2}(z-z^3/3),\quad P(z)=\eta(z)+a\sin(k\eta(z)),\quad
 U(u)=x\cos P(z)+y\sin P(z),\qquad R(u)^4=1+4\beta U(u).
$$

Here $R$ is the radius from the coordinate origin of a homogeneous solid. Sloan introduced the unmodulated phase. Couey published the Fourier modulation and selected the displayed decimal parameter values. We give the following true-centroid statements. [Sloan](https://arxiv.org/abs/2306.14914) · [Couey, §§4–6](https://arxiv.org/html/2604.17120v3)

1. For $k=1,\ 0\le a\le1/4,\ 0<\beta\le 0.023149$, the original unmodified solid is strictly convex and has exactly one stable and one unstable equilibrium about its true volume centroid. That centroid has negative $x$ coordinate whenever $a>0$. At the published Phase-1 values $a=0.234433,\ \beta=0.023149$, its coordinate lies strictly between $-0.00271$ and $-0.00269$. The other coordinates vanish.
2. A second solid obtained by adding $4\beta c x$ to the formula for $R^4$, with $c$ defined below, has its centroid exactly at the origin and has the same equilibrium counts throughout this parameter rectangle.
3. The original $k\ge2$ bodies have their true centroid at the origin whenever their radial function is positive. We certify strict convexity and exactly two equilibria throughout $k=2,\ |a|\le1/20,\ 0<\beta\le1/40$ and $k=3,\ |a|\le1/40,\ 0<\beta\le1/40$.

These results concern smooth solid bodies. A polytope obtained by sampling or faceting such a body has its own centroid and requires its own equilibrium certificate.

## First moment

The first moment of a radial body is $M=\tfrac14\int_{S^2} uR^4\,d\omega$, and its volume is $V=\tfrac13\int_{S^2}R^3\,d\omega$. Integrating first in $\phi$ gives $M_z=0$. Since $d\eta/d\theta=-(3\pi/2)\sin^3\theta$, the horizontal moment is

$$
 M_x+iM_y=\beta\pi\int_0^\pi \sin^3\theta\,e^{iP(\cos\theta)}\,d\theta
 =\frac{2\beta}{3}\int_{-\pi}^{\pi}e^{i(s+a\sin ks)}\,ds.
$$

The imaginary part vanishes by oddness. For integer $k\ge2$, translating $s$ by $2\pi/k$ multiplies the integral by a nontrivial root of unity while preserving its value by periodicity. For $k=1$, define

$$
 c=\frac1{2\pi}\int_{-\pi}^{\pi}\sin s\,\sin(a\sin s)\,ds.
$$

The integral of $\cos s\cos(a\sin s)$ vanishes by periodicity of its primitive and by direct integration at $a=0$. Hence $M_x=-(4\pi\beta/3)c$. For $0<a\le1/4$, the integrand defining $c$ is nonnegative, positive on an open set, and $0<c\le a/2$. The same calculation gives $c=0$ for $a=0$. Adding $4\beta c x$ to $R^4$ shifts the first moment by exactly $+(4\pi\beta/3)c\,e_x$, since the spherical mean of $x^2$ is $1/3$. This proves the centering claims.

For the quoted displacement, write $D=3V/(4\pi)=\operatorname{mean}_{S^2}(1+4\beta U)^{3/4}$, so $d=-M_x/V=\beta c/D$. The alternating terms of the sine series give $a/2-a^3/16\le c\le a/2-a^3/16+a^5/384$, using the circle averages of $\sin^2s,\sin^4s,\sin^6s$, respectively $1/2,3/8,5/16$. The spherical mean of $U$ is zero, and of $U^2$ is $1/3$, by azimuthal integration. Concavity gives $D\le1$. On $q\ge 9/10$, the second derivative of $q^{3/4}$ has magnitude below $1/4$. Taylor's inequality then gives $D\ge1-2\beta^2/3$. The exact-decimal enclosure asserted above follows by fraction arithmetic in the companion checker.

## The critical directions

First consider $k=1$ and the auxiliary function $F_b=U+bx$ for a fixed scalar $0\le b<1$. At height $z\in(-1,1)$ the dependence on $\phi$ is a sinusoid with strictly positive amplitude $A_b(z)$ satisfying

$$
 A_b(z)^2=(1-z^2)(1+b^2+2b\cos P(z)).
$$

For $0<z<1$, the phase $P$ increases from $0$ to $\pi$ since $1+a\cos\eta>0$. Both factors in this display are positive and nonincreasing there, and the first has strictly negative derivative. Thus $A_b$ decreases strictly, with strictly negative derivative, on the upper half and by symmetry increases on the lower half. At $z=0$ the second derivative of $A_b^2$ is $-2(1+b)^2-2bP'(0)^2<0$. In a local longitude shifted by the smooth phase of the sinusoid, $F_b=A_b(z)\cos\psi$. Its equatorial maximum $+e_x$ and minimum $-e_x$ are nondegenerate. At each geographic pole the differential on the tangent plane has coefficient $b-1$ along $x$, so neither pole is critical. These two equatorial points are the only critical directions for every $b\in[0,1)$. The exactly centered repair uses $b=c$. For $k\ge2$ the centered solid uses $b=0$, and $A_0^2=1-z^2$ gives the same conclusion independently of the phase oscillations.

For the unmodified $k=1$ solid the true centroid is $-d e_x$. The squared distance from it to the surface is $H=R^2+2dRx+d^2$. Its differential at any direction satisfies the pointwise identity

$$
 dH=\frac{2\beta(R+dx)}{R^3}\bigl(dU+B(u)\,dx\bigr),\qquad
 B(u)=\frac{dR^4}{\beta(R+dx)}.
$$

In the stated rectangle $D\ge9/10, c\le1/8, d/\beta\le5/36, R\ge9/10, d<1/100, R^4<11/10$. Consequently the outside factor is positive and $0\le B(u)<1$. At a given point the one-form in parentheses is exactly the differential of $F_b$ for the fixed value $b=B(u)$. All these fixed-$b$ functions have the same two critical directions. At those directions $dx=0$, so differentiating the one-form also gives the fixed-$b$ Hessian up to the positive outside factor. The maximum and minimum remain nondegenerate. For a strictly convex smooth solid, critical points of the squared distance from its centroid are exactly gravitational equilibrium contacts, with minima stable and maxima unstable. This proves the equilibrium statements once strict convexity is established.

## Uniform strict convexity

Let $\Phi=U+cx$ for the repair and $\Phi=U$ otherwise. Let $q=1+4\beta\Phi$. The second fundamental form of the radial surface, up to positive scalar multiples, equals

$$
 q I-\beta\,\nabla_{S^2}^2\Phi
       +\frac{5\beta^2}{q}\,d\Phi\otimes d\Phi .
$$

Indeed the radial-graph numerator is $R^2 I+2\,dR\otimes dR-R\nabla^2 R$; substitute $R=q^{1/4}$. A positive lower bound for $q-\beta\|\nabla^2_{S^2}\Phi\|$ yields positive principal curvatures everywhere. The resulting closed, embedded, locally strictly convex surface bounds a strictly convex body, by the classical Hadamard convexity theorem.

Here are the enclosing calculations used by the short Python checker. Extend $\Phi$ off the sphere as $(x,y)\cdot(w(z)+(c,0))$ with $w=(\cos P,\sin P)$, taking $c=0$ for the original shapes. For a latitude interval $l\le |z|\le h$, write $a_0$ for the upper bound on $|a|$, $C=a_0/2$ for the repair and $C=0$ for an original body. Put $H_0=\sqrt{1-l^2}$, $L=(3\pi/2)(1-l^2)$. Then

$$
 |P'|\le D=L(1+ka_0),\qquad
 |P''|\le E=3\pi h(1+ka_0)+a_0k^2L^2\min(1,3\pi kh/2).
$$

These use $|\eta|\le3\pi|z|/2$. The two components of $w''$ along $w$ and its unit tangent are $-P'^2$ and $P''$, so $|w''|\le\sqrt{D^4+E^2}$. In the Euclidean Hessian the upper-left two-by-two block is zero, its cross column is $w'$, and the last diagonal entry is $(x,y)\cdot w''$. Its norm is therefore bounded by $(A+\sqrt{A^2+4D^2})/2$, where $A=H_0\sqrt{D^4+E^2}$. Passing to the spherical Hessian adds at most $|u\cdot\nabla\Phi|\le H_0(1+C+hD)$. Also $q\ge1-4\beta(1+C)$.

The checker uses the 128 closed rational intervals $[j/128,(j+1)/128]$, substitutes $22/7$ for upper estimates of $\pi$, and rounds square roots upwards by integer arithmetic. In the three rows the resulting lower bounds for $q-\beta\|\nabla^2\Phi\|$ exceed $0.03898,0.16792,0.19134$, respectively. The first row uses $C=1/8$, providing the same bound for the unmodified shape with $C=0$.

## Scope of the literature comparison

Couey’s Phase-1 section applies critical-point counts of the radial function about the coordinate origin. Its stated centered-origin precondition fails for the modulated $k=1$ example. The companion paper gives a separate exact centering argument for the unmodulated phase $a=0$. Its program for modulated variants actually computes a different centroid. In the deposited archive, `certified_catalog.py` lines 71 and 84 call the quadrature-centroid routine on case 6 at the rounded parameters $\beta=0.023,\ a=0.234$. `results/certified_catalog_results.json` records $c_x=-0.0026733681275640307$ for that case, along with one stable contact, one unstable contact and zero undecided boxes. Its §7 identifies the point-valued quadrature centroid as a qualification on the corresponding interval count. The analytic proof above covers both sets of decimal inputs. [Phase-1 report](https://arxiv.org/html/2604.17120v3#S5) · [Companion counter](https://arxiv.org/html/2608.11213v2#S7) · [Deposited code and numerical results](https://doi.org/10.5281/zenodo.21398077)

The exact scalar calculations run with `python -B -S check_fourier_phase_centroid.py`. The analytic argument supplies the first moment, the global critical point count and the implication from positive curvature.
