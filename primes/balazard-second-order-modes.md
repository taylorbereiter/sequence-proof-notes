# When the ordinary and harmonic prime-factor counts have the same mode

For $x\ge 1$, let $A_k(x)$ count the integers $n\le x$ with $\omega(n)=k$, where $\omega$ counts distinct prime factors. Let $B_k(x)$ count them with weight $1/n$. Michel Balazard asked how the maximizing indices of these distributions compare. For all sufficiently large $x$, **every ordinary maximizing index is either equal to or one greater than every harmonic maximizing index**. Each possibility occurs with unique modes on infinitely many intervals. [Balazard, question 7, p. 28](https://www.numdam.org/item/JTNB_1990__2_1_13_0.pdf#page=17)

Let $E$ be the set of cutoffs at which the two modes are not both unique and separated by one. Write $L_X=\log\log X$. There is a positive constant $\delta$ such that
$$
 \int_{E\cap[3,X]}\frac{dx}{x}
 =\delta L_X+O\bigl(\log(2+L_X)\bigr),\qquad
 \liminf_{X\to\infty}\frac{|E\cap[1,X]|}{X}=0,\qquad
 \limsup_{X\to\infty}\frac{|E\cap[1,X]|}{X}=1-e^{-\delta}.
 \tag{1}
$$
Here $|\cdot|$ is length. The same formulas hold for integer cutoffs, using reciprocal sums and cardinalities. They also hold if $E$ denotes only the cutoffs with equal, unique modes. Thus equality has logarithmic density zero but occupies a positive upper proportion of integer cutoffs.

The theorem also applies when both distributions are restricted to squarefree integers, and when both count prime factors with multiplicity, denoted by $\Omega$. The three constants are
$$
\begin{aligned}
 \delta_{\omega} &=1+\gamma+\sum_p\frac{\log p}{p(p-1)},\\
 \delta_{\rm sf} &=1+\gamma+\sum_p\frac{(3p+1)\log p}{(p-1)(p+1)^2},\\
 \delta_{\Omega}&=1+\gamma-\sum_p\frac{\log p}{(p-1)^2}.
\end{aligned} \tag{2}
$$
These formulas sharpen the earlier one-step comparison outside a set of logarithmic measure $O((1+L_X)^{7/2})$. Balazard asked specifically about unrestricted $\omega$. His unimodality theorem and Erdős's earlier result on harmonic weights cover all three cases. [Earlier first-order calculation](https://github.com/taylorbereiter/sequence-proof-notes/blob/e7c95bdcedd02627d3e582ca967aebeac3b29a79/primes/balazard-harmonic-modes.md) · [Balazard's unweighted theorem](https://www.numdam.org/articles/10.5802/aif.1213/) · [Erdős, 1948](https://www.renyi.hu/~p_erdos/1948-08.pdf) · [Balazard's statement of the weighted theorem, p. 21](https://www.numdam.org/item/JTNB_1990__2_1_13_0.pdf#page=10)

Balazard also located the unrestricted ordinary mode at $\lfloor\sum_{p\le x}1/p\rfloor$ whenever the prime reciprocal sum stays sufficiently far from an integer. The separation in (2) describes what happens when the two different weightings reach the same rank change. [Balazard's proposition preceding his list of questions](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.17.pdf#page=14)

## The second term

Put $t=\log x,\ L=\log t$, and $U(z,x)=\sum_k A_k(x)z^k$. In the appropriate Dirichlet series for $U$, factor off $\zeta(s)^z$ and denote the remaining product by $H(s,z)$. At $u=p^{-s}$ the three local factors, in the order of (2), are
$$
 (1-u)^{z-1}(1+(z-1)u),\qquad (1-u)^z(1+zu),\qquad
 (1-u)^z/(1-zu).
$$
Take $R=8/5<2^{3/4}$. For $\Re s\ge3/4,\ |z|\le R$ the factors are uniformly $1+O_R(p^{-2\Re s})$, enlarging the constant for the finitely many smallest primes. Their products are holomorphic in the interior and uniformly bounded. For the last factor $|zu|<1$ throughout. The coefficients at the real parameter $R$ majorize the absolute values of the coefficients for every $|z|\le R$ and have the same product bounds. These facts verify the hypotheses of Chang and Martin's uniform Selberg–Delange theorem with $A=w=R,\ c_0=1/8,\ \delta_0=1/2$ in their notation. [Chang and Martin, definitions A.4 and A.6, Theorem A.13 and formula (A.9)](https://arxiv.org/pdf/1908.00035#page=23)

Near $s=1$ take the analytic branch equal to one at $s=1$ of $((s-1)\zeta(s))^z$. Write
$$
 G(s,z)=((s-1)\zeta(s))^z H(s,z),\quad
 F(z)=G(1,z)/\Gamma(1+z),\quad
 g(z)=G_s(1,z)/G(1,z).
$$
Only near $z=1$ do we divide by $G(1,z)$. The product $Fg=G_s(1,z)/\Gamma(1+z)$ extends across any zero of $G(1,z)$ in the parameter disk. Also $F(1)>0$ in every case. With expansion order one in the cited theorem, uniformly on $|z|\le R$,
$$
 U(z,x)/x=zF(z)t^{z-1}+z(z-1)F(z)(g(z)-1)t^{z-2}
               +O_R(t^{\Re z-3}). \tag{3}
$$
The two multipliers are the value and first derivative of $G(s,z)/s$ at $s=1$, divided respectively by $\Gamma(z)$ and $\Gamma(z-1)$. In particular the $-1$ in $g-1$ comes from $1/s$. [Granville and Koukoulopoulos, formula (1.1)](https://dms.umontreal.ca/~koukoulo/documents/publications/LSD.pdf#page=2)

For $f$ analytic in the disk put $C_j(f;L)=[z^j]e^{Lz}f(z)$, with $C_{-1}=0$, and $D_j=C_j-C_{j-1}$. Set $P=(z-1)F(g-1)$, $Q=zFg$. Then
$$
\begin{aligned}
 (t/x)A_{j+1}(x)&=C_j(F;L)+t^{-1}C_j(P;L)+O(t^{-1}),\\
 B_j(x)&=C_j(F;L)+t^{-1}C_j(Q;L)+O(t^{-1}+r^{-j})
\end{aligned} \tag{4}
$$
uniformly in $j\ge0$, for any fixed $1<r<R$. The first identity follows on the unit circle from (3). For the second, partial summation gives $U(z,x)/x+\int_1^x U(z,y)\,dy/y^2$. In the variable $u=\log y$, primitives of the two terms in (3) are $Fu^z$ and $zF(g-1)u^{z-1}$. The integrated remainder from a fixed positive cutoff to infinity is analytic in $|z|<R$, by domination by $O(u^{R-3})$ at infinity. Its tail on $|z|=1$ is $O(t^{-1})$. The lower endpoints give analytic functions as well, whose coefficients are $O_r(r^{-j})$. Adding the upper endpoint $U(z,x)/x$ gives $Q$, with its residual terms $O(t^{-1})$ on the circle.

## Locating the two rank changes

With $\partial=d/dz$, put $T_h f=((1+\partial/L)^h f)(0)$. Direct coefficient extraction gives
$$
 C_j(f;L)=\frac{L^j}{j!}T_jf,\qquad
 D_j(f;L)=\frac{L^{j-1}}{j!}
       \{(L-j)T_{j-1}f+T_{j-1}f'\}.                      \tag{5}
$$
For any fixed $M$ and $|j-L|\le M$, $T_{j-1}f=f(1)+O_{f,M}(1/j)$. Indeed the coefficient of $z^m$ in $f$ receives falling-factorial weight $(j-1)_m/L^m$. Its difference from $((j-1)/L)^m$ is bounded by $\binom m2(j-1)^{m-1}/L^m$, by counting words with a repeated pair. The Taylor majorant converges uniformly since $(j-1)/L$ lies eventually in a compact subinterval of $(0,R)$; evaluation at $1$ costs another $O(1/j)$. This applies to the derivatives as well. Stirling gives $C_j(F;L)\asymp e^L/\sqrt j$.

Write $c=F'(1)/F(1)$ and $I_j=[j-c-1/4,j-c+1/4]$. Equation (5) shows that $D_j(F;L)$ at the two ends has opposite signs, negative on the left. Throughout $I_j$,
$$
 \frac{d}{dL}D_j(F;L)=D_{j-1}(F;L)\asymp e^L/j^{3/2},
 \qquad D_{j+1}(F;L)\le -c_0e^L/j^{3/2}
$$
for some $c_0>0$. Thus $D_j(F;\lambda_j)=0$ has a unique solution in $I_j$. By (5), $\lambda_j=j-c+O(1/j)$. Put $t_j=e^{\lambda_j}$. The strict signs at ranks $j-1,j+1$ persist for both arrays in (4): throughout $I_j$ each $t^{-1}D_h(P;L)$ and $t^{-1}D_h(Q;L)$ at the nearby ranks is $O(j^{-3/2})$ by (5). Unimodality in rank now locates both shifted maximizing indices in $\{j-1,j\}$, where the ordinary index is shifted down by one and the harmonic index is unchanged. In the gap from $I_j$ to $I_{j+1}$, (5) gives strictly positive $D_j$ and strictly negative $D_{j+1}$, both of size $\gg e^L/j^{3/2}$. There both shifted modes uniquely equal $j$. This uses the two eventual unimodality theorems cited above.

Throughout $I_j$, the derivative $dD_j(F;\log t)/dt$ is bounded below by a constant times $j^{-3/2}$. The adjacent-rank corrections in (4) are $O(j^{-3/2})$, including both exponentially small rank errors. Thus for a fixed sufficiently large $M$, both adjacent comparisons agree in sign with $t-t_j$ whenever $|t-t_j|>M$ and $L\in I_j$.

To resolve the remaining bounded interval put $v=t-t_j$ and $s_j=D_{j-1}(F;\lambda_j)/t_j\asymp j^{-3/2}$. If $f=Fh$ near 1 then (5) at the root gives
$$
 \frac{D_j(f;\lambda_j)}{D_{j-1}(F;\lambda_j)}=h'(1)+O_f(1/j).
$$
Indeed $\lambda_j-j=-c+O(1/j)$, so the braces in (5) reduce to $F(1)h'(1)+O(1/j)$. At index $j-1$ the braces for $F$ equal $F(1)+O(1/j)$, and the two prefactors have ratio $\lambda_j/j=1+O(1/j)$. Since $L-\lambda_j=v/t_j+O_M(t_j^{-2})$, equations (4)–(5) now give, uniformly for $|v|\le M$,
$$
 \begin{aligned}
 (t/x)(A_{j+1}-A_j)/s_j &=v+\alpha+O_M(1/j),&
     \alpha&=(P/F)'(1)=g(1)-1,\\
 (B_j-B_{j-1})/s_j &=v+\beta+O_M(1/j),&
     \beta&=(Q/F)'(1)=g(1)+g'(1).
 \end{aligned}                                                   \tag{6}
$$
For the Taylor errors, $\partial_L^2D_j(F;L)=D_{j-2}(F;L)=O(e^L/j^{3/2})$ and $\partial_LD_j(f;L)=D_{j-1}(f;L)=O(e^L/j^{3/2})$ on these intervals. For $j\sim L$, $t^{-1}+r^{-j}=o(s_j/j)$.

## The separation and densities

The separation is $\beta-\alpha=1+g'(1)=\delta$. Logarithmic differentiation of the three Euler products, using $d(p^{-s})/ds=-p^{-s}\log p$ and $((s-1)\zeta(s))'|_{s=1}=\gamma$, gives exactly (2). All resulting prime series converge absolutely. The first two constants exceed $1+\gamma$. For the third, the terms through $7$ sum to less than $1.13$. The rest is at most $\int_{10}^{\infty}(\log u)/(u-1)^2\,du=(\log 10)/9+\log(10/9)<0.362$, since the integrand is decreasing there. This is enough because $\gamma>1/2$, for example from $H_8-\log9>1/2$.

It follows from (6) that the harmonic adjacent-rank difference is strictly larger than the positively normalized ordinary difference throughout the bounded interval for large $j$. Consequently the shifted ordinary mode cannot be $j$ when the harmonic mode is $j-1$, even at ties. The remaining differences in the original indexing are zero or one.

More precisely, for a fixed $K$, the interval in $t=\log x$
$$
 [\,t_j-\beta+K/j,\ t_j-\alpha-K/j\,]
$$
has uniquely equal original modes; the exceptional set in this neighborhood lies inside the interval obtained by replacing $+K/j,-K/j$ by $-K/j,+K/j$. The strict signs outside follow directly from (6) and the preceding localization. This sandwich permits any number of rank changes inside the two boundary intervals. Each complete neighborhood contributes $\delta+O(1/j)$ to logarithmic measure, since $dx/x=dt$. There are $\log\log X+O(1)$ complete neighborhoods up to $X$, by the formula for $\lambda_j$, and a partial last neighborhood contributes $O(1)$. This proves the first assertion in (1) for both exceptional sets.

Finally $t_{j+1}/t_j\to e$. The total length in $x$ of all earlier intervals is $o(\exp(t_j-\beta))$. At the end of each interval the fraction of real cutoffs in it tends to $1-e^{-\delta}$. Between successive intervals that fraction falls to zero in the limit. The upper sandwich bounds the fraction everywhere by $1-e^{-\delta}+o(1)$, since the fraction contributed by a current interval increases up to its right endpoint and decreases afterwards. This proves both natural-density assertions and gives infinitely many stretches of each type. The exact distributions are constant on each $[n,n+1)$; its logarithmic length differs from $1/n$ by $O(1/n^2)$. Thus all density assertions transfer to integer cutoffs.

## Finite checks

Using primes through one million and an all-integer majorant for the remaining tails gives the enclosures $2.332578<\delta_\omega<2.332644,\ 3.022735<\delta_{\rm sf}<3.022800,\ 0.350186<\delta_\Omega<0.350251$. The checker uses directed decimal bounds, including the evaluation of $\gamma$. [Constant checker](check_balazard_transition_constants.py)

A separate sieve and dyadic bounds for reciprocal sums certify the actual ranks at every integer cutoff through one million. There were respectively 20,058, 922,100 and 12,440 cutoffs with unique equal modes. The ordinary counts tied at 11, 21 and 17 cutoffs, respectively. Every remaining cutoff had unique modes separated by one. The table-sized sample includes only a few changes of mode because the transitions grow doubly exponentially. [Finite transition checker](check_balazard_transition_intervals.py)
