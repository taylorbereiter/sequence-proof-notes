# Strict log-concavity for counts of distinct prime factors in the Sathe–Selberg range

Let $A_k(x)$ count the integers $n\le x$ with exactly $k$ distinct prime factors. The statements below also hold if only squarefree $n$ are counted. In 1990 Michel Balazard asked whether these distributions are log-concave in every rank. For each fixed $R>0$, both distributions satisfy the stronger inequality
$$
 A_k(x)^2>\frac{k}{k-1}A_{k-1}(x)A_{k+1}(x)
 \qquad(2\le k\le R\log\log x)
$$
for all sufficiently large $x$, uniformly in the integer $k$. This leaves open the behavior of ranks that grow faster than $\log\log x$, as well as unrestricted finite cutoffs. [Balazard, question 2, p. 27](https://www.numdam.org/item/JTNB_1990__2_1_13_0.pdf#page=16)

There is a corresponding result in every fixed degree. Put $c_j(x)=j!A_{j+1}(x)$. For each fixed integer $d\ge1$ and $R>0$, the polynomial
$$
 \sum_{i=0}^d {d\choose i} c_{j+i}(x)Y^i
$$
has $d$ distinct negative real roots for all sufficiently large $x$ and all $0\le j\le R\log\log x$.

## The analytic input

Write $L=\log\log x$, and set $a_p=p-1$ for the unrestricted distinct-factor count and $a_p=p$ for the squarefree count. Define the entire function
$$
 F(z)=\frac{1}{\Gamma(1+z)}\prod_{p}
       (1-1/p)^z (1+z/a_p).
$$
The Sathe–Selberg estimates in Balazard's equations (1) and (2) imply, in every fixed complex disk $|z|\le B$,
$$
 \frac{\log x}{x}\sum_{k\ge0} A_k(x)z^k
  =z e^{Lz}F(z)+O_B\!\left(e^{L\Re z-L}\right).
\tag{1}
$$
There is no $B<2$ restriction in these two cases. The restriction in the source concerns its separate count with multiplicity. [Balazard, pp. 22–23](https://www.numdam.org/item/JTNB_1990__2_1_13_0.pdf#page=11)

Let $D$ denote differentiation in $z$ and $T_{L,j}f=((1+D/L)^j f)(0)$. Normalize the arithmetic coefficients by $b_j=(\log x/x)c_j L^{-j}$. Coefficient extraction from (1) gives
$$
 b_j=T_{L,j}F+O_R(Le^{-L})\qquad (0\le j\le RL+d).
\tag{2}
$$
In fact $j!L^{-j}[z^j](e^{Lz}F)=T_{L,j}F$. For the error take the Cauchy radius $(j+1)/L$ on the coefficient of $z^{j+1}$ in (1). The resulting bound is $O_R(Le^{-L} j!e^{j+1}/(j+1)^{j+1})=O_R(Le^{-L})$ by Stirling's inequality.

For each entire $f$, uniformly for $0\le j/L\le R$,
$$
 T_{L,j}f=f(j/L)+O_{f,R}(L^{-1}).
\tag{3}
$$
For the coefficient $f_m$ of $z^m$, the two sides before the error weight $f_m$ by $(j)_m/L^m$ and $j^m/L^m$, respectively; $(j)_m$ is the falling factorial, zero if $m>j$. The number of length-$m$ words on $j$ letters with a repetition is at most ${m\choose2}j^{m-1}$, by choosing two equal positions. Summing the resulting bound is legitimate by absolute convergence of the differentiated Taylor series. The case $j=0$ is exact.

## The curvature

For $\Delta b_j=b_{j+1}-b_j$, equations (2)–(3) give, for each fixed $m$,
$$
 L^m\Delta^m b_j
 =T_{L,j}F^{(m)}+O_{R,m}(L^{m+1}e^{-L})
 =F^{(m)}(j/L)+O_{R,m}(L^{-1}).
\tag{4}
$$
This follows from $(1+D/L)-1=D/L$. With $r=j/L$, the exact algebraic identity for $b_{j+1}^2-b_jb_{j+2}$ now yields
$$
 L^2\frac{b_{j+1}^2-b_j b_{j+2}}{b_j^2}
 =-(\log F)''(r)+O_R(L^{-1})
 =\sum_{m\ge1}\frac1{(m+r)^2}
   +\sum_p\frac1{(a_p+r)^2}+O_R(L^{-1}).
\tag{5}
$$
Indeed the numerator is $(\Delta b_j)^2-b_j\Delta^2 b_j$, and $F$ is positive and bounded away from zero on every compact interval in $[0,\infty)$. The last identity follows from the Weierstrass product of the reciprocal gamma function and the locally convergent Euler product. The first sum alone is at least $(1+R)^{-2}$, so (5) is strictly positive for large $x$. Undoing the factorial normalization at $k=j+2$ gives the stated strict inequality. Conventional log-concavity at $k=1$ for large $x$ follows from $A_0=1$, $A_1\sim x/\log x$ and $A_2\sim xL/\log x$.

## Higher degrees

The change from $c_j$ to $b_j$ multiplies each Jensen polynomial by a positive constant and rescales its argument by a positive constant. For bounded real $Z$ the polynomial with these normalized coefficients has the following limit, coefficient by coefficient, uniformly in $r=j/L$:
$$
 L^d\sum_{i=0}^{d}{d\choose i} b_{j+i}(-1+Z/L)^i
 = P_{d,r}(Z)+O_{d,R}(L^{-1}),\qquad
 P_{d,r}(Z)=\sum_{m=0}^{d}{d\choose m}
               (-1)^m F^{(m)}(r)Z^{d-m}.
\tag{6}
$$
For the main terms in (2), the expression on the left equals
$T_{L,j}\big[(Z-D+(Z/L)D)^dF\big]$; use (3) on the finitely many derivatives. The coefficient errors in (2), even after multiplication by $L^d$, tend exponentially to zero.

For completeness, $P_{d,r}$ has only simple real roots. Regard it as $F(r-\partial_Z)Z^d$; only finitely many derivatives act. The product for $F$ is a locally uniform limit of real-rooted polynomials. Indeed the reciprocal gamma and Euler factors may be written as products of $(1+z/a)e^{-z/a}$ times a real exponential, with $\sum_a a^{-2}<\infty$. Approximate each finite product's exponential by powers of linear polynomials. The same argument applies to $H(t)=F(r+t)/\prod_{m=1}^d(1+t/(r+m))$, using the first $d$ gamma zeros. Since $H(0)=F(r)>0$, the polynomial $H(-\partial_Z)Z^d$ has degree $d$. It is real-rooted: each real linear differential factor preserves real-rootedness, and coefficient limits preserve real-rootedness at fixed degree. Restoring the $d$ omitted factors applies $1-\partial_Z/(r+m)$ successively. Each such operation reduces every repeated input multiplicity by one, and creates only simple roots away from the old roots, by the strict decrease of the logarithmic derivative between consecutive distinct roots. After $d$ applications all roots are simple. This is the classical real-zero property of Jensen polynomials in the Laguerre–Pólya class. [Craven and Csordas, *Jensen polynomials and the Turán and Laguerre inequalities*](https://msp.org/pjm/1989/136-2/pjm-v136-n2-p03-s.pdf)

The coefficients of $P_{d,r}$ depend continuously on $r\in[0,R]$, and its leading coefficient $F(r)$ stays positive. Its compact family is therefore uniformly inside the open set of degree-$d$ polynomials with simple real roots. Equation (6) transfers this property to the actual polynomials. Their coefficients before translation are positive by (2)–(3), so their real roots are negative.

An exact finite check verified the displayed factorial-strengthened inequality at every interior rank at least 2 and every positive integer cutoff through one million. At the four cutoffs $10^3,10^4,10^5,10^6$, rational Sturm sequences also certified simple negative roots for all 66 available polynomials of degrees 2 through 5 in the two distributions. These finite checks are independent of the asymptotic proof. [Python checker](check_balazard_jensen.py)
