# How often a prime has few prime digit permutations

William Gasarch, Auguste Gezalyan and Don Patrick call a prime *$k$-compatible* when its digits give exactly $k$ distinct prime values on permutation, including the prime itself. A rearrangement may begin with zero. For example, 103 has the three prime permutations 013, 031 and 103. Write $\kappa_L(p)$ for this count when $p$ has $L$ digits. The authors conjectured that at most 1% of decimal primes of any length $L\ge5$ have $\kappa_L(p)=1$. [Original column, Definition 7 and §5](https://www.cs.umd.edu/~gasarch/open/don.pdf) · [Authors' discussion](https://blog.computationalcomplexity.org/2023/08/permutable-primes-and-compatible-primes.html?m=0)

**Theorem 1.** The 1% bound holds at every decimal length $L\ge5$. The proportion with $\kappa_L(p)\le K$ tends to zero exponentially for each fixed $K$. These conclusions establish a limit and a uniform ceiling. Whether the actual singleton percentages eventually decrease at every consecutive length is a separate question.

**Proof.** There are $\binom{L+9}{9}$ digit multisets of width $L$. A multiset whose permutations contain at most $K$ primes contributes at most $K$ primes of exactly $L$ digits. The proportion among the $P_L=\pi(10^L)-\pi(10^{L-1})$ primes of this length is therefore at most

$$
\frac{K}{P_L}\binom{L+9}{9}=O\!\left(\frac{K L^{10}}{10^L}\right).
$$

For $L\ge8$, Rosser and Schoenfeld's bounds $\pi(x)>x/\log x$ for $x\ge17$ and $\pi(x)<1.25506x/\log x$ for $x>1$ give

$$
P_L > \frac{10^L}{L\log 10}\left(1-0.125506\,\frac L{L-1}\right)
>0.85\,\frac{10^L}{L\log 10}.
$$

For $K=1$, the resulting upper bound is below 1% at $L=8$, since $\binom{17}{9}=24310$. Its ratio at successive lengths is $(L+10)/(10L)<1$. At lengths 5, 6 and 7, the exact counts below complete the proof. [Rosser and Schoenfeld, Corollary 1, p. 69](https://doi.org/10.1215/ijm/1255631807)

| Decimal length | Number of primes | Primes with $\kappa=1$ | Largest $\kappa$ |
|---:|---:|---:|---:|
| 1 | 4 | 4 | 1 |
| 2 | 21 | 13 | 2 |
| 3 | 143 | 34 | 4 |
| 4 | 1,061 | 45 | 11 |
| 5 | 8,363 | 68 | 39 |
| 6 | 68,906 | 67 | 160 |
| 7 | 586,081 | 47 | 738 |

At fixed width, primes with the same counts of digits 1 through 9 have the same padded digit multiset. The first check groups all primes below $10^L$ this way, then selects primes of exactly $L$ digits. The second uses a separate prime generator and an integer encoding for the counts. The maximum at length 3 corrects a line in §3 of the column. Richard J. Mathar had already listed the four permutations 149, 419, 491 and 941 in 2016. [Standard-library check](check_compatible_primes.py) · [Independent SymPy check](independent_compatible_counts.py) · [Mathar's earlier example](https://oeis.org/A065851)

The singleton counts also appear in the earlier row-length table for A039986. Our finite checks reproduce those counts. The separate question there about a singleton prime with five distinct digits remains open in this work. [Singleton counts and the distinct-digit question](https://oeis.org/A039986)

## The distribution of the permutation count

Fix a base $b\ge2$, choose uniformly from the primes with precisely $L$ base-$b$ digits, and let $M_L$ be the largest $\kappa_L$ among these primes. Martin, Mauduit and Rivat's joint local limit theorem for nonzero digit counts yields the following limiting distribution. The analytic prime-count estimate is theirs. The normalization by the largest permutation class and the resulting law are deductions. [Martin, Mauduit and Rivat (2019), Theorem 2.3](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=5)

**Theorem 2.** For $d=b-1$ and a chi-square variable $Y$ with $d$ degrees of freedom,

$$
\frac{\kappa_L(p)}{M_L}\ \xrightarrow{\mathrm{distribution}}\ e^{-Y/2}.
$$

In particular, for every fixed $s>0$, the mean of $(\kappa_L/M_L)^s$ tends to $(1+s)^{-d/2}$. In decimal the mean permutation count divided by the largest tends to $2^{-9/2}$, about 4.42%. A typical prime and a prime attaining the maximum have permutation counts on the same exponential and polynomial scale.

**Proof.** Let $h=(h_1,\ldots,h_d)$ be the counts of nonzero digits. Put $u=(h-(L/b)\mathbf 1)/\sqrt L$, define $R(u)=b(\sum_i u_i^2+(\sum_i u_i)^2)$, and set

$$
A_L=\frac{b-1}{\varphi(b-1)}
\frac{b^{b/2}}{(2\pi)^{d/2}\log b}\frac{b^L}{L^{(b+1)/2}}.
$$

For a class with $\gcd(\sum_{i=1}^d i h_i,b-1)=1$, Theorem 2.3 and the prime number theorem in fixed arithmetic progressions give its padded count below $b^L$ as $A_L(e^{-R(u)/2}+o(1))$, with uniform additive $o(1)$ in the parentheses. This padded count is $\kappa_L$ for every $L$-digit prime of the class. Non-coprime classes contain only prime divisors of $b-1$. We take $\varphi(1)=1$. The global upper bound is $M_L\le(1+o(1))A_L$. Choosing $h_i=L/b+O_b(1)$ and adjusting $h_1$ by at most $b-2$ to ensure a reduced residue gives $R(u)=o(1)$. Subtracting the count below $b^{L-1}$ leaves asymptotically $(1-1/b)A_L$ primes of exactly $L$ digits in this class, proving $M_L\sim A_L$.

On a fixed bounded box in $u$, the same subtraction gives, uniformly in the reduced classes, $(1-1/b)A_L(e^{-R(u)/2}+o(1))$ primes per class of exactly $L$ digits. Indeed the centered and rescaled coordinates at $L-1$ differ by $O_b(L^{-1/2})$ on that box. Of the integer lattice vectors in each full residue block modulo $b-1$, the fraction giving reduced digit sum is $\varphi(b-1)/(b-1)$, since the coefficient of $h_1$ is 1. Summing over the box and dividing by the number of $L$-digit primes gives a Riemann sum with limiting density

$$
\frac{b^{b/2}}{(2\pi)^{d/2}}\exp(-R(u)/2).
$$

This density has integral 1, because the matrix of $R$ is $b(I+\mathbf 1\mathbf 1^{\mathsf T})$ with determinant $b^b$. Convergence on bounded boxes therefore gives weak convergence to this Gaussian probability distribution. For its limit vector $U$, $R(U)$ has the chi-square law with $d$ degrees of freedom. The uniform formula for $\kappa_L/A_L$ and $M_L/A_L\to1$ prove the stated law. The positive moments follow by bounded convergence of moments on $[0,1]$ and the chi-square Laplace transform.

The limiting density at $0<t<1$ is $(-\log t)^{d/2-1}/\Gamma(d/2)$, by changing variables from $Y/2$, which has the gamma law with shape $d/2$ and unit scale. In base three the limiting distribution is uniform on $[0,1]$.

The same local theorem gives a restriction on individual exceptions. Write $h_0,\ldots,h_{b-1}$ for all digit counts of a prime, including its zeros. For any fixed $0<\delta<1$, if

$$
b\sum_{j=0}^{b-1}(h_j-L/b)^2\le (1-\delta)L\log L,
$$

then, for sufficiently large $L$, its number of prime permutations is at least a positive constant (depending on $b,\delta$) times $A_L L^{-(1-\delta)/2}$. Indeed, the left hand side divided by $L$ is $R(u)$. The Gaussian factor is at least $L^{-(1-\delta)/2}$, whereas the uniform additive error in Theorem 2.3 is $O_{b,\varepsilon}(L^{-1/2+\varepsilon})$ after division by $A_L$. Choose $0<\varepsilon<\delta/2$. The relative error in prime counting in the fixed reduced classes multiplies the Gaussian term and tends to zero. The lower bound grows exponentially. Thus every family of longer and longer primes with bounded permutation count eventually violates the displayed inequality for each fixed $\delta$.

The [companion note](compatible-prime-maxima.md) treats the maximum with leading zeros forbidden and the factorial bound. The existence of infinitely many primes for which *every* rearrangement is prime remains a separate question.
