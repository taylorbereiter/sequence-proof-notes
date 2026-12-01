# How thin a section must be when only two corners lie off the mirror

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Research preprint awaiting external review.

Consider a uniform convex polyhedron with a reflection plane and exactly two vertices outside that plane. Reflection exchanges those two vertices. **If the solid has one strictly stable resting face and one strictly unstable corner, its mirror section must extend more than $(1+\sqrt6)/2\approx1.72474$ times as far in one direction as in the opposite direction from its area centroid.** This test survives every invertible planar stretch and shear. It excludes all centrally symmetric sections, including arbitrarily elongated ones. The section must also have at least eleven sides, and its greatest corner distance from its area centroid must exceed $\sqrt7$ times its least edge-line distance. A section with all its corners on one circle is impossible at every size. [Eleven-sided minimum and the edge bound](one-pair-thirty-edges.md)

The 15-sided mirror section obtained by reflecting the project's new lattice pyramid has opposite-direction ratio below 1.148. The 17-sided section from Regős's examples has ratio below 1.117. **Both complete families are excluded for all tip positions, all positive heights and every invertible affine deformation of the mirror polygon.** [The fifteen-vertex lattice pyramid](mono-unstable-lattice-pyramids.md) · [Regős's seventeen-sided lattice pyramids](https://doi.org/10.1556/096.2025.00142)

## What reflection preserves

Write the tips as $(p,H)$ and $(p,-H)$ with $H>0$. Write $K$ for the section, the convex hull of $p$ and all the fixed vertices. It is also the orthogonal projection of the whole solid. Each half is a pyramid over $K$. If $g$ is the area centroid of $K$, the volume centroid of the full solid is $(c,0)$, where $c=(3g+p)/4$.

A fixed corner $w$ is strictly unstable in space exactly when it is a strictly unstable corner of $K$ about $c$. In fact, every radial comparison at $(w,0)$ depends only on the projection of the other point, and the fiber of any true fixed corner consists of that point alone. If $p$ is a corner of $K$, it represents the vertical edge joining the tips. Each tip has strictly negative comparison to the opposite tip. Its comparison to a true fixed corner is $(p-c)\cdot(w-p)-H^2$. Thus the exact number of strictly unstable vertices is the number of strictly unstable corners of $K$ other than $p$, plus two precisely when

$$
H^2>M,\qquad M=\max_{w\ \mathrm{fixed}}(p-c)\cdot(w-p).
$$

If $K$ has at least two strictly unstable planar corners, this already gives at least two strictly unstable spatial corners. Either two of them are fixed, or $p$ itself is strictly unstable in the plane, in which case $M<0$ and both tips are unstable. The project's planar centroid theorem supplies the required two corners for every section with at most nine sides. A polygon inscribed in a circle has two such corners about any interior reference point. In particular a polyhedron with at most ten vertices and only this one off-plane pair always has at least two strictly unstable vertices. [Nine-sided centroid theorem and exact certificate](upright-pyramid-nine-sides.md) · [Cyclic polygon and supporting-face proof](cyclic-face-overhang.md)

For the cyclic-section conclusion, one may also allow arbitrarily many exchanged vertex pairs, provided every nonfixed vertex is at the same absolute height. Each corner of the section is an extreme point of the projection. Its fiber is either one fixed vertex or a segment with two tips at globally extremal heights. In the latter case the two tips above a strictly unstable section corner are themselves strictly unstable. All other projected points give a strictly negative horizontal term, and the vertical term is nonpositive.

## The directional width obstruction

A unique strictly stable face must be the unique closest supporting face plane to the volume centroid. Indeed every nearest plane touches the centered inscribed ball at a point in the relative interior of its face. Reflection therefore fixes the unique nearest face. It is vertical, and its intersection with the mirror plane is an edge $E$ of $K$ containing $p$. A nonvertical facet is exchanged with a distinct partner.

**Every qualifying solid in this reflection class has at least 30 edges.** Let the section have $k$ sides. The complete decagon exclusion gives $k\ge11$. If $p$ is a section corner, the solid has $k+1$ vertices and $2k-2$ triangular faces, giving $3k-3\ge30$ edges. If $p$ is inside a section edge, it has $k+2$ vertices, one vertical quadrilateral and $2k-2$ triangular faces. This gives $3k-1\ge32$ edges. An interior point $p$ would leave all faces in reflected pairs. [Decagon proof and arithmetic replay](one-pair-thirty-edges.md)

Let $n$ be the outward unit normal of $E$ in the mirror plane. With coordinates based at $g$, define $a=\max_{w\in K}n\cdot w$ and $b=-\min_{w\in K}n\cdot w$. Then $p\cdot n=a$. One has $a/2\le b\le2a$. For example, triangulate $K$ from an extreme vertex $v$. Averaging the triangle-centroid equations gives $-v/2$ as a convex combination of the opposite edge midpoints, so $-K/2\subseteq K$.

Now put the origin at $c$. The distance to $E$ is $r=3a/4$, and the support distance in the opposite direction is $Br=b+a/4$. The plane

$$
-\frac{n\cdot x}{Br}+\frac{1+1/B}{H}z=1
$$

supports the solid. Its inequality holds at every fixed vertex and both tips, and equality holds at the upper tip and an opposite support point. The unique nearest vertical plane is strictly nearer to the origin than this differently oriented plane. Equality would give a second tangency point of the centered inscribed ball. Hence

$$
B>1,\qquad H^2>r^2\frac{B+1}{B-1}.
$$

For the solid to have just one unstable corner its tips must both fail to be strictly unstable, so $H^2\le M$. Return to the area-centroid coordinates and let $R=\max_{w\in K}|w|$. As $n\cdot(2p-w)\ge a$, we obtain

$$
M=\frac3{16}\max_{w\ \mathrm{fixed}}\bigl(|w|^2-|2p-w|^2\bigr)\le\frac3{16}(R^2-a^2).
$$

Together these inequalities yield the more precise necessary condition

$$
2b>a,\qquad \frac{R^2}{a^2}>1+6\frac{a+b}{2b-a}.
$$

Since $b\le2a$, the right-hand side is at least 7. Replacing $a$ by the minimum distance from $g$ to a supporting edge line gives the stated radius bound.

## An obstruction that survives every affine deformation of the section

Let $\sigma$ be the largest opposite-direction support ratio of the section about its area centroid $g$. Equivalently, it is the least $\lambda$ such that $-(K-g)\subseteq\lambda(K-g)$. This formulation shows affine invariance. It suffices to check the outward normals of the edges of $K$. The centroid inclusion above gives $1\le\sigma\le2$.

Use orthogonal coordinates based at $g$ with the nearest vertical face at $x=a$. By choosing the tangent direction along its edge, write $p=(a,t)$ with $t\ge0$. The volume centroid is $(a/4,t/4,0)$. Some fixed corner $w$ must prevent the tips from being strictly unstable. Thus

$$
H^2\le\frac34\bigl[a(w_x-a)+t(w_y-t)\bigr]\le\frac34 t(w_y-t).
$$

In particular $t>0$. Write $L=\max_{w\in K}w_y$ and $J=-\min_{w\in K}w_y$. We have $L\ge t+4H^2/(3t)$ and $J\ge L/\sigma$. The solid has a fixed corner on each side of the plane $y=t/4$. Their distances from its centroid are respectively at least

$$
L-t/4\ \ge\ 3t/4+4H^2/(3t)\ \ge\ 2H,\qquad
J+t/4\ \ge\ t(1/\sigma+1/4)+4H^2/(3\sigma t)\ \ge\
H\sqrt{\frac{4(\sigma+4)}{3\sigma^2}}.
$$

The projection onto the $xz$ plane is contained in the triangle with vertices $(-b,0),(a,H),(a,-H)$. On the separating plane $y=t/4$, squared distance from the centroid is therefore at most $\max\{(b+a/4)^2,r^2+H^2\}$, by convexity of squared distance. The width proof gave $r^2+H^2<3H^2/2$ since $B\le3$. It also gave $(b+a/4)^2/H^2<B^2(B-1)/(B+1)$. The last expression increases in $B>1$, and $B=(4b/a+1)/3\le(4\sigma+1)/3$.

Define $\sigma_*$ as the unique root between $1$ and $2$ of

$$
\frac{(4\sigma+1)^2(2\sigma-1)}{18(\sigma+1)}
=\frac{4(\sigma+4)}{3\sigma^2}.
$$

The left side increases, the right side decreases, and exact rational endpoint tests give $1.64748<\sigma_*<1.64749$. At this root the common value is below 4. If $\sigma\le\sigma_*$, the two displayed corner-distance bounds are both strictly greater than the maximum distance on the separating plane. This also uses $4(\sigma+4)/(3\sigma^2)\ge2$ for $\sigma\le2$.

Maximize squared distance over each closed half of the solid. The two maxima must lie strictly off the cut. Each is a strictly unstable true corner. Indeed a short segment from such a maximizer toward any other point stays on its side, and a nonnegative first derivative would give an immediate strict increase by the quadratic term. The two corners are distinct. This proves the necessary inequality $\sigma>\sigma_*$.

## A stronger bound from one shadowing corner and its opposite point

Translate the planar origin to the volume centroid $c$ and use the same coordinate directions. Write $p=(r,T)$ for the projection of the tips, where $T=3t/4>0$. The section's area centroid is now $g=-p/3$. Some fixed corner $w=(x,Y)$ prevents the upper tip from being strictly unstable. The supporting line gives $x\le r$, and the tip comparison gives

$$
T(Y-T)\ge H^2+r^2-rx.
$$

In particular $Y>0$. Let $s=\sigma$, $u=(1+1/s)/3$ and $C=u+1/s=(s+4)/(3s)$. By the definition of $s$, the point $z=g-(w-g)/s=-up-w/s$ belongs to the section. Its $y$ coordinate is negative. Squaring the bound for $Y$ and applying the arithmetic–geometric mean inequality gives

$$
|w|^2\ge x^2+4(H^2+r^2-rx)\ge r^2+4H^2.
$$

The same argument applied to $uT+Y/s$ gives

$$
|z|^2\ge(ur+x/s)^2+\frac{4C}{s}(H^2+r^2-rx)
\ge C^2r^2+\frac{4C}{s}H^2.
$$

For both lines the expression before the last inequality decreases as $x$ increases to $r$. In the second line its derivative is at most $-2Cr/s$.

Squared distance on the separating plane $y=0$ is at most $\max\{B^2r^2,r^2+H^2\}$. From $1<B\le3$ and $H^2/r^2>(B+1)/(B-1)$ we get $r^2+4H^2>B^2r^2$. Thus the positive side always contains a strictly unstable vertex. **When there is only one unstable vertex it must lie on the tangential side of the separating plane that contains the two tips.**

The negative side also gives a strictly unstable vertex if

$$
B^2\le C^2+\frac{4C}{s}\frac{B+1}{B-1}.
$$

Indeed the strict height bound then gives $|z|^2>B^2r^2$. Also $C\ge1$ and $4C/s\ge2$ for $1\le s\le2$, so $|z|^2>r^2+H^2$. The left side of this test increases in $B$ and the right side decreases. Substitute its largest possible value $B=(4s+1)/3$. At this value the difference, after multiplication by $B-1$, factors as

$$
(B^2-C^2)(B-1)-\frac{4C}{s}(B+1)
=\frac{16(s+1)(s^2+2)(4s^2-4s-5)}{27s^2}.
$$

It is nonpositive whenever $s\le(1+\sqrt6)/2$. This proves the stated strict lower bound, including exclusion at equality.

## Solving every height for a fixed section and tip

Use coordinates based at $c$. For a counterclockwise edge from $u$ to $v$, let $e=v-u$, $n=(e_y,-e_x)$, $L=|e|^2$, $A=n\cdot u>0$, $D=A-n\cdot p\ge0$. If $D=0$ the corresponding vertical face is strictly stable exactly when $e\cdot u<0<e\cdot v$. Otherwise the two faces above and below this edge are triangles. For $X=H^2$, the upper plane foot has tangent coordinate $e\cdot x=0$ and relative height

$$
q=z/H=\frac{AD}{LX+D^2}.
$$

It is inside the triangle exactly when $q<1$ and

$$
(1-q)e\cdot u+q e\cdot p<0<(1-q)e\cdot v+q e\cdot p .
$$

Multiplying by $LX+D^2$ gives three strict affine inequalities in $X$. Their common solution is one interval. The matching lower triangle has the same stability. Sorting these linear events and the apex threshold $M$ checks every positive height, including all intervening equality cases. For rational input the calculation is exact in rational squared height.

Reflecting the 14-sided lattice pyramid and taking the convex hull gives a 42-edge solid with 16 corners and 28 faces. It has three stable faces and one unstable corner at height 20. At height 100,000 it has one stable face and three unstable corners. The single unstable corner persists only for $H^2\le127604613107/40499264$. A single stable face first occurs at $H^2=4054896414863372975/1085313184$, over a million times that squared threshold. The two respective heights are about 56.13 and 61,124.08.

The checker exhausts 33 positive squared-height events for that section and tip. It exhausts 43 and 20 for the reflected P2 and P3 examples from Regős. An independent hull verifier recomputes the facets, edges, tetrahedral volumes, volume centroid and equilibria at four integer heights. The single standard-Python command below checks the trigonometry-free numerical bound, all height events, the sample hulls, and the embedded nine-sided centroid prerequisite. Extract the archive and enable assertions. [Proof, integer coordinates and complete replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/one-mirrored-pair-height-and-width.zip)

    python -B -S check_all.py
