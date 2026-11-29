# Exceptional-prime congruences for exponential transforms

## Earlier results

Roberto Blanco Gómez established the cubic towers at $p\ge5$ in A362732 and A362733, including the iterates, and explicitly left their ternary cases open. His earlier order-two transfer theorem applies at odd primes and treats A362724, A362725 and A362731 at $p\ge5$. We give the ternary proof for the multinomial family, treat the exceptional primes of the Apéry and Franel transforms, and prove an extra power in a pure-prime congruence for inputs supported on odd indices. [Cubic towers, Theorems 1–2 and Proposition 3](https://doi.org/10.5281/zenodo.23433600) · [Order-two transfer, Theorem A](https://doi.org/10.5281/zenodo.23430779)

Sarvesh Kapre posted and obtained merged Lean proofs for the exceptional prime 3 earlier on November 29, 2026. They cover every positive iterate. The argument below is an independent derivation. [Earlier A362732 formal proof](https://github.com/lefttosolve2/open-math-agents/pull/56056) · [Earlier A362733 formal proof](https://github.com/lefttosolve2/open-math-agents/pull/54936)

## A362732 and A362733: the remaining prime 3

Set $b_n=(3n)!/(n!)^3$, $E=\exp(\sum b_nx^n/n)$, and $U_s(N)=[x^N]E^{sN}$. The sources [A362732](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A362/A362732.seq) and [A362733](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A362/A362733.seq) identify the $i$-th iterate with $U_i(N)/i$. One can also derive this equality by iterating the usual Lagrange change of variables, as proved in Proposition 3 of Blanco Gómez's paper. The source's separate $p=3$ conjectures concern $i=1,2$. The proof here works for every $i$.

Throughout this section $\nu=\nu_3$. Put $\beta(n)=\nu(b_n)-1$, nonnegative because $b_n$ counts ordered partitions into three equal nonempty classes, with a free permutation action on the classes. We first show

$$
 \nu(b_{3n})=\nu(b_n),\qquad
 \nu(b_{3n}-b_n)\ge\nu(b_n)+3\nu(3n)-1 .
$$

For $T=3n,\ e=\nu(T)$, the ratio $\binom{dT}{T}/\binom{dn}{n}$ equals $\prod_{1\le j\le T,\,3\nmid j}(1+(d-1)T/j)$. For these unit indices put $Q=\sum j^{-2}$, $S=\sum j^{-1}$. Multiplication by 2 permutes complete residue classes of units modulo $3^e$, so $3Q\equiv0\bmod3^e$. Pairing $j$ and $T-j$ gives $2S=T\sum 1/(j(T-j))\equiv-TQ\bmod3^{2e}$. Thus $S$ vanishes modulo $3^{2e-1}$ and $(S^2-Q)/2$ vanishes modulo $3^{e-1}$. Expanding the unit product through degree two proves that it is $1\bmod3^{3e-1}$. Applying this to $d=2,3$ gives the asserted inequalities since $b_n=\binom{3n}{n}\binom{2n}{n}$.

For positive $a,c$ with $\nu(a)=\nu(c)=f<\ell=\nu(a+c)$, remove $3^f$ from their indices without changing either valuation, and let $h=\ell-f$. Legendre's formula gives $\nu(b_j)=\sum_{u\ge1}\lfloor3\{j/3^u\}\rfloor$, where braces denote the fractional part. At each level $u\le h$ the two fractional parts are $x,1-x$ with $0<x<1$, so their floor terms add to at least 2. At $u=1$ the sum is 3. It follows that $\beta(a)+\beta(c)\ge 2h-1\ge h$.

Define $L=\log E$ and $D=L(x)-L(x^3)/3=\sum_{a>0} d_ax^a$. Then

$$
  \nu(d_a)\ge 2\nu(a)+\beta(a),\qquad D\in3\mathbb Z_3[[x]].
$$

For unit $a$, $d_a=b_a/a$ has valuation at least 1. For $3\mid a$, use $d_a=(b_a-b_{a/3})/a$ and the relative bound. The adjacent congruence also gives ternary integrality of $E$: its formal Euler product has exponents $c_m=m^{-1}\sum_{d\mid m}\mu(d)b_{m/d}$. At $3\mid m$, pairing $d,3d$ for $3\nmid d$ gives divisibility of the numerator by $3^{\nu(m)}$. Thus all exponents lie in $\mathbb Z_3$ and $E=\prod_m(1-x^m)^{-c_m}$ lies in $\mathbb Z_3[[x]]$.

Fix $3\mid N$, $k=\nu(N)$, a nonzero integer $s$, $w=\nu(s)$, and $M=sN/3$. Write $H(x)=E(x)^M=\sum h_t x^t$. For $t>0$, differentiation gives

$$
 t h_t=M\sum_{i=1}^t b_i h_{t-i},\qquad
 \nu(h_t)\ge\max(0,k-1+w-\nu(t)). \tag{1}
$$

The difference of the two $U_s$ values is the coefficient of $x^N$ in $H(x^3)(\exp(sND)-1)$. Since $D$ is divisible by 3, the logarithmic degrees $m\ge3$ have valuation at least $m(k+w+1)-\nu_3(m!)\ge3k+w$.

In degree two, $\nu(d_a d_c)\ge\nu(a+c)$. For unequal index valuations the smaller index valuation already suffices. If both equal $f$ and $\ell=\nu(a+c)>f$, apply $\beta(a)+\beta(c)\ge\ell-f$ and the two bounds on $d$; the case $\ell=f$ follows directly. For $a+c+3t=N$, if $\ell<k$ then $\nu(t)=\ell-1$, so (1) gives the remaining $k-\ell$. If $\ell\ge k$, integrality of $h_t$ suffices. The factor $(sN)^2/2$ now brings the total to at least $3k+2w$.

In degree one write $a+3t=N$, $e=\nu(a)\ge1$. If $e\ge k$, $d_a$ supplies $2k$ before multiplying by $sN$. If $e<k$, then $\nu(t)=e-1$. Apply the equality in (1) to $h_t$. Each summand of $sNd_a (M/t)\sum_{i=1}^t b_i h_{t-i}$ has valuation at least

$$
 2k+2w+ e+\beta(a/3)+\nu(b_i)+\nu(h_{t-i}).
$$

Let $\ell=\nu(a+3i)$. If $\ell\le e$, the three middle terms $e+\beta(a/3)+\nu(b_i)$ already give $\ell$. If $\ell>e$, then $\nu(a/3)=\nu(i)=e-1$; the complementary estimate at indices $a/3,i$ gives the missing $\ell-e$. For $\ell<k$, $3(t-i)=N-(a+3i)$ has valuation $\ell$, so (1) supplies $k-\ell$ further powers. For $\ell\ge k$, integrality suffices, including at $t=i$. This proves

$$
                \nu_3(U_s(N)-U_s(N/3))\ge3\nu_3(N)+\nu_3(s).
$$

Dividing by $s=i$ gives the ternary tower for every iterate.

## The Apéry and Franel transforms

Write $V_b(N)=[x^N]E_b(x)^N$ with $E_b=\exp(\sum b_nx^n/n)$, $\nu=\nu_p$, $k=\nu(N)\ge1$, $H(x)=E_b(x)^{N/p}=\sum h_t x^t$. For $p$-integral $b_n$ satisfying $\nu(b_{pn}-b_n)\ge2\nu(pn)$, the Euler-product argument above with $p$ in place of 3 gives $p$-integrality of $E_b$. Differentiation again gives (1), now with $w=0,\ M=N/p$. Write $D=L(x)-L(x^p)/p=\sum d_ax^a$, $L=\log E_b$. These coefficients are integral, and $\nu(d_a)\ge\nu(a)$ when $p\mid a$. For odd $p$ the order-two transfer gives $\nu(V_b(N)-V_b(N/p))\ge2k$. Indeed the linear term in $H(x^p)(\exp(ND)-1)$ has indices $a+pt=N$. If $e=\nu(a)<k$, (1) supplies $\nu(h_t)\ge k-e$; if $e\ge k$, integrality suffices. Higher terms have valuation at least $mk-\nu_p(m!)\ge2k$ for $m\ge2$ and odd $p$. For $p=2$ the same proof works if every $b_a$ is even, since then $D$ is even at every exponent and $m(k+1)-\nu_2(m!)\ge2k$.

For odd primes one can iterate this order-two conclusion. The next exponential series is $p$-integral by the Euler product: the new sequence is $p$-integral and satisfies the adjacent Gauss condition at $p$, so the same Möbius proof gives all Euler exponents $p$-integral. For $c\in\mathbb Z_p$, $(1-x)^c$ is $p$-integral by continuity from integer exponents. Alternatively use the signed-power estimate in the order-two proof and the Lagrange iteration identity $b^{(i)}_N=U_i(N)/i$.

For an odd-support $b$ satisfying the order-three tower at $p\ge5$, we have the stronger pure-level result

$$
 V_b(p^k)\equiv V_b(p^{k-1})\pmod{p^{2k+1}}.
$$

In the linear term $\nu(d_a)\ge2e$ when $e=\nu(a)\ge1$. If $e<k$, (1) supplies $k-e$ more, giving $2k+e$ including the power $N$. Otherwise the bound is at least $3k$. In the quadratic term both exponents of $D$ are odd since $p$ is odd. Their even sum cannot be $p^k$, so every contributing $h_t$ has $0<t<p^{k-1}$. Thus $\nu(h_t)\ge1$, also covering $k=1$ where there is no quadratic term. The remaining logarithmic degrees have valuation at least $3k$. This proves the pure-level refinement.

**Seed estimates at 3.** Take the Apéry sums

$$
 B_j(N)=\sum_{i=0}^N\binom Ni^2\binom{N+i}{i}^{\,j}\quad (j=1,2)
$$

and the Franel numbers $T(N)=\sum_{i=0}^N\binom Ni^3$. Each satisfies an order-two ternary tower. Here are details to include the full small-prime range. Let $e=\nu_3(N)$, $f=\nu_3(i)$ for a nonzero index. The unscaled unit-index contributions are divisible by $3^{2e}$, since $\binom Ni=(N/i)\binom{N-1}{i-1}$. For $3\mid i$, the ratio of $\binom Ni$ to $\binom{N/3}{i/3}$ is exactly

$$
         \prod_{\substack{1\le h<i\\3\nmid h}}(1-N/h).
$$

Indeed the factors of $\binom{N-1}{i-1}=(-1)^{i-1}\prod_{h<i}(1-N/h)$ with index divisible by 3 cancel with the lower-level product, the signs agree, and the scalar $N/i$ is unchanged. The $+$ binomial ratio for $\binom{N+i}{i}$ has product $\prod_{3\nmid h,1\le h\le i}(1+N/h)$. By the inverse-sum proof above, now over the units up to $i$, each ratio is 1 modulo $3^{e+2\min(e,f)-1}$. Each upper and lower product has valuation at least $2\max(0,e-f)$. Their difference consequently has valuation at least $3e-1\ge2e$. The $i=0$ terms agree.

**Franel seed at 2.** All $T(N)$ for $N>0$ are even since their reductions sum to $\sum_j\binom Nj=2^N$. We prove $\nu_2(T(N)-T(N/2))\ge2e$, $e=\nu_2(N)\ge1$. The odd-index terms have valuation at least $3e$. For even $i\ge2$, $f=\nu_2(i)$, the ratio for $\binom Ni$ is now $(-1)^{i/2}\prod_{1\le h<i,\ 2\nmid h}(1-N/h)$. If $f\ge2$, the sign is positive and the inverse sum over complete unit residues modulo $2^f$ vanishes modulo $2^f$: inversion permutes the residues and their ordinary sum on one complete block is $2^{2f-2}$. The ratio is therefore $1\bmod 2^{\min(e+f,2e)}$. Adding $3\max(0,e-f)$ from the cubes yields at least $2e$. If $f=1<e$, the ratio is an odd unit and the resulting relative difference has valuation at least 1, which together with $3(e-1)$ again supplies $2e$. Finally if $f=e=1$, each unit factor is $-1\bmod4$, and their number is $i/2$. Thus the ratio including the prefactor sign is $1\bmod4$ as required.

**Consequences.** The classical cubic congruences for both Apéry seeds and Franel at primes $p\ge5$, and integrality of the starting exponential series, are cited on the source pages. At $p=3$, the preceding seed computation supplies the required quadratic input for all three. Multiplication by $2$ and projection onto odd indices preserve the input congruences at odd primes. Hence the quadratic transfer, its iteration, and the pure-level odd-support refinement prove all three statements of [A362722](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A362/A362722.seq) and [A362723](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A362/A362723.seq). They also extend the already established $p\ge5$ tower and its iterates to $p=3$ in [A362724](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A362/A362724.seq) and [A362725](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A362/A362725.seq). For [A362731](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A362/A362731.seq), the two exceptional-prime computations prove the quadratic tower also at $p=2,3$, completing the record's all-prime statement.
