# A counterexample to the recursive Duchon-number congruence

Peter Bala's October 24, 2024 conjecture for OEIS A060941 already fails at the first recursive step, with prime $7$, index $n=1$, and level $k=1$. The two values at this step are $2$ and $4$ modulo $7$. The conjecture would require them to agree modulo $7^3$. [OEIS A060941, formulas of October 23–24, 2024](https://oeis.org/A060941)

Let $d_j$ be the Duchon numbers. Bala sets $a(1,j)=d_j$. Write $v_N=a(2,N)$, so that

$$
 v_N=[x^N]\exp\!\left(N\sum_{j\ge1}\frac{d_j}{j}x^j\right).
$$

For a prime $p\ge5$, the linear term of the exponential contributes $d_p$ to $v_p$. In a contribution from an exponential term of degree $m\ge2$, the $m$ positive indices sum to $p$, so all are strictly less than $p$. Their denominators are units modulo $p$, and $p^m/m!$ is divisible by $p^2$ for $2\le m\le p$. Thus $v_p\equiv d_p\pmod{p^2}$, where rational congruences use denominators coprime to $p$.

The two required path counts follow directly from the lattice-path definition. Write $D(i,j)$ for the number of east–north paths to $(i,j)$ that remain in $3j\le2i$. Set $D(0,0)=1$ and set $D(i,j)=0$ when either coordinate is negative or $3j>2i$. At every other admissible point the last step gives $D(i,j)=D(i-1,j)+D(i,j-1)$. Reading $d_n=D(3n,2n)$ for $n=1,\ldots,7$ gives

$$
 2,\quad 23,\quad 377,\quad 7229,\quad 151491,\quad 3361598,\quad 77635093.
$$

Consequently $v_1=d_1=2$, whereas $v_7\equiv77\,635\,093\equiv4\pmod7$. This disproves the recursive conjecture. [Duchon's lattice paths](https://doi.org/10.1016/S0012-365X(00)00150-3)

The exact value is $v_7=4\,425\,312\,797/20$. To reproduce it, let $c_j=[x^j]\exp(7\sum_{\ell\ge1}d_\ell x^\ell/\ell)$. Differentiating gives $c_0=1$ and $jc_j=7\sum_{\ell=1}^j d_\ell c_{j-\ell}$. Substitution of the seven path counts gives $c_7=v_7$. [Exact path-count and coefficient check](check_duchon.py)

The separate conjecture for coefficients $[x^{sN}]A(x)^{rN}$ of the original path generating function $A(x)=\sum d_nx^n$ was proved by Roberto Blanco Gómez, who explicitly listed the recursive Duchon question among the remaining cases. [Blanco Gómez, *Full supercongruence towers for exponential transforms of factorial ratios, their iterates and their Lagrange companions*](https://doi.org/10.5281/zenodo.23433600)

Ravi Bajaj's August 2026 checker had already listed both exact values. The accompanying manuscript described the recursive divisibility question as unresolved. We independently recomputed the coefficients, identified their incompatible residues and formalized the disproof. [Earlier numerical values](https://github.com/rbajaj5/a183068-supercongruence/blob/4a1f7969174cd1aa2800082cda38b35da81f4723/verification/related/verify_exponential_coefficient_cartier.py#L166-L180) · [Previous reduction](https://github.com/rbajaj5/a183068-supercongruence/blob/4a1f7969174cd1aa2800082cda38b35da81f4723/related-results/ExponentialCoefficientCartierReduction.md#L157-L171)
