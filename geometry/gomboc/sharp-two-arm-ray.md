# How far can two ascending chains reach behind their root?

Research directed by Taylor Bereiter. Mathematical development and exact arithmetic checks by OpenAI Codex. December 3, 2026. Research note awaiting external review.

Let \(p\) be a unit vector. From \(p\) grow two chains of points, taking four steps away from the root in the first chain and two in the second. On each edge from a parent \(v\) to a child \(x\), require \(x\cdot(v-x)\ge0\). The convex hull of all these points can meet the ray opposite \(p\) **at most \(0.268860988851\) root radii** from the origin. A configuration in the plane attains the sharp value \(0.26886098885036\ldots\). The upper bound holds in every Euclidean dimension, even when the two chains are skew.

More precisely, let \(w\) be the unique root in \((0,1)\) of
\[
12w^6-20w^3+3w+5=0 .
\]
The sharp value is \(C=w^5/(3-4w^5)\). Thus \(-0.269p\) lies outside the hull. In a centered homogeneous convex polyhedron, an opposite contact at distance at least one third of a root radius must use a corner outside such a prefix. The construction establishing sharpness below imposes only the ascent constraints. [Earlier depth-five criterion](opposite-depth-five.md) · [Exact algebraic checker](check_sharp_two_arm_ray.py)

## Arbitrary chain lengths

Let the step counts be \(m\ge n\ge1\), with \(m\ge2\). On \(0\le b\le\pi/m\) put
\[
 a_m(b)=\cos^{m+1}\!\left(\frac{\pi+b}{m+1}\right),
 \qquad
 b_n(b)=\cos^{n+1}\!\left(\frac{\pi-b}{n+1}\right).
\]
If the functions cross on this interval, let \(\beta\) be their unique point of equality. The sharp negative-ray coefficient is
\[
 C_{m,n}=\frac{a_m(\beta)}{\cos\beta}.
\]
If they do not cross, the sharp coefficient is \(\cos^m(\pi/m)\), attained by the long arm alone. At a crossing at \(\pi/m\) the two expressions agree. When \(m=n\) the crossing is zero. The elementary case \(m=n=1\) gives zero because both children have nonnegative projection on \(p\). For example, \(C_{3,1}=1/7\), \(C_{4,1}=1/4\), and \(C_{6,2}=27/64\).

The upper bound also applies to a larger rooted tree if every point being tested has depth at most \(m\), and every tested point deeper than \(n\) descends from one fixed child of \(p\). The angle constraints hold on every edge on the corresponding routes. Arbitrary branching below that first child is allowed.

## One plane bounds every point

For any chain starting at \(y\) and making at most \(k\) steps, a unit target direction \(t\) gives the support bound
\[
 t\cdot x_{\rm end}\le |y|\cos^{k+1}\!\left(\frac{\angle(y,t)}{k+1}\right)
 \qquad(k\ge1).
\]
A zero starting vector or zero intermediate vector forces every later vector to vanish. Otherwise an edge turning through angle \(\theta\) contracts the norm by a factor at most \(\cos\theta\). For a positive endpoint projection, multiply the cosines of the turns and the cosine of the endpoint's angle with \(t\). Spherical triangle inequality makes the sum of these angles at least the starting angle with \(t\). Concavity of \(\log\cos\) then gives the bound. A nonpositive projection already obeys the bound. Repeating an endpoint pads any shorter prefix to length \(k\).

Write \(d\) for the angle between \(p\) and the first long-arm child. In the crossing case put \(b=\min(d,\beta)\). Choose a unit vector \(u\) obtained by rotating \(p\) toward this **one fixed child** through angle \(b\). Thus \(u\cdot p=\cos b\), and this test direction works simultaneously for every point of both chains. A zero first child can be treated by setting \(b=0\).

The support bound with target \(-u\) makes the short-arm projections, divided by \(\cos b\), at most \(b_n(b)/\cos b\). This function is increasing, so the result is at most \(C_{m,n}\).

If \(d\le\beta\) the test points straight at the first long-arm child. Its norm is at most \(\cos d\). All its descendants have at most \(m-1\) further steps, yielding the bound \(\cos^m(\pi/m)\) after division by \(\cos d\). This quantity is at most \(C_{m,n}\), since \(a_m(b)/\cos b\) decreases on \([0,\pi/m)\) to \(\cos^m(\pi/m)\). The logarithmic derivative is \(\tan b-\tan((\pi+b)/(m+1))\).

If \(d\ge\beta\), every descendant's unnormalized projection is at most
\[
 \cos d\;\cos^m\!\left(\frac{\pi-d+\beta}{m}\right)
 \ \le\ \cos^{m+1}\!\left(\frac{\pi+\beta}{m+1}\right).
\]
The last step is the same cosine concavity applied to the first turn and \(m\) equal angles. Division by \(\cos\beta\) completes the bound. Convex combinations preserve it, so any point \(-cp\) in the hull satisfies \(c\le C_{m,n}\).

For the no-crossing case take \(\beta=\pi/m\) in the same argument. The function \(a_m\) decreases and \(b_n\) increases. At zero \(a_m\ge b_n\), by cosine concavity with extra zero turns. Thus \(b_n(\pi/m)\le a_m(\pi/m)\) in this case, as required. For \(m=2\) there is always a crossing strictly before \(\pi/2\), so no division by zero is needed.

## Planar configurations attaining the bound

At an interior crossing set \(\delta=(\pi+\beta)/(m+1)\) and \(\tau=(\pi-\beta)/(n+1)\). Starting at \((1,0)\), put point \(j\) of the long arm at angle \(j\delta\) and radius \(\cos^j\delta\). Put point \(j\) of the short arm at angle \(-j\tau\) and radius \(\cos^j\tau\). Each edge meets the ascent condition with equality. Both terminal points have the same projection on \(-u\) when \(u\) has angle \(\beta\). Since \(\delta>\beta\), their signed transverse coordinates have opposite signs. The segment joining them therefore contains \(-C_{m,n}p\). The same argument works for a crossing at zero. For a crossing at \(\pi/m\), or for no crossing, \(m\) equal turns of \(\pi/m\) place the long endpoint on the negative ray at the stated radius.

The sharp value is also the supremum for strictly positive ascent on every edge in nontrivial cases. Multiply the radius at depth \(j\) in the displayed configurations by an additional factor \((1-\varepsilon)^j\) and let \(\varepsilon\downarrow0\). Unused short arms in the long-arm-only construction may be chosen with strict ascent.

For four and two steps, the crossing is at \(\beta\approx0.44846661\) radians. The two terminal points are approximately \((-0.31008022,0.08566543)\) and \((-0.08656260,-0.37886856)\). About 81.56 percent of the weight on the first gives the extremal ray point.

For the exact calculation, the four-step support is larger at zero and smaller at \(\pi/4\), so the crossing is interior. Write \(\cos\delta=z^3,\ \cos\tau=z^5\) and \(w=z^2\). The crossing equation permits this common \(z\in(0,1)\), and \(5\delta+3\tau=2\pi\) gives \(T_5(z^3)=T_3(z^5)\) for the cosine Chebyshev polynomials. Expansion gives the sextic above. Its coefficient sequence has two sign changes. One positive root is 1 and another lies strictly between \(0.82\) and \(0.83\), proving uniqueness in \((0,1)\). Since \(\cos\beta=-\cos(3\tau)=z^5(3-4z^{10})\), the coefficient is precisely \(w^5/(3-4w^5)\). The checker isolates it by rational bisection and verifies the endpoint-segment identity modulo the sextic. [Run the standard-Python checker](check_sharp_two_arm_ray.py)

There is also a quantitative consequence for convex combinations. Suppose all available points lie in the unit ball and a mixture gives \(-kp\) for \(k\ge1/3\). Let \(s\) be the total weight on points outside the tested prefixes. The common test direction gives
\[
 s\ \ge\ \frac{(1/3-C)\cos b}{1-C\cos b}\ >\ \frac{579}{7579}\ >\ 7.6\%.
\]
Indeed, the other points have projection at most 1 onto \(-u\), and the tested points have projection at most \(C\cos b\). The fraction increases with \(\cos b\) and decreases with \(C\). The two rational estimates \(\cos b\ge\cos\beta>9/10\) and \(C<269/1000\) give the stated threshold. This is a bound on the weights used to represent the point.
