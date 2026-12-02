# An axial second-moment bound using the area of the supporting face

Research directed by Taylor Bereiter. Mathematical analysis and exact arithmetic checks by OpenAI Codex. December 3, 2026. Research note awaiting external mathematical review.

Let a convex three-dimensional body of volume $V$ have a supporting face of area $A>0$. Write $H$ for its full height above that face and $Z\in[0,1]$ for the normalized height of a uniformly chosen point. Set $\mu=E Z$ and $p=AH/(3V)$. The quantity $p$ is the fraction occupied by the pyramid joining the supporting face to a point at height $H$. If $b$ is the usual fraction occupied by the pyramid from the volume centroid to that same face, then $p=b/\mu$.

**The marked face strengthens the lower variance bound**

$$
\operatorname{Var} Z\ \ge\ \frac{\mu^2-\mu}{5}+\frac{3}{40}
             +\frac{2}{5}\sqrt p\,(\mu-\tfrac14)^2.
$$

The first two terms give the sharp lower bound with unspecified base area. The exact optimum at fixed $(p,\mu)$ is given by the parametric formula below. The displayed simpler estimate suffices for a linear test.

## The minimizing profile

Let $F(z)$ be the square root of the density of $Z$, so $\int F^2=1$. Brunn's section theorem makes $F$ nonnegative and concave. Its square at zero is $HA/V=3p$. Write $T_a(z)=\min(z/a,(1-z)/(1-a))$ for $0<a<1$, with endpoint limits $T_0=1-z$, $T_1=z$ almost everywhere. Consider

$$
G(z)=\sqrt{3p}\big((1-z)+uT_a(z)\big),\qquad u\ge0.
$$

For each $a$ there is a unique $u\ge0$ normalizing $\int G^2=1$. The normalization and mean vary continuously with $a$. For $a=0$ the mean is $1/4$. For $a=1$ the profile is affine with the same initial value as $F$. The difference $F-G$ is concave with zero initial value, so it can change from positive to negative at most once in the open interval. Equal total mass implies $E_F Z\le E_G Z$ at this endpoint. Moreover $E_F Z\ge1/4$ by homothety from a topmost point. Thus some $a$ gives the required mean.

For an interior $a$, on $[0,a]$ the function $F-G$ is concave and starts at zero, so its possible signs are first positive, then negative. On $[a,1]$, $G$ is a positive multiple of $1-z$ while $F(z)/(1-z)$ is nondecreasing. The possible signs of $F^2-G^2$ on the whole interval are therefore $+,-,+$. If the densities differ, equal mass and mean force all three signs on sets of positive measure. Subtracting from a convex test function its secant through the two sign changes shows $E_F\phi(Z)\ge E_G\phi(Z)$. The inequality is strict for strictly convex $\phi$ when the densities differ. At $a=1$, equality of means forces equality of the densities. If $\mu=1/4$, comparison with the decreasing cone density $3(1-z)^2$ using monotonicity of $F(z)/(1-z)$ forces that cone density, and $p=1$. If $p=1$, concavity and normalization give it directly. Endpoint section values agree with their one-sided limits for a compact full-dimensional body.

The squared profile $G^2$ is attained by parallel homothetic polygonal sections of linear scale $G$, meeting at height $a$. Sharpness is in the class of all convex bodies with these data. A specified face lattice or equilibrium count may strengthen it. The related upper convex-order comparison with a frustum has an existing proof. [Earlier frustum comparison](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/retained-centroid-frustum.md) · [Izmestiev, Lemma 6.4, for the unrestricted width-only variance bounds](https://doi.org/10.1007/s10711-023-00789-9)

## Calculation and a linear consequence

Put $D=1+(2-a)u+u^2=1/p$. Direct integration gives

$$
\mu=\frac{1+2u(1+a-a^2)+(1+2a)u^2}{4D},
\qquad E_G Z^2=\frac{1+u(2+2a+2a^2-3a^3)+(1+2a+3a^2)u^2}{10D}.
$$

For $u>0$ and $a>0$, the excess variance over $(\mu^2-\mu)/5+3/40$, divided by $(\mu-1/4)^2$, equals

$$
\frac{2[4u^2+17u+16-a(4u+12)]}{5u(2u+3-2a)^2}.
$$

The square $(2u+3-2a)^2$ is smaller than the bracket by $5u+7+4au-4a^2>0$. Thus this ratio exceeds $2/(5u)$, which exceeds $(2/5)\sqrt p$ because $D>u^2$. The cone endpoint satisfies the claimed bound with equality.

Place the uniform centroid at the origin and write the base wall as $q\cdot x\le1$. Then $Z=\mu(1-q\cdot X)$, and $s=1/\mu-1$ lies in $[1/3,3]$. For $9/4\le s\le3$, the new bound becomes

$$40\operatorname{Var}(q\cdot X)\ge 3s^2-2s+3+\sqrt{b(1+s)}(3-s)^2.$$

For fixed $b$, its right side increases over this interval whenever $b(1+s)\le1$. Its derivative is at least $6s-2-2(3-s)>0$. For a polyhedron let $b_i$ be its facet-pyramid fractions and $E_i$ the area mean on facet $i$. The divergence theorem gives

$$
T=\sum_i3b_i E_i[(1-q\cdot x)^2]=3+5\operatorname{Var}(q\cdot X).
$$

Indeed integrate the divergence of $x(1-q\cdot x)^2$ and use $E(q\cdot X)=0$. It follows that **if $\mu<4/13$**, then

$$
T>\frac{603+9\sqrt{13b/4}}{128}
  \ \ge\ \frac{603}{128}+\frac{117}{512}b.
$$

The last inequality uses $13b/4\le1$. It is a linear constraint on the repeated-wall row total and the original facet-pyramid mass. It gives a test of a proposed set of weights without computing a new matrix or subdividing a parameter interval.

The stronger hypothesis $s>7/3$ gives

$$T>\frac{29}{6}+\frac{1}{18}\sqrt{\frac{10b}{3}}
        \ \ge\ \frac{29}{6}+\frac{5b}{27}.$$

This follows by the same monotonicity at $s=7/3$, where $3s^2-2s+3=44/3$, $(3-s)^2=4/9$, and $10b/3\le1$. [Resting-face width criterion](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/stable-face-support-width.md)

[Download the proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-axial-and-marked-facet-covariance.zip)
