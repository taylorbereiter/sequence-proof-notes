# A single exchange improves almost every translated lattice disk

For each cardinality \(n\), translate the center of a disk uniformly in the unit square and take its \(n\) nearest integer sites. Let \(M_n\) be the number of additional squares gained by the best single exchange of an occupied site for an omitted lattice site, with zero allowed. For every sequence \(\eta_n\to0\), the probability that \(M_n>\eta_n n^{1/4}\) tends to one. More quantitatively, the limiting upper proportion with gain at most \(h(n/\pi)^{1/4}\) is \(O(h^{2/3})\) for \(0<h\le1\). The cardinality is fixed throughout each center experiment. Peter Munn's conjecture asks whether at least one center attains the global optimum at almost every cardinality. The exceptional centers in this theorem can still include such a center. [Original conjecture, §5](https://oeis.org/A051602/a051602_2.pdf)

Let \(D=D_R(u)\), \(D^0=D_R(0)\), \(u=(a,b)\in[-1/2,1/2]^2\). Write \(\sigma_p={\bf1}_{D}(p)-{\bf1}_{D^0}(p)\) and \(e_\theta=(\cos\theta,\sin\theta)\). Use the angular discrepancy
\[
 T(\theta)=\sum_p\sigma_p{\bf1}_{p\cdot e_\theta>0}-2R u\cdot e_\theta .
\]
Either convention on a half-plane boundary changes this quantity by \(O(1)\) uniformly. The nonzero \(\sigma_p\) lie in an annulus of bounded width, and its intersection with a line through zero consists of two bounded segments. For \(\big||p|-R\big|=O(1)\) the translated one-site expansion is
\[
 F_D(p)=C(R,u)-|p-u|^2+T(\arg p)+O(1),                         \tag{1}
\]
uniformly, whether or not \(p\in D\). Here \(F_D(p)\) counts squares with the other three vertices in \(D\), and \(C(R,u)=(|D^0|-1)/2+|u|^2\). To obtain (1), expand the indicators of the three other vertices about \(D^0\). The centered degree equals \((|D^0|-1)/2-|p|^2+O(1)\). Each signed edit \(q\) adds its semicircle indicator, apart from \(O(1)\) exceptional sites near quarter-turns of \(p\). The terms involving two or more edits cost \(O(1)\), since a square with \(p\) and two additional annular vertices must use an exceptional site. These are equations (3) and (4) and their geometric estimates in the earlier preprint. Finally \(2R u\cdot e_{\arg p}=2u\cdot p+O(1)\). This also proves (1) for an omitted \(p\). [Centered scores and codegrees](https://github.com/taylorbereiter/sequence-proof-notes/blob/a1ab481d22ab0b317694abe4f66b39420304986b/geometry/uniform-third-term.md#a-point-score-on-a-centered-disk)

Set \(f=\{R\}\), define \(P_{f,b}(y)=\lfloor f+b-y\rfloor-\lfloor f-b-y\rfloor-2b\), and let
\[
 I(f,b,t)=\int_0^t P_{f,b}(x^2/2)\,dx .
\]
The integrand belongs to \(\{-q,1-q\}\), where \(q=\{2b\}\), and is periodic of mean zero as a function of \(y=x^2/2\).

**Tangent limit.** Uniformly in \(u\) and \(|t|\le T_0\) for any fixed \(T_0\),
\[
 \frac{T(t/\sqrt R)-T(0)}{\sqrt R}=I(\{R\},b,t)+o(1).           \tag{2}
\]
In fact the error tends to zero uniformly when \(T_0=o(R^{1/5})\). In particular, the local difference between angles \(\pm t/\sqrt R\) tends to the jump \(2G(\{R\},b)\) after normalization whenever \(t\to\infty,\ t=o(R^{1/5})\), where
\[
 G(f,b)=\int_0^\infty P_{f,b}(x^2/2)\,dx
       =\frac1{\pi}\sum_{m\ge1}\frac{\sin(2\pi m b)\cos(2\pi m f-\pi/4)}{m^{3/2}}.     \tag{3}
\]

For \(t>0\), the difference of open semicircles adds an upper wedge at the point with vertical positive radius and subtracts its negative. Matching the sites of the two wedges by \(p\mapsto-p\) cancels \(D^0\). Endpoint conventions on the two boundary rays have \(O(1)\) effect on the signed annular sum. Write a site in the upper wedge as \((-X,Y)\), \(X,Y\) nonnegative integers, \(X\le Y\tan(t/\sqrt R)\). Only sites within bounded distance of radius \(R\) affect the signed count. They have \(Y=R+O((T_0+1)^2)\), and changing the wedge condition to \(0\le X\le t\sqrt R\) changes the count by \(O(1+(T_0+1)^3/\sqrt R)\). Indeed only this many endpoint columns can change; in each, the two translated disks differ by \(O(1)\) sites near the top boundary. Up to that error the signed count is
\[
 \sum_{0\le X\le t\sqrt R}\left[
  \left\lfloor b+\sqrt{R^2-(X+a)^2}\right\rfloor
  -\left\lfloor-b+\sqrt{R^2-(X-a)^2}\right\rfloor\right].
\]
The lower endpoints on \(Y\ge0\) coincide here since all these \(X=o(R)\). The two square roots are \(R-X^2/(2R)+O(\eta)\) with \(\eta=C[(T_0+1)/\sqrt R+(T_0+1)^4/R]\), uniformly. With \(x=X/\sqrt R\), either floor can change only when \(x^2/2\) is within \(\eta\) of a fixed residue class modulo one. For \(0\le x\le T_0\) this is a union of \(O((1+T_0)^2)\) intervals of total length \(O(\sqrt\eta+(1+T_0)\eta)\). The first two intervals cost \(O(\sqrt\eta)\); use the inverse derivative \(O(k^{-1/2})\) on successive unit intervals at \(x^2/2\asymp k\). Thus the number of bad grid abscissas divided by \(\sqrt R\) costs this measure plus \(O((1+T_0)^2/\sqrt R)\). The same last term bounds the Riemann-sum error for the step function in (2). Finally
\[
2R\big[u\cdot e_{t/\sqrt R}-u\cdot e_0\big]/\sqrt R
   =2bt+O((1+T_0)^2/\sqrt R+(1+T_0)^3/R).
\]
All listed errors are \(o(1)\) if \(T_0=o(R^{1/5})\). Negative \(t\) follows by the reflected upper wedge, or by reflecting in the horizontal axis, which sends \(b\) to \(-b\) and \(I\) to \(-I\). This proves (2) uniformly, including cap-tangency ties.

For (3), substituting \(y=x^2/2\) gives weight \(y^{-1/2}/\sqrt2\). A bounded primitive of \(P_{f,b}\), resulting from its boundedness and zero period mean, yields a tail \(O(1/t)\) uniform in \(f,b\) for \(t\ge1\). Its Fourier coefficients before the substitution \(f-y\) are \(\sin(2\pi m b)/(\pi m)\) for \(m\ne0\). Apply Fejér truncation to the periodic step function. These approximants remain uniformly bounded with uniformly bounded periodic primitives, so the tails of all their weighted integrals have the same \(O(1/t)\) estimate. On bounded intervals dominated convergence applies away from the discrete discontinuities. Integration of \(e^{-\pi i m x^2}\) on the positive half-line gives \(e^{-\pi i/4}/(2\sqrt m)\) for \(m>0\). Absolute convergence of the resulting series gives the assertion and continuity of \(G\).

For each fixed \(f\), \(G(f,\cdot)\) has only a small sublevel set, uniformly in \(f\):
\[
 \big|\{b\in[-1/2,1/2]:|G(f,b)|\le h\}\big|\ll h^{1/3}.        \tag{4}
\]
For a direct proof truncate the \(y\)-integral at an integer \(M\). Off the at most two knots \(f\pm b\in\mathbb Z\) modulo one, differentiation with respect to \(b\) gives
\[
 G'_M(f,b)=\frac1{\sqrt2}\sum_{\pm}\left[
   \sum_{k=0}^{M-1}(k+\{f\pm b\})^{-1/2}-2\sqrt M\right].
\]
This follows by differentiating the moving endpoints of the constant floor terms; the constant term \(-2b\) accounts for the two subtractions. The expression and its first two derivatives converge uniformly on each compact subinterval avoiding the knots (subtract the integral term when taking the first limit). Hence on those intervals
\[
 \partial_b^3G(f,b)=\frac3{4\sqrt2}\sum_{k\ge0}\left[
 (k+\{f+b\})^{-5/2}+(k+\{f-b\})^{-5/2}\right]\ge\frac{3}{2\sqrt2}.
\]
If a subset of length \(m>0\) in one such interval has \(|G|\le h\), choose four of its points with successive gaps \(\ge m/8\), e.g. using its measure quantiles. The third divided difference has absolute value \(O(h/m^3)\), and equals \(G'''(\xi)/3!\) at an intermediate point. Summing over the at most three subintervals proves (4).

## Tangent columns and a common threshold

Use \(x=\lfloor R+a\rfloor-j\) with integer \(j\ge1\). Write \(\alpha=\{R+a\}\), \(d=j+\alpha\), \(\tau=\sqrt{2Rd-d^2}\), \(t=\sqrt{2d}\). The endpoints in that column have real ordinates \(b\pm\tau\). In each fixed finite collection of these columns, the nearest inner and outer integer sites at the upper and lower endpoints have angular discrepancies, after subtracting \(T(0)\) and dividing by \(\sqrt R\), of \(+I(f,b,t)+o(1)\) above and \(-I(f,b,t)+o(1)\) below. Their angles differ from \(\pm t/\sqrt R\) by \(O_j(1/R)\), which changes the normalized discrepancy by \(o(1)\) by (2), since \(I\) is uniformly Lipschitz in \(t\). Squared-radius differences from \(R^2\), normalized by \(\sqrt R\), are \(2t\) times the signed vertical rounding errors, up to \(o(1)\). Write \(z_+=\{b+\tau\}\), \(z_-=\{b-\tau\}\). Away from endpoints that are integers, the four normalized scores, relative to the common baseline \(C(R,u)-R^2+T(0)\) in (1), are therefore
\[
\begin{array}{c|cc}
 &\text{occupied}&\text{omitted}\\\hline
\text{upper}&I+2tz_+&I-2t(1-z_+)\\
\text{lower}&-I+2t(1-z_-)&-I-2tz_- .
\end{array}                                                     \tag{5}
\]
At a tied endpoint the site exactly on the circle is occupied and the next strictly exterior site is at vertical distance one; the corresponding limiting formulas should use that convention. Such endpoints are null events in the center-area application.

The column phases alone cannot force an improvement for every possible set of rounding phases across finitely many columns. Indeed \(-qt\le I\le(1-q)t\). At \(\tau\bmod1\in\{0,1/2\}\) both endpoint fractions are equal and their two possible common values are \(q/2\) and \((1+q)/2\). If \(I>0\) choose the former. The upper omitted and lower occupied scores then lie on the correct sides of zero with margins at least \(t\), since \(2t(1-q/2)-I\ge t\); the other two already have the required signs. If \(I<0\) choose the latter; the two adverse margins are at least \(2t(1+q)/2+I\ge t\). For \(I=0\), any nontied phases work. For \(q=0\) all \(I\) vanish. These choices therefore make every occupied score at least the shared baseline, and every omitted score at most it, across any finite list of columns at this tangent. This is a statement about the limiting model when phases may be assigned freely.

## Typical centers

The converse effect in area requires no independence hypothesis on optimizing centers. Fix a cardinality \(n\), write \(r=\sqrt{n/\pi}\), and for each center \(u\) let \(R_n(u)\) be the \(n\)-th nearest distance. Almost every center has no boundary tie, and then defines a unique \(n\)-site disk. Let \(M_n(u)\) be the greatest gain achievable by a single one-for-one exchange with another lattice site, allowing gain zero. For every \(\delta>0\),
\[
 \big|\{u\in[-1/2,1/2]^2:
     M_n(u)/\sqrt r < 2\max(|G(\{r\},u_x)|,|G(\{r\},u_y)|)-\delta\}\big|
         \longrightarrow0 .                                    \tag{6}
\]
Here and below measure is planar Lebesgue measure. By (4),
\[
 \limsup_{n\to\infty}\big|\{u:M_n(u)\le h\sqrt r\}\big|\ll h^{2/3},\qquad 0<h\le1. \tag{7}
\]
In particular for every sequence \(h_n\to0\) the exceptional area at \(h_n\sqrt r\) tends to zero. Since \(r=\sqrt{n/\pi}\), the gain scale is \(n^{1/4}\). The surviving family of centers may still contain a global optimum at each cardinality.

Pass to any subsequence with \(\{r\}\to f\) on the torus. Uniform disk discrepancy gives \(R_n(u)=r+O(r^{-1/3})\) in all centers by evaluating the count just below and at its \(n\)-th threshold. The count estimate is uniform for translated disks. [Uniform lattice estimate](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/swap-stability-near-disks.md#lattice-estimates-used-in-the-proof)

In particular all tangent limits in fixed columns use phase \(f\), up to \(o(1)\); continuity in \((f,b)\) for finite \(I\) follows either from dominated convergence or the explicit exceptional-interval bounds above. Fix a tangential center coordinate \(b\). If \(G(f,b)\ne0\), choose \(J\) large enough that all \(t=\sqrt{2(j+\alpha)}\), \(j\ge J,\ 0\le\alpha\le1\), give \(|I-G(f,b)|<\delta/16\). For \(G(f,b)>0\), seek a nearly exterior upper endpoint in an even column and a nearly interior lower endpoint in an odd column. Specifically, ensure \(1-z_+<c\delta/\sqrt{j+1}\) in one and \(1-z_-<c\delta/\sqrt{j+1}\) in the other. If \(G(f,b)<0\), choose a lower exterior site with \(z_-<c\delta/\sqrt{j+1}\) and an upper occupied site with \(z_+<c\delta/\sqrt{j+1}\). A sufficiently small absolute \(c>0\) works, using shorter interior subintervals to keep strict separation from ties and a fixed positive margin for rounding errors. By (1) and (5), such an exchange gains at least \((2|G(f,b)|-\delta/2)\sqrt r\) for large \(n\) with any fixed upper column cutoff \(K\). The codegree subtraction in an actual swap is at most three squares and is absorbed. When \(2|G(f,b)|<\delta\) the asserted one-axis lower bound already holds.

Write \(R=R_n(a,b)\). The function \(g(a)=R+a\) is monotone and Lipschitz because the \(n\)-th distance is 1-Lipschitz (translate every site distance bound before taking its order statistic). Also \(g(1/2)-g(-1/2)=1\) by integer periodicity. At fixed \(J\le j\le K\) the phase \(\tau\) differs uniformly from \(\sqrt{2r}\sqrt{j+\alpha}\) by \(o(1)\), for \(\alpha=\{g(a)\}\): the discarded \(-(j+\alpha)^2\) term costs \(O_K(r^{-1/2})\), and replacing \(R\) by \(r\) costs still less. With \(\alpha\) Lebesgue distributed on \([0,1]\), all finitely many phases \(\sqrt{2r}\sqrt{j+\alpha}\bmod1\), \(J\le j\le K\), converge jointly to independent uniform circle variables. For any nonzero integer vector their linear combination is a nonconstant analytic function of \(\alpha\) multiplied by \(\sqrt{2r}\). Nonconstancy follows by taking successive derivatives at any interior point: after a diagonal factor the system is a Vandermonde matrix in the distinct numbers \((j+\alpha)^{-1}\). Its oscillatory integral tends to zero by deleting small neighborhoods of the finitely many stationary points and integrating by parts on the rest. This proves the assertion by Weyl's criterion.

Thus under uniform \(\alpha\), the limiting probability that the required even column is absent is at most \(\prod_{J\le j\le K,\ j\ {\rm even}}(1-c'\delta/\sqrt{j+1})\), with the analogous odd bound. Both tend to zero as \(K\to\infty\), after \(n\to\infty\). Changes of variables for the monotone Lipschitz \(g\) send \(g'(a)\,da\) to Lebesgue measure on a length-one interval, so these bounds apply to \(\int_{\rm bad}g'(a)\,da\). Here the bad set is the set failing the one-axis lower bound for the **full** best gain \(M_n\). It is invariant under \(a\mapsto-a\) because the lattice and square gains are reflection invariant. \(R_n(a,b)\) is even in \(a\), hence \(R'_n(a,b)\) is odd almost everywhere and \(\int_{\rm bad}g'(a)\,da\) equals its plain Lebesgue length. This proves the one-axis estimate for almost every \(b\); exceptional horizontal ties, if any, can be discarded by Fubini. Dominated convergence removes the conditioning in \(b\). Exchanging axes and taking a union bound give (6) on every subsequence, hence along the full sequence. For (7), use (6) with \(\delta=h\) and apply (4) independently to the two coordinates of a uniformly distributed center.
