# The largest class of primes with permuted digits

Fix a base $b\ge2$ and let $M_b(L)$ be the largest number of distinct primes obtainable by permuting the digits of an $L$-digit prime, allowing initial zeros in the permutations. Gasarch, Gezalyan and Patrick ask for a nonconstant function $f$ such that classes of size at least $L!/f(L)$ cannot occur. An elementary choice is $f(L)=L!/b^L$. Every positive value represented by an $L$-digit word is less than $b^L$, and $f(L)$ tends to infinity. The sharp asymptotic follows from the 2019 uniform local limit theorem of Martin, Mauduit and Rivat. [Open Problems Column, §5.2](https://www.cs.umd.edu/~gasarch/open/don.pdf#page=9) · [Martin–Mauduit–Rivat, Theorem 2.3](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=5)

Write $d=b-1$ and $r=b-1$, with $d$ denoting the congruence modulus and $r$ the number of nonzero digits. Then

$$
 M_b(L)\sim C_b\frac{b^L}{L^{(b+1)/2}},\qquad
 C_b=\frac{d}{\varphi(d)}\frac{b^{b/2}}{(2\pi)^{(b-1)/2}\log b}.
$$

For base ten, $C_{10}\approx16.6750123$. If only permutations with exactly $L$ digits may be counted, the constant is $(1-1/b)C_b$. This gives the asymptotic for the decimal maximum [A065851](https://oeis.org/A065851) and its base-2 through base-9 counterparts linked by that entry. Seidov studied finite maximal-prime permutation classes in 1999. Neither the local limit theorem nor its Gaussian is a new prime-distribution result here. [Seidov, *Permutations and Primes*](https://arxiv.org/abs/math/9907064)

## Proof

Let $h_i$ count copies of digit $i$ for $1\le i\le r$. A prime $p<b^L$ can be padded on the left with zeros to an $L$-digit word, giving exactly one such word for each prime. Once $L$ and $h$ are specified, the count of zeros is $L-\sum h_i$. Thus the number of primes in the padded class is exactly the number with the prescribed nonzero digit counts. The source also requires an $L$-digit prime in the class. We verify this condition below.

Set $v_i=(h_i-L/b)/\sqrt L$, $R(v)=b\sum_i v_i^2+b(\sum_i v_i)^2$, and $G(v)=\exp(-R(v)/2)$. Theorem 2.3 with all nonzero digits prescribed gives, uniformly over histograms with $\gcd(\sum i h_i,d)=1$,

$$
 A_L(h)=C_b\frac{b^L}{L^{(b+1)/2}}\bigl(G(v)+o(1)\bigr).
$$

Here $A_L(h)$ counts padded primes in the class. In the theorem the modulus becomes $d$, its Gaussian prefactor becomes $b^{b/2}/(2\pi)^{r/2}$, and the prime number theorem in the finitely many reduced residue classes modulo $d$ supplies the remaining factor. The theorem's additive error after this normalization is $O_{b,\varepsilon}(L^{-1/2+\varepsilon})$ for any fixed $0<\varepsilon<1/2$, apart from the relative prime-counting error, which tends to zero. A class with non-coprime digit sum can contain only prime divisors of $d$, since each represented number equals its digit sum modulo $d$. Their total number is bounded in terms of $b$. At $b=2$ the modulus is $1$ and every digit sum satisfies the congruence condition. Replacing $p\le b^L$ by $p<b^L$ changes at most one term, and none for $L\ge2$.

The uniform upper bound follows from $G\le1$. To attain it asymptotically, start every nonzero count at $\lfloor L/b\rfloor$, then increase $h_1$ by some integer between $0$ and $d-1$ so that $\sum i h_i\equiv1\pmod d$. For large $L$ there are enough zeros for this adjustment. The resulting $v$ tends to zero. The number of primes having canonical length exactly $L$ in this class is $A_L(h)-A_{L-1}(h)$. At $L-1$ the same $h$ has standardized displacement $O_b(L^{-1/2})$. Hence the difference is asymptotic to $(1-1/b)C_b b^L/L^{(b+1)/2}>0$, as required.

For the exact-length maximum one also needs an upper bound for the difference. For a feasible histogram, $0\le h_i\le L$, so replacing $L$ by $L-1$ in its standardized displacement changes each component by $O_b(L^{-1/2})$, uniformly in $h$. The gradient of $G$ is bounded globally. Apply the local theorem at both cutoffs, even when a histogram cannot be realized below the smaller cutoff. After normalization, the difference is $(1-1/b)G(v)+o(1)$, uniformly. The same central class attains its maximum asymptotically.
