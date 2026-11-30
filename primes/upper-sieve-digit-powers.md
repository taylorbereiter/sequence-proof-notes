# Uniform upper bounds for simultaneous prime digit-power sums

For a prime $p$, let $h(p)=(h_1,\ldots,h_9)$ count the occurrences of the nine nonzero decimal digits. Fix $r\ge1$, and let the rows of $A\in\mathbb Z^{r\times9}$ be nonzero primitive vectors, no two proportional over $\mathbb Q$. Put $L=\log_{10}x$. For all sufficiently large $x$, all $b\in\mathbb Z^r$ and all $C\ge0$,
$$
 \#\left\{p\le x:\ p\text{ prime},\ (Ah(p)+b)_i\text{ prime for every }i,\
 \left\|h(p)-\tfrac L{10}{\bf1}\right\|_\infty\ge C\sqrt L\right\}
 \ \ll_A\ \frac{e^{-c C^2}\pi(x)}{(\log L)^r} .                 \tag{1}
$$
Here $c>0$ is absolute and all unmarked logarithms are natural. For every fixed $r$, take $b=0$ and $A_{id}=d^i$ for $1\le i\le r$. These rows are primitive and their first two coefficients, $1,2^i$, distinguish their slopes. At $C=0$, (1) bounds the number of primes whose first $r$ digit-power sums are prime by $O_r(\pi(x)/(\log\log x)^r)$ for every large $x$.

## A sieve on a cube

In any translate of $\{1,\ldots,H\}^9$, with integer $H\ge2$, the number of integral points $u$ for which all $r$ coordinates of $Au+b$ are prime is
$$
 \ll_A H^9/(\log H)^r,                                        \tag{2}
$$
uniformly over the translate and the intercepts. To prove this, choose one nonzero $2\times2$ minor for each pair of rows. Omit from the sieve primes dividing any chosen minor and primes at most $2r$. For every remaining prime $\ell$, the vanishing sets of the $r$ forms are hyperplanes of density $1/\ell$ in $\mathbb F_\ell^9$, with pairwise intersections of density $1/\ell^2$ for every choice of intercepts. Their union density $g(\ell)$ consequently satisfies
$$
 r/\ell-\binom r2/\ell^2\le g(\ell)\le r/\ell<1.
$$
For squarefree $d$ composed of sieving primes, the Chinese remainder theorem gives local density $g(d)=\prod_{\ell\mid d}g(\ell)$ for incurring an obstruction at every $\ell\mid d$. Each of at most $d^9$ associated residue vectors contributes $(H/d)^9+O((H/d)^8)$ points when $d\le H$. Hence the remainder from $H^9g(d)$ is $O(H^8d)$.

Take $D=H^{1/8}$, $z=H^{1/(100r)}$, and let $P$ be the product of the retained primes below $z$. Selberg's upper-bound sieve gives for the sifted count
$$
 \frac{H^9}{\displaystyle\sum_{\substack{d\mid P\\d\le\sqrt D}}w(d)}
       +O\!\left(H^8\sum_{d\le D}d^3\right),\qquad
 w(d)=\prod_{\ell\mid d}\frac{g(\ell)}{1-g(\ell)}.
$$
Indeed the sieve remainder has weights $3^{\omega(d)}\le d^2$. The full sum of $w(d)$ over $d\mid P$ is $\prod_{\ell\mid P}(1-g(\ell))^{-1}\asymp_A(\log z)^r$ by Mertens's theorem. With probability proportional to $w(d)$, the expectation of $\log d$ is $\sum_{\ell\mid P}g(\ell)\log\ell\le (r+o(1))\log z$, less than $\tfrac12\log\sqrt D$ for large $H$. Markov's inequality retains at least half the weight in the denominator. The displayed error is $O(H^{17/2})$. [Selberg upper-bound sieve, Tao, Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

If one of the prime outputs itself equals a sieving prime, its point need not survive the sieve. For a specified row and specified output, fixing the eight coordinates other than one with nonzero coefficient determines at most one value of the remaining coordinate. All such exceptions together cost $O(rzH^8)$. This proves (2), including for intercepts that place a tested value close to zero.

## Summing the digital Gaussian

Normalize counts by $\pi(x)$. By the nine-dimensional local limit theorem of Martin, Mauduit and Rivat, the mass of any single integral histogram $h$ is at most
$$
 O\!\left(L^{-9/2}\exp\big(-a\|h-L{\bf1}/10\|_\infty^2/L\big)\right)
       + O(L^{-5+1/8})                                          \tag{3}
$$
with absolute $a>0$. The exponent follows from positive definiteness of their fixed quadratic form, and the prime-counting factor in a residue class is at most $\pi(x)$. Their additive error is uniform in the specified digit counts. [Martin, Mauduit and Rivat, Theorem 2.3, (7)–(8)](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=6)

First restrict to $\|h-L{\bf1}/10\|_\infty\le K\sqrt{L\log L}$, with $K$ a large fixed absolute constant. Summing the additive error in (3) over the $O_K((L\log L)^{9/2})$ possible histograms costs $O_K(L^{-1/4})$. Tile the lattice by cubes of side $H=\lfloor\sqrt L\rfloor$ anchored at the integer parts of the mean coordinates. A cube with index $j\in\mathbb Z^9$ has Gaussian factor at most $O(e^{-a_1\|j\|_\infty^2})$ throughout, with an absolute $a_1>0$. If it contains a point at distance at least $C\sqrt L$ from the mean, then $\|j\|_\infty\ge C-O(1)$. The sum of these Gaussian bounds over the contributing cubes is $O(e^{-a_2 C^2})$ for some $a_2>0$, since the number at radius $k$ is $O((k+1)^8)$. Estimate (2) on each cube and $H^9\asymp L^{9/2}$ now bound the restricted mass by
$$
 O_A\big(e^{-a_2 C^2}/(\log L)^r\big)+O_K(L^{-1/4}).          \tag{4}
$$

For the remaining tail, pad all integers below $x$ with leading zeros to $n=\lceil L\rceil$ places. The possible upper endpoint $10^n$ is composite. For uniformly random words, each coordinate $h_d$ is binomial with mean $n/10$. Hoeffding's bound and a union over the nine digits show that the fraction of primes at distance at least $C\sqrt L$ is $O(Le^{-a_3C^2})$ for an absolute $a_3>0$, using $10^n/\pi(x)\ll L$ and $|n-L|\le1$.

Choose $K$ so large that $a_3K^2>4$. The mass beyond $K\sqrt{L\log L}$ is $O(L^{-3})$. For $C\le K\sqrt{\log L}$, this and the additive error in (4) are absorbed by $e^{-cC^2}/(\log L)^r$ on taking $c\le 1/(8K^2)$ and $c\le a_2$. For $C>K\sqrt{\log L}$, the word bound alone suffices after also taking $c\le a_3/2$, because $L(\log L)^r\ll e^{(a_3/2)C^2}$. This proves (1).

## Reciprocal tails

For the first $r\ge2$ digit powers the reciprocal sum satisfies, for every sufficiently large real $y$,
$$
 \sum_{\substack{p>y,\ p\ {\rm prime}\\ S_1(p),\ldots,S_r(p)\ {\rm prime}}}
       \frac1p\ \asymp_r\ (\log\log y)^{1-r}.                   \tag{5}
$$
For the upper bound insert (1) at $C=0$ into partial summation. For the lower bound the companion theorem gives $\gg_r\pi(x)/(\log\log x)^r$ throughout all but $O_{r,A}(T/(\log T)^A)$ decimal decades of index in $[T,2T]$. Under $v=\log_{10}x$, the corresponding reference integral is $\int_{\log_{10}y}^\infty dv/(v(\log v)^r)$. On a dyadic block $T\le v\le2T$, the missing decades remove at most $O_{r,A}((\log T)^{-A-r})$ of the reference integral. Their total over $T$ doubling from $\asymp\log y$ is negligible for $A>1$. The boundary term at $y$ in partial summation has size at most $\pi(y)/y=O(1/\log y)$, also negligible. [Companion lower bound](arbitrarily-many-prime-digit-powers.md)
