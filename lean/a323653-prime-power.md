# A323653 at prime-power abundancy

Let $\sigma$ denote the sum of positive divisors. If $m>0$, $p$ is a prime, and $\sigma(m)=p^b m$, write $a=v_p(m)$. Then

$$m\in \mathrm{A323653}\quad\Longleftrightarrow\quad a+1\mid b.$$

In particular, if $\sigma(m)=pm$, then $m\in\mathrm{A323653}$ precisely when $p\nmid m$. This verifies Karttunen’s Conjecture 1(a) and its equivalent nondivisibility condition in 1(b) for all numbers of prime abundancy. For $b>1$ the criterion still decides membership from the multiplicity of $p$ in $m$. The general conjectures also involve other abundancies, the least missing prime, and finiteness. Those questions remain open here. [OEIS A323653](https://oeis.org/A323653)

## Proof

Write $m=p^a r$ with $p\nmid r$. The hypothesis makes $m$ multiperfect. The remaining test for membership is $\sigma(m)\mid\sigma(\sigma(m))$. Multiplicativity and the prime-power divisor sum give

$$
\frac{\sigma(\sigma(m))}{\sigma(m)}
=\frac{\sigma(p^{a+b})\sigma(r)}{\sigma(p^a)\sigma(r)}
=\frac{p^{a+b+1}-1}{p^{a+1}-1}.
$$

For $p\ge2$ and $u>0$, reducing the exponent modulo $u$ gives $(p^v-1)\bmod(p^u-1)=p^{v\bmod u}-1$. Hence the quotient is integral precisely when $a+1\mid a+b+1$, equivalently $a+1\mid b$. Taking $b=1$ gives $a=0$.

## Sources and scope

Jaroslav Krizek introduced the sequence in 2019. Antti Karttunen proposed these conjectures in 2021–22 and supplied a computational comparison using Flammenkamp’s database. Flammenkamp records that a $p$-perfect $m$ coprime to the prime $p$ produces a $(p+1)$-perfect $pm$. The prime-power calculation above is an elementary consequence of classical divisor-sum identities. Its historical priority has not been established. [OEIS source](https://github.com/oeis/oeisdata/blob/main/seq/A323/A323653.seq) · [Flammenkamp’s algebraic transformations](https://wwwhomes.uni-bielefeld.de/achim/mpn.html)

## Lean verification

`PrimePowerAbundancy.lean` imports the published Left to Solve statement and uses its definition `OMA.S_oeis_a323653.IsTerm`. The source is pinned to tree `16e3506e3338986ad9b74c826e0d2f11625182e4`, blob `73a43ea5635668f824ab8c13ace39a92eab83461`. The upstream file declares the complete four-part conjecture with `sorry`. Our proofs use its definitions, and `#print axioms` independently reports the dependencies of each theorem. [Pinned statement](https://github.com/lefttosolve2/open-math-agents/blob/16e3506e3338986ad9b74c826e0d2f11625182e4/statements/oeis-a323653.lean)

Use Lean 4.33.1 with mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`. Save an ordinary local copy of the pinned source and run the following inside the corresponding Lake environment. Keep `PrimePowerAbundancy.lean` beside `check_primepower.py`.

```shell
lake env python /path/to/check_primepower.py /path/to/oeis-a323653.lean
```

The verifier checks the source's SHA-256 after normalizing CRLF endings, builds the original module in a temporary directory, and imports it when checking the research file. All three checked declarations use `propext`, `Classical.choice` and `Quot.sound`.
