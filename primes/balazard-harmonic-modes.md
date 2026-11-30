# The modes for counting prime factors with and without reciprocal weights

Let $A_k(x)=\#\{n\le x:\omega(n)=k\}$ and $B_k(x)=\sum_{n\le x,\,\omega(n)=k}1/n$, where $\omega(n)$ counts distinct prime factors. Balazard's question 7 asks how their maximizing indices compare. For all sufficiently large $x$, the difference between any maximizing index of $A$ and any maximizing index of $B$ belongs to $\{0,1,2\}$. Outside an exceptional set $\mathcal E$ both maxima are unique and the difference is exactly **one**. The exceptional set satisfies
$$
 \int_{\mathcal E\cap[3,X]}\frac{dx}{x}\ll (1+\log\log X)^{7/2}.
$$
The same bound holds for the sum of $1/n$ over exceptional integers $n\le X$. Thus the one-step shift has logarithmic density one. The proof below also gives these conclusions if both distributions count squarefree integers only. [Balazard, question 7, p. 28](https://www.numdam.org/item/JTNB_1990__2_1_13_0.pdf#page=17)

## A common model

Write $L=\log\log x$. Set
$$
 F(z)=\frac{1}{\Gamma(1+z)}
      \prod_p(1-1/p)^z(1+z/a_p),\quad
 C_j(L)=[z^j]e^{Lz}F(z),
$$
with $a_p=p-1$ in the ordinary case and $a_p=p$ in the squarefree case. These functions $F$ are entire and $F(1)>0$. Write $U(z,x)=\sum_k A_k(x)z^k$. Selberg's estimates, uniformly on the complex unit circle, give
$$
 \frac{U(z,x)}x=z F(z)(\log x)^{z-1}
                   +O((\log x)^{\Re z-2}).
$$
Consequently, for all $j\ge0$, $(\log x/x) A_{j+1}(x)=C_j(L)+O(1)$, by Cauchy's formula. Partial summation gives $\sum_k B_k(x)z^k=U(z,x)/x+\int_1^x U(z,t)\,dt/t^2$. On $[e^2,x]$, the main term in the integral is $F(z)((\log x)^z-2^z)$. Its integrated error is bounded uniformly by $O(1+L)$, since $\Re z\le 1$. The endpoint and the compact initial interval are $O(1)$. Thus, uniformly in $j$,
$$
 (\log x/x)A_{j+1}(x)=C_j(L)+O(1),\qquad
 B_j(x)=C_j(L)+O(1+L).                                      \tag{1}
$$
[Balazard, equations (1) and (2), pp. 22–23](https://www.numdam.org/item/JTNB_1990__2_1_13_0.pdf#page=11)

## The transitions of the model

Put $c=F'(1)/F(1)$. Uniformly for $|j-L|\le |c|+4$ and large $L$,
$$
 C_j(L)\asymp e^L/\sqrt L,\qquad
 \frac{C_j(L)}{C_{j-1}(L)}
     =1+\frac{L-j+c}{L}+O(L^{-2}).                         \tag{2}
$$
Here are details of the precision in this ratio. With $D=d/dz$ and
$T_j f=((1+D/L)^j f)(0)$, the coefficient formula gives
$j!L^{-j}C_j=T_j F$. For any entire $f$ and $j/L$ bounded,
$T_j f=f(j/L)+O_f(1/L)$. Indeed the difference between the Taylor-coefficient weights $j^m/L^m$ and $(j)_m/L^m$ is at most $\binom m2 j^{m-1}/L^m$, by counting words with a repeated letter. The resulting Taylor majorant converges. The identity $T_jF-T_{j-1}F=L^{-1}T_{j-1}F'$ therefore gives $T_jF/T_{j-1}F=1+c/L+O(L^{-2})$ in the stated range. Multiplication by $L/j$ yields (2), and Stirling's formula gives its first bound.

Let $D_j(L)=C_j(L)-C_{j-1}(L)$. Differentiation in $L$ yields $D'_j=D_{j-1}$. On $I_j=[j-c-1/4,j-c+1/4]$, formula (2) shows that $D_j$ is negative at the left endpoint and positive at the right. Throughout $I_j$, (2) at index $j-1$ gives $D'_j\gg e^L/L^{3/2}$. Thus there is a unique zero $\lambda_j$ in this interval and $\lambda_j=j-c+O(1/j)$.

When $L\in I_j$, (2) gives $D_{j-1}\gg e^L/L^{3/2}$ and $D_{j+1}\ll-e^L/L^{3/2}$, with the latter meaning $D_{j+1}\le -c_0e^L/L^{3/2}$ for some $c_0>0$. Both sign comparisons persist for the two actual sequences in (1). Both sequences are unimodal in rank for all sufficiently large $x$, for the ordinary counts by Balazard and the weighted counts by Erdős. Consequently their shifted maximizing indices (the index minus one for $A$, the index itself for $B$) lie in $\{j-1,j\}$. This proves the three possible differences on $I_j$. The two shifted maxima are the same singleton whenever $|D_j|$ exceeds a sufficiently large constant times $1+L$, by (1). The derivative lower bound shows that any exception therefore has
$$
 |L-\lambda_j|\le K j^{5/2}e^{-j}
$$
for one fixed constant $K$. Between $I_j$ and $I_{j+1}$, (2) gives $D_j\gg e^L/L^{3/2}$ and $D_{j+1}\le -c_0 e^L/L^{3/2}$, so both shifted maxima are uniquely $j$. These intervals and their gaps exhaust all sufficiently large $L$. [Balazard's unimodality theorem](https://www.numdam.org/articles/10.5802/aif.1213/) · [Erdős, 1948](https://www.renyi.hu/~p_erdos/1948-08.pdf) · [Statement for both weighted distributions, Theorem D, p. 21](https://www.numdam.org/item/JTNB_1990__2_1_13_0.pdf#page=10)

To finish, take as $\mathcal E$ the union of the indicated narrow intervals in $L$, with a bounded initial interval in $x$. Under $x=\exp(\exp L)$, logarithmic measure has differential $dx/x=e^L\,dL$. Each interval contributes $O(j^{5/2})$. Summing through $j\le\log\log X+O(1)$ gives the announced bound. Passing from the integral over an interval $[a,b]$ to the reciprocal sum over its integers adds at most $O(1/a)$, and these errors are summable.

An independent finite check certified the exact modes at every integer cutoff through one million by bounding each reciprocal sum between multiples of $2^{-80}$. The one-step shift held with unique modes at 979,931 unrestricted cutoffs and 77,879 squarefree cutoffs. At every other tested cutoff the difference was zero, or the ordinary counts had a tie giving differences zero and one. These are unweighted counts of cutoffs in a finite range. [Reproducible Python checker](check_balazard_harmonic_modes.py)
