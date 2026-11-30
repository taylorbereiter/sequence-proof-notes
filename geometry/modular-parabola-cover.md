# A uniform modular parabola covering condition sufficient for actual Munn exceptions

We show that a uniform covering estimate for shifted squares modulo an integer would give exceptions at a positive upper density of cardinalities, with all disk centers allowed.

Fix any \(0<\theta<1/8\). For positive integers \(q\) and real \(b\in[-1/2,1/2]\) form the finite subset of the circle
\[
 E_q(b)=\left\{\frac{(m-b)^2}{q}\bmod1:
       \sqrt{q}\log(2q)\le m\le q^{5/8-\theta},\quad m\in\mathbb Z\right\}.
\]
Let \(g(q)=\sup_{|b|\le1/2}\operatorname{maxgap}(E_q(b))\), with circular wrap included.

**Sufficient condition.** If an integer set \(\mathcal Q\) of positive upper natural density satisfies \(\sqrt q\,g(q)\to0\) along \(\mathcal Q\), the cardinalities \(n\) with \(S(n)>D(n)\) have positive upper natural density. This conclusion would disprove Conjecture 5.2. The covering hypothesis remains open here.

In detail set \(r=\sqrt{n/\pi}\), \(q=\lfloor 2r+1/2\rfloor\), and pass to \(q\in\mathcal Q\). At every center \(u=(a,b)\) let \(R\) denote its \(n\)-th lattice radius, so \(|R-r|=O(r^{-1/3})\) uniformly. Hence \(|2R-q|=O(1)\). Take the east tangent and fix a positive ordinate \(m\) in the displayed range. Its real boundary abscissa is
\[
 x_m=a+\sqrt{R^2-(m-b)^2}
     =a+R-\frac{(m-b)^2}{q}
       +O(q^{-1/2-4\theta}+q^{-3/4-2\theta}).
\]
The first error is the quartic Taylor term and the second is the denominator change. The same formula at ordinate \(-m\) uses \(+b\) instead of \(-b\) in the numerator. Choose
\[
 e_q=\sqrt q\,g(q)+q^{-\theta}=o(1)
\]
along the given set. Every prescribed arc of length \(2e_q/\sqrt q\) meets \(E_q(b)\), for each \(b\). Using arcs on both sides of the target fractional part \(\{a+R\}\), at distance between \(2e_q/\sqrt q\) and \(4e_q/\sqrt q\), gives a strictly interior lattice point and a strictly exterior one at the upper east tangent, each within \(O(e_q/\sqrt q)\) of its own row's real boundary abscissa. Applying the same covering to \(-b\) does so also at the lower east tangent. Thus no arbitrary boundary ties are used for these four probes. Each difference of squared radial distance from \(R^2\) is \(O(e_q\sqrt q)=o(\sqrt R)\) uniformly.

For all four probes, \(\sqrt R|\arg p|\to\infty\) and \(\sqrt R|\arg p|=O(q^{1/8-\theta})=o(R^{1/5})\), uniformly. The [mesoscopic tangent profile](translated-disk-swap-gains.md) hence puts their normalized angular scores at \(+G(\{r\},b)+o(1)\) above the common baseline at the upper tangent, and at \(-G(\{r\},b)+o(1)\) at the lower tangent. Uniform continuity of \(G\) permits \(R\mapsto r\). Swap an interior site on the low side for an outside one on the high side. The common baseline cancels, the radial costs are \(o(\sqrt R)\), and the overlap codegree is at most three. Interchanging coordinates supplies the other tangent normal. For strict \(n\)-site disks take a center with distinct distances, as one can always do by a small perturbation within its strict order cell. This gives, for every relevant full disk,
\[
 \frac{\text{best one-site gain}}{\sqrt r}
   \ \ge\ 2\max_{j=1,2}|G(\{r\},u_j)|-o(1)
\]
uniformly on these cardinalities. With the separate \(O_\epsilon(R^\epsilon)\) bound on a tied shell, the same argument tolerates any last-shell selection.

The [best-center theorem](optimal-centers-and-exchanges.md) ensures that for every \(\eta_n\to0\), the sizes where even one center of a best circular arrangement has \(\max_j|G(\{r\},u_j)|\le\eta_n\) have density zero. Take \(\eta_n\) larger than the uniform vanishing errors along \(q\in\mathcal Q\) and extend arbitrarily with limit zero elsewhere. With only a density-zero set of exceptions, the selected cardinalities therefore have a profitable swap at a center attaining \(D(n)\). Each such \(n\) is a genuine counterexample with \(S(n)>D(n)\).

Finally the interval of \(n\) for which \(\lfloor2\sqrt{n/\pi}+1/2\rfloor=q\) has \((\pi/2)q+O(1)\) integers. If \(\mathcal Q\) has at least \(\delta X\) members through arbitrarily large \(X\), their sum is \(\gg\delta^2X^2\). The corresponding selected sizes consequently have positive upper density. This proves the conditional implication.
