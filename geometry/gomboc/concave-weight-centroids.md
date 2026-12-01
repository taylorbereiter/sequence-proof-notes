# A sharp product bound for concave functions and a centroid bound in every dimension

Research directed by Taylor Bereiter, with proof development by OpenAI Codex. December 2026. External mathematical review is pending.

Let $\mu$ be a probability measure with a log-concave density on a compact convex body $Q$ in any finite dimension. For any two finite nonnegative concave functions $f,g$ on $Q$,
\[
                  E_\mu[fg]\ \ge\ \tfrac23 E_\mu[f]\,E_\mu[g].
\]
The constant is sharp in every dimension. Take the uniform measure on a rectangular box and $f(x)=x_1$, $g(x)=1-x_1$ with $0\le x_1\le1$.

This yields an affine inclusion for the change in center of mass under a concave weight. Let $b$ be the barycenter of $\mu$ and $b_f$ the barycenter of $f\,d\mu/E_\mu[f]$, assuming $E_\mu[f]>0$. Then
\[
                        3b_f-2b\in Q .
\]
Indeed every nonnegative affine functional $g$ on $Q$ satisfies $3g(b_f)\ge2g(b)$. The rectangular example gives equality on a supporting hyperplane.

In particular, for any convex body in $\mathbb R^{d+1}$, let $Q$ be its orthogonal projection onto a hyperplane, $b$ the centroid of the projected body, and $z$ the projection of the original volume centroid. Fiber length is concave on $Q$, so **$3z-2b\in Q$ in every dimension**. The same example, realized by a box with a linear roof, shows that the factor $1/3$ in $z\in b+(Q-b)/3$ is optimal. The three-dimensional application gives an eleven-corner minimum for a mono-unstable prismatoid outline and a twenty-eight-edge lower bound for a reflection-symmetric mono-monostatic polyhedron. [Three-dimensional application](prismatoid-eleven-corner-outline.md)

There is also a covariance consequence. Center $Q$ at the mean of $\mu$ and let $\Sigma$ be the covariance matrix. For $q$ in the polar $Q^\circ=\{q:q\cdot x\le1\ \text{on }Q\}$, use $f(x)=1-q\cdot x$. It has mean one, and the weighted center is $-\Sigma q$. Hence $-3\Sigma Q^\circ\subseteq Q$, or $p^\mathsf{T}\Sigma q\ge-1/3$ for any two polar points $p,q$.

## The interval variance bound

Write $X$ for a random variable on $[0,1]$ with log-concave density and $m=E[X]$. Then
\[
                          3\,\mathrm{Var}(X)\le m(1-m).
\]
To see this, match $m$ by a normalized density proportional to $e^{2tx}$ on $[0,1]$. As $t$ goes from $-\infty$ to $\infty$, its mean increases continuously from zero to one, with derivative twice its strictly positive variance. The original density exceeds the exponential on an interval by log concavity. A quadratic minus its secant through the endpoints of that interval is nonpositive inside and nonnegative outside. Since the densities have the same mass and mean, this comparison for the quadratic $x^2$ shows that the original variance is at most the exponential variance. If the densities differ, equality of mass and first moment excludes a single endpoint crossing, and their positive difference set has positive length.

For $t\ne0$ the exponential has
\[
 m=\tfrac12(1+\coth t-1/t),\qquad
 \mathrm{Var}(X)=\tfrac14(t^{-2}-\operatorname{csch}^2 t).
\]
Multiply $m(1-m)-3\,\mathrm{Var}(X)$ by $2t^2\sinh^2t$. The result is
\[
 t^2+\tfrac t2\sinh(2t)-\cosh(2t)+1.
\]
Its constant, quadratic and fourth-degree coefficients vanish. For $k\ge3$ its coefficient of $t^{2k}$ is $2^{2k-2}(2k-4)/(2k)!>0$. At $t=0$ the measure is uniform and the variance inequality is an equality.

## From affine functions to concave functions

First take a probability on $[0,1]$ with log-concave density and any nonnegative concave function $g$. The ratio $g(x)/(1-x)$ is nondecreasing on $[0,1)$ by concavity. Relative to the probability weighted by $1-X$, its covariance with $X$ is nonnegative. Consequently
\[
 \frac{E[Xg]}{E[g]}\ge\frac{E[X(1-X)]}{1-m}
 =m-\frac{\mathrm{Var}(X)}{1-m}\ge\tfrac23m .
\]
The zero-mean cases are immediate. Reflecting the interval also gives the result for $1-X$ in place of $X$. Positive combinations of $X$ and $1-X$ give it for every nonnegative affine function.

Now take two nonnegative concave functions $f,g$ and put $c=2E[f]/3$. If $f\ge c$ everywhere the claim follows directly. Otherwise the superlevel set $\{f\ge c\}$ is an interval of positive length when $E[f]>0$. Interpolate $g$ at its two endpoints by an affine function $L$. Concavity implies $g\ge L$ inside and $g\le L$ outside. In particular $L\ge0$ everywhere. Thus $(g-L)(f-c)\ge0$, and the affine case gives
\[
                 E[g(f-c)]\ge E[L(f-c)]\ge0 .
\]
Endpoint limits can be used throughout since a density gives endpoints zero mass.

## Localization in a convex body

A counterexample would have a number $a$ with $3E[fg]/(2E[g])<a<E[f]$. If $\rho$ is the ambient density, the two functions $\rho(f-a)$ and $\rho g(2a/3-f)$ both have strictly positive integrals. Work on a slightly smaller convex body compactly contained in the interior of the common support, preserving the strict margins. There the finite concave functions and the positive log-concave density are continuous. Set each test on the boundary equal to its minimum with zero and set it equal to zero outside. The resulting integrable functions on the whole space are lower semicontinuous. In the relative affine hull the dimension-one case is already established.

Kannan, Lovász and Simonovits's Lemma 2.1 gives a segment on which both integrals are positive with a weight $\ell^{d-1}$ for a nonnegative affine function $\ell$. Intersect it with the smaller body. A segment entirely on the boundary cannot pass either strict test. The remaining segment carries the density $\rho\,\ell^{d-1}$, which is log-concave. The interval result contradicts the two inequalities, since on this segment the normalized average of $f$ exceeds $a$ and the average of $f$ under the $g$ tilt is below $2a/3$. A point segment cannot satisfy both inequalities either. [Kannan, Lovász and Simonovits, Lemma 2.1](https://www.renyi.hu/~miki/KannanLovSimIso.pdf)

## Relation to earlier inequalities

For a uniform interval the sharp lower constant $2/3$ is classical. Csiszár and Móri determine the whole range of the ratio, including its upper endpoint $4/3$. Heinig and Maligranda give a characterization of one-dimensional weighted inequalities using tent functions. Barza and Niculescu give a reverse product inequality for uniform convex bodies, with lower coefficient $2/(d+2)$ in the case of two first powers. The argument above gives the sharp common lower coefficient for all log-concave probability densities and all dimensions. [Csiszár and Móri, Theorem 4.2](https://www2.math.ethz.ch/EMIS/journals/JIPAM/images/192_07_JIPAM/192_07.pdf) · [Heinig and Maligranda, Theorem 5.3](https://www.diva-portal.org/smash/get/diva2%3A978897/FULLTEXT01.pdf) · [Barza and Niculescu, Theorem 6 and Corollary 3](https://doi.org/10.5486/pmd.2006.3197)

Sharp bounds on the Euclidean separation of the two projected centroids in units of directional width were developed by Myroshnychenko, Tatarko and Yaskin. Myroshnychenko, Ryabogin, Tatarko and Yaskin subsequently related those width constants to the displacement of the boundary centroid. The inclusion proved here uses homotheties about the centroid of the projected body. [Projection and directional width](https://arxiv.org/abs/2212.14456) · [Boundary centroid and directional width](https://arxiv.org/abs/2611.11635)
