# The constant for ten simultaneous digit-power primes

Let $P_{10}(x)$ count the primes whose first ten decimal digit-power sums are all prime. In the counting equivalent across almost every decimal decade, the constant $K_{10}$ lies in
$$
[139103.651199323630234082,\ 139103.651199323630234083).
$$
The [general counting theorem](arbitrarily-many-prime-digit-powers.md) gives $K_{10}$ as an Euler product. The following calculation reduces each prime factor to a rational number and bounds the infinite tail.

For $\ell=2,3,5,7$ the ten power sums modulo $\ell$ have $\ell-1$ distinct, independent rows. The contribution of those primes, including the conditioning of the digit sum modulo 3, is
$$
\frac32\prod_{\ell=2,3,5,7}\left(\frac{\ell}{\ell-1}\right)^{11-\ell}.
$$
For $\ell>7$ the first nine power rows remain independent, since their determinant is $\prod_{j=1}^9j!$. The ten outputs are uniform on a hyperplane in $\mathbb F_\ell^{10}$. Its equation is $\sum_{k=1}^{10}b_k S_k=0$, where the $b_k$ are the coefficients of
$$
\sum_{k=1}^{10}b_k z^k=z(z-1)\cdots(z-9).
$$
This polynomial vanishes on all the decimal digits and has leading coefficient one, giving exactly the required relation.

Let $t_\ell$ count the coefficients $b_k$ that are nonzero modulo $\ell$. The local factor is
$$
\beta_\ell=1+\frac{(-1)^{t_\ell}}{(\ell-1)^{t_\ell-1}}.
$$
Indeed, under independent uniform nonzero output coordinates, a nontrivial additive character of the linear combination has mean $(-1/(\ell-1))^{t_\ell}$. Orthogonality gives the probability that the combination vanishes. Dividing this probability by $1/\ell$, the corresponding probability for unrestricted coordinates, gives the formula.

For $\ell>7$, the only prime divisors of a coefficient are $19,23,29,131,1303,4523,7129$. Every other factor equals $1+1/(\ell-1)^9$. The checker multiplies all seven exceptional factors and all remaining factors through 2000 using rational arithmetic. The sum of the additive corrections at the omitted primes is below $1/(8\cdot1999^8)$ by integration. For nonnegative corrections of total $u<1$, their product of factors $1+a$ is at most $1/(1-u)$. This gives the stated enclosure. A separate modular convolution checks selected local factors directly. [Exact certificate](check_ten_power_constant.py)
