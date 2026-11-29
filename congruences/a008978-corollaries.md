# Arithmetic checks for the cubic towers of A229452 and A113424

Roberto Blanco Gómez's October 2026 paper proves the cubic towers for A008978, A113424 and A229452. These notes spell out the factorial valuations and the application of the transfer theorem to the last two sequences. Integrality of the coefficient roots of A008978 and A113424 also appears in an earlier public project note. [Blanco Gómez's cubic theorem](https://doi.org/10.5281/zenodo.23433600) · [Integral coefficient roots and the universal Gauss baseline](https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/CoefficientPowerGaussBaseline.md)

## Variable coefficient degree

We use the following specialization of Theorem 1 of Blanco Gómez. Suppose $b_n$ are positive integers, $E=\exp(\sum_{n\ge1} b_nx^n/n)$ is integral, and fix $p\ge5$, writing $\nu=\nu_p$. The hypotheses used here are

$$
 \nu(b_{pn})=\nu(b_n),\qquad
 \nu(b_{pn}-b_n)\ge\nu(b_n)+3\nu(pn),                             \tag{1}
$$

and, whenever $\nu(a)=\nu(c)=f<\nu(a+c)$,

$$
                         \nu(b_ab_c)\ge\nu(a+c)-f.                 \tag{2}
$$

For $R\ge1$ and nonzero signed $S$, put

$$
 C_{R,S}(N)=[x^{RN}]E(x)^{SN}.
$$

Then

$$
 \nu_p(C_{R,S}(N)-C_{R,S}(N/p))\ \ge\ 3\nu_p(N)+\nu_p(S)
 \qquad(p\mid N).                                                   \tag{3}
$$

For $S=0$ all positive-degree coefficients vanish. We use two standard facts when verifying (1). The relative Jacobsthal binomial congruence gives exponent at least $3\nu(pn)$ for binomials whose entries are fixed integer multiples of $pn$ compared to those same entries divided by $p$, at $p\ge5$. At any prime, direct cancellation of the factors whose indices are divisible by $p$ gives the weaker exponent $\nu(pn)$: each remaining factor has the form $1+pnC/j$ with $p\nmid j$. These estimates multiply across factorial products. The weak estimate at every prime implies integrality of $E$ by its Euler product, whose exponent at degree $n$ is $n^{-1}\sum_{d\mid n}\mu(d)b_{n/d}$; pairing the terms indexed by $d,pd$ proves integrality of each exponent. [Meštrović, binomial scaling estimates](https://arxiv.org/abs/1111.3057)

## A229452

The [OEIS source](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A229/A229452.seq) asks for the cubic tower at primes $p\ge5$ for $[x^{RN}]E_3(x)^{SN}$, for all $R\ge1,S\in\mathbb Z$, and for $[x^N]E_m(x)^N$ for every positive $m$. Here

$$
 b_n=\frac{(mn)!}{m!(n!)^m},\qquad E_m=\exp\left(\sum_{n\ge1}b_n x^n/n\right).
$$

For $m\ge2$, $b_n$ counts partitions into $m$ unlabeled classes of size $n$. The product of binomials $\prod_{d=2}^m\binom{dn}{n}$ gives $m!b_n$, so the argument of (1) carries over verbatim for every $m$ and yields integrality of $E_m$ by the Euler product. For $p\ge5$, each complementary unit-residue level in (2) contributes at least $m-1$, by $\lfloor mx\rfloor+\lfloor m(1-x)\rfloor\ge m-1$. Thus for $h\ge1$ complementary levels one has

$$
                  \nu_p(b_a b_c)\ge(m-1)h-2\nu_p(m!)\ge h.
$$

For $m=2$ the factorial valuation is zero. For $m\ge3$, Legendre's bound $2\nu_p(m!)\le(m-1)/2\le m-2$ proves the final inequality. The variable-degree theorem now gives the assertion simultaneously for every $m\ge2$, signed $S$ and positive $R$, which includes both requested families except for $m=1$. For $m=1$, $E_1=(1-x)^{-1}$ and $[x^N]E_1^N=\binom{2N}{N}/2$. Its cubic tower follows from the binomial scaling estimate in (1). This proves both conjectures of the record in their full source ranges.

## A113424

The [OEIS source](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A113/A113424.seq) uses $A_n=(6n)!/((3n)!(2n)!n!)$, $b_n=A_n/60$, and $F$ defined by $[x^n]F^{60n}=A_n$, with constant coefficient 1. It asks for integrality and the cubic tower of $[x^n]F^{rn}$ at every $p\ge7$ for every positive $r$.

For completeness, $60\mid A_n$. The valuation at a prime $q$ is the sum of $\lambda(n/q^j)$ over $j\ge1$, where $\lambda(x)=\lfloor6x\rfloor-\lfloor3x\rfloor-\lfloor2x\rfloor-\lfloor x\rfloor$ is periodic of period one and nonnegative. Write $n=q^a u$, $q\nmid u$. At level $j=a+1$, $\lambda(u/q)=1$ for $q=2,3,5$ by checking the nonzero residue classes. At $q=2$ the next level also gives $\lambda(u/4)=1$ for both odd residues. This supplies 4, 3 and 5 as divisors.

The factorization $A_n=\binom{6n}{2n}\binom{4n}{n}$ gives (1). In the first binomial use the same product over the $p$-free indices up to $2pn$, with numerator increment $4pn$: both endpoints have valuation at least $e=\nu_p(pn)$, which suffices for the harmonic argument. For the second binomial the product has indices up to $pn$ and increment $3pn$. Consequently $E=\exp(\sum b_nx^n/n)$ is integral as before.

For (2), take $p\ge7$. Each complementary pair $x,1-x$ under consideration has reduced denominator a positive power of $p$, so none of $x,2x,3x,6x$ is an integer, and

$$
                       \lambda(x)+\lambda(1-x)=2.
$$

There is no subtraction from $60$ at these primes, so the two valuations sum to at least $2h$ for $h$ complementary levels. This gives (2), and the transfer theorem supplies (3). To pass to $F$, let $y$ be the integral compositional inverse of $xE(x)^{60}$. For $r\ne60$, Lagrange inversion gives $[x^n]E(y)^{rn}=(r/(r-60))[x^n]E(x)^{(r-60)n}$; at $r=60$ it gives $60b_n=A_n$. The defining equation specifies each new coefficient of $F$ with multiplier $60n$, hence $F=E(y)$ is integral. The factor $\nu_p(r-60)$ in (3) absorbs the denominator. For $r=60$, the underlying factorial-ratio congruence (1) applies.
