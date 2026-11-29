# An independent binomial proof of the ternary tower for A263843

The [OEIS record](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A263/A263843.seq) asks about $[x^{cN}]A(x)^{sN}$ for every $c\ge1,s\in\mathbb Z,p\ge3$, where the unit-constant shift satisfies $Y=xA(x)$, $Y=xJ(Y)$, $J(t)=(1+t)^3/(1-t)$. The [earlier result index](https://github.com/rbajaj5/a183068-supercongruence/blob/main/RESULT_INDEX.md) lists the case $p=3$, $3\nmid c+s$ as open. The more recent [underlying proof manuscript](https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/A263843ReversionCoefficientReduction.md) proves every case using quadratic–cubic cancellation. The present argument independently derives the ternary case by summation by parts and relative binomial scaling.

Lagrange inversion, with $d=c+s$, gives

$$
  [x^{cN}]A(x)^{sN}=\frac{s}{d} K_{d,c}(N),\qquad
  K_{d,c}(N)=[t^{cN}](1+t)^{3dN}(1-t)^{-dN} \quad(d\ne0).
$$

When $d=0$, the unsimplified Lagrange derivative gives $-1-3(-1)^{cN-1}$, invariant under dividing $N$ by an odd prime. For the cases treated here $3\nmid d$, write $e=\nu_3(N)\ge1$. We prove the kernel bound $3e-1$ for all $c$, improved to $3e$ if $3\mid c(c+d)$. If $3\nmid c(c+d)$ then necessarily $c\equiv d\bmod3$, and the numerator $s=d-c$ supplies the missing factor of three. This proves the asserted $3e$ in every case. We may take $d>0$: at each fixed $N,c$, both coefficients are polynomials in $d$ over $\mathbb Q$; approximation of any negative $d$ by positive integers in its 3-adic residue class preserves both the congruence conditions and the valuation lower bounds in the limit.

Set $U=3dN,\ V=dN,\ C=cN$. Expand

$$
 K_{d,c}(N)=\sum_{i+j=C}\binom U i\binom{V+j-1}{j}
 \qquad(i,j\ge0).
$$

**Unit indices.** If $3\nmid i$, then $3\nmid j$ and $i,j>0$. Put

$$
 I_i=(-1)^{i-1}\binom{U-1}{i-1},\qquad L_j=\binom{V+j-1}{j-1}.
$$

The summand equals $UV(-1)^{i-1}I_i L_j/(ij)$. As $j=C-i$, $1/(ij)\equiv-1/i^2\bmod 3^e$. Let

$$
 P(x)=\sum_{\substack{1\le i\le x\\3\nmid i}}(-1)^{i-1}/i^2 .
$$

For $h\ge1$, $P(x)\equiv0\bmod3^h$ if $x\equiv0,-1\bmod3^h$. Indeed in one block of length $3^h$, reflection $i\mapsto3^h-i$ pairs equal reciprocal squares with opposite signs, shifted full blocks have the same vanishing, and including the final multiple of 3 has no effect.

By summation by parts, the sum $\sum_{1\le i<C,\,3\nmid i} (-1)^{i-1}I_i L_{C-i}/i^2$ is zero modulo $3^e$. The endpoint prefix $P(C-1)$ is divisible by $3^e$. The increments of $I_i L_{C-i}$ between $1\le i<C-1$ are sums of an integral factor times $-U/i$ or $-V/(j-1)$, since

$$
 I_{i+1}-I_i=-\frac U i I_i,\qquad L_{j-1}-L_j=-\frac V{j-1}L_{j-1}.
$$

For denominator $i$, $P(i)$ supplies at least $\nu_3(i)$ powers. For denominator $j-1$, put $h=\nu_3(j-1)$. If $h\le e$, then $i=C-j\equiv-1\bmod3^h$, and $P(i)$ supplies the full $h$. If $h>e$, then $P(i)$ already supplies $e$ and the whole increment $L_{j-1}-L_j$ is integral. The same integrality observation covers the possible zero of $I_i$ beyond the support. Thus the unit-index part has valuation at least $\nu_3(UV)+e=3e+1$.

**Scaled indices.** We use the relative binomial scaling estimate at 3

$$
 \nu_3\!\left(\binom{x+y}{x}\Big/\binom{(x+y)/3}{x/3}-1\right)
 \ge \nu_3(x)+\nu_3(y)+\nu_3(x+y)-1                              \tag{1}
$$

for positive multiples of 3. For clarity, choose the most highly divisible of $x,y,x+y$ as increment $T$, putting $t=\nu_3(T)$ and $h$ the minimum of their three valuations. The other two valuations equal $h$. If $T=x$ or $y$, cancel the factors divisible by 3 in the usual product $\binom{x+y}{x}=\prod_{j=1}^x(1+y/j)$, or its symmetric form. If $T=x+y$, use $\binom{x+y}{x}=((x+y)/x)(-1)^{x-1}\prod_{j<x}(1-(x+y)/j)$; both the scalar and sign cancel between the two scales. The remaining product has $3$-unit denominators over complete blocks of length of valuation $h$, and increment of valuation $t$. Its inverse-square sum has valuation at least $h-1$, since multiplying residues by 2 shows $3Q\equiv0\bmod 3^h$. Reflection shows the inverse sum has valuation at least $2h-1$, and the second elementary symmetric sum in the inverses has valuation at least $h-1$. Expanding the product gives exponent at least $t+2h-1$, proving (1). When an ordinary binomial is 1 at an endpoint, its two-scale difference is zero. For $j>0$, $\binom{V+j-1}{j}=V/(V+j)\binom{V+j}{j}$ so the same relative bound applies to its ratio.

For $3\mid i$ also $3\mid j$. Terms with $i>U$ vanish at both levels. Let $f=\nu_3(i)$ with $\nu_3(0)=+\infty$. If $f<e$, then $\nu_3(j)=f$ and both indices are positive. Formula (1) gives relative exponent at least $e+1+2f-1=e+2f$ for the first binomial and $e+2f-1$ for the second. The product itself has valuation at least $(e+1-f)+(e-f)$, by extracting $U/i$ and $V/j$. Thus its adjacent difference has valuation at least $3e$.

If $f\ge e$, every nontrivial ratio for either factor is $1\bmod3^{3e-1}$ by (1). This proves the universal kernel bound. To improve it, assume $3\mid c(c+d)$.

* If $f=e$, the first binomial carries a factor of 3 since it equals $(U/i)\binom{U-1}{i-1}$. This supplies the gain.
* If $f>e$ (including $i=0$), then the first binomial's relative exponent is at least $3e$ because its upper argument $U$ has valuation $e+1$ and its two lower arguments have valuation at least $e$. This includes binomials equal to 1. If $3\mid c$, then $j=C-i$ is divisible by $3^{e+1}$. If $3\mid c+d$, then $V+j=(c+d)N-i$ is divisible by $3^{e+1}$. In either case the second binomial's relative exponent is also at least $3e$, as its three arguments $j,V,V+j$ all have valuation at least $e$ and one at least $e+1$. The endpoint $j=0$ gives ratio 1 directly.

The products at scaled indices coincide with their lower-level partners modulo the asserted power, and the unit-index sum contributes zero. This gives an independent proof of the ternary case.
