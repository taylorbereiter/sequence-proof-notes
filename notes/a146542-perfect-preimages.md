# Extending the inverse divisor sums of perfect numbers through index 214

Let $M_p=2^p-1$ and $N_p=2^{p-1}M_p$. For the three Mersenne-prime exponents immediately following 607, we obtain the following complete lists of preimages under the sum-of-divisors function $\sigma$. The accompanying factored table specifies every integer. It extends Michel Marcus and Daniel Suteu’s published 99-row table for A146542 by 115 consecutive terms. [A146542](https://oeis.org/A146542) · [Published 99-row table](https://oeis.org/A146542/b146542.txt)

| $p$ | Even preimages of $N_p$ | Odd preimages | Total | A146542 indices |
|---:|---:|---:|---:|---|
| 1279 | 12 | 0 | 12 | 100–111 |
| 2203 | 17 | 0 | 17 | 112–128 |
| 2281 | 9 | 77 | 86 | 129–214 |

For example, the last term from the first block is $2^{1278}M_{61}M_{89}M_{521}M_{607}$. Its divisor sum equals $M_{1279}\,2^{61+89+521+607}=N_{1279}$. `PerfectPreimage1279.lean` checks this equality and the perfectness of $N_{1279}$ in Lean 4.33.1 with mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. Its theorem `PerfectPreimage1279.positive_case` uses `propext`, `Classical.choice`, and `Quot.sound`. The complete counts and index ranges use the proof and exact integer certificates below. [Mathlib’s Lucas–Lehmer theorem](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LucasLehmer.html)

## Enumerating every preimage

Write $x=2^a z$, with $z$ odd. For $a>0$, the odd divisor $2^{a+1}-1>1$ of $N_p$ must equal $M_p$. Thus $a=p-1$ and $\sigma(z)=2^{p-1}$. By the classical characterization attributed to Sierpiński, $z$ is a squarefree product of Mersenne primes. Hence the even preimages correspond bijectively to subsets of distinct Mersenne-prime exponents summing to $p-1$. These subset counts are already catalogued in A063883. [A046528 and earlier references](https://oeis.org/A046528) · [A063883](https://oeis.org/A063883)

When $x$ is odd, exactly one prime-power divisor $q^k\parallel x$ supplies the sole factor $M_p$ to $\sigma(x)$. Thus $\sigma(q^k)=2^j M_p$ for some $0\le j\le p-1$. All remaining prime powers of $x$ are distinct Mersenne primes $M_d$ occurring once. Their exponents satisfy $\sum d=p-1-j$ and $M_d\ne q$. Conversely, every such factorization gives a preimage.

- For $k=1$, the only possibility is $q=L(p,j):=2^j M_p-1$. For $p\ge2$, $j=0$ would give an even $q$ and can be omitted from the odd search.
- For even $k\ge2$, $\sigma(q^k)$ is odd, so $j=0$. Since $q^k<\sigma(q^k)<(q+1)^k$, the only possible base is $\lfloor M_p^{1/k}\rfloor$. Testing each even $k$ with $3^k<M_p$ is exhaustive. Only equality with a prime base is retained.
- For odd $k\ge3$, write $\sigma(q^k)=(q+1)S$, where $S=1+q^2+\cdots+q^{k-1}$. If $S$ is odd then $S>1$. If $S$ is even, its even number of terms gives the factor $q^2+1$, which is greater than 2 and congruent to 2 modulo 8. In both cases $S$ has an odd prime divisor, necessarily $M_p$. It follows that $q+1$ is a power of two and $q=M_d$ for some Mersenne-prime exponent $d<p$; indeed $q^3<N_p$. Testing odd powers of those finitely many $q$ while $q^k<N_p$ completes the search.

## Exact computation

`check_a354072.py` uses integer arithmetic and the Lucas–Lehmer test to obtain the complete Mersenne-prime exponent list in the required range. Ordinary trial division handles small integers. For each larger $L(p,j)$ the program supplies a proper divisor, a Fermat compositeness witness, or a quadratic primality certificate. For $p=1279,2203,2281$ an independent run that skipped preliminary trial divisors found that all 1180, 2057 and 2129 composite candidates respectively failed the base-2 Fermat test. No higher odd-prime powers contributed in these three blocks.

For a quadratic primality certificate, let $n=L(p,j)$ and $M=M_p$. The checker selects $c$ and works with $X$ in $(\mathbb Z/n\mathbb Z)[X]/(X^2-cX+1)$. It verifies $\gcd(c^2-4,n)=1$, $X^{n+1}=1$ and that the linear coefficient of $X^{(n+1)/M}$ is coprime to $n$. For every prime $\ell\mid n$, the order of $X$ modulo $\ell$ therefore divides $n+1$ and is divisible by the known prime $M$. In the split case this order divides $\ell-1$. In the irreducible case the two roots are Galois conjugates and have product one, so it divides $\ell+1$. Hence $\ell\ge M-1>\sqrt n$, proving $n$ prime. The inequality and each residue are checked directly.

At $p=2281$ the six surviving indices $j$ are $371,559,721,967,1211,1441$, with respective choices $c=3,3,4,3,3,4$. The matching subset counts are $10,5,17,16,2,27$. Their sum is 77. Every even or odd preimage in the table is obtained by direct multiplication, and the entries are sorted by their exact integer values.

## Certifying the indices

Across the 14 Mersenne-prime exponents through 607, the program computes and sorts all preimages, and verifies exact equality with the 99 integers in the reference table. In particular the 35 preimages at $p=521$ and all six at $p=607$ are already present there. Krizek’s A354072 records the related conjecture that 8128 is the only perfect number outside the image of $\sigma$. Its displayed b-file ends at $p=127$, while A146542’s longer table supplies positive examples through $p=607$. Consequently A354072 terms 12–16 are $N_{521}, N_{607}, N_{1279}, N_{2203}, N_{2281}$. A146542 already cites Max Alekseyev’s general inverse-sigma routine and includes a PARI/GP program from Michel Marcus. The extension here uses a specialized enumeration and explicit primality certificates. The case beyond this finite range remains open. [A354072 source](https://oeis.org/A354072) · [A354072 reference table](https://oeis.org/A354072/b354072.txt) · [A146542 source](https://oeis.org/A146542)

For any positive $x$, the harmonic-sum bound gives $\sigma(x)\le x(1+\log x)$. Every displayed preimage satisfies $x<N_{2281}<2^{4561}$. Consequently $\sigma(x)<4562\cdot2^{4561}<10^{1500}$ throughout the interval containing all the new entries. Ochem and Rao’s lower bound excludes any odd perfect image there. By Euclid–Euler every even perfect image is $N_p$ for a Mersenne-prime exponent. The verifier checks all exponents through 2288. For $p\ge2289$, $N_p\ge 2^{2p-2}>4562\cdot2^{4561}$. Thus all terms through the largest reported input occur in the enumeration. The same bounds at 1279 and 2203 give those individual block boundaries, also checked by sorting the complete set. [Ochem and Rao, *Odd perfect numbers are greater than* $10^{1500}$](https://www.lirmm.fr/~ochem/opn/opn.pdf)

To reproduce the table, supply a local copy of the published A146542 b-file. The program checks rows 1–99 if the supplied reference contains later extensions.

```shell
python check_a354072.py --reference b146542.txt --extend-through 2281 --write-terms a146542-extension.tsv
```

In the TSV, each number is `base_factor` multiplied by $\prod M_d$ for the listed exponents. A factor `L(p,j)` means $2^j(2^p-1)-1$.

[Complete factored table](a146542-extension.tsv) · [Python verifier](check_a354072.py) · [Lean certificate for the explicit example](../lean/PerfectPreimage1279.lean)

The counts 12, 17 and 9 for the even preimages already occur at indices 1278, 2202 and 2280 in Noe's A063883 data. Brown had given the even-preimage factorization for a perfect divisor sum. Our calculation determines the odd counts and orders the combined extensions relative to the 99-entry reference table. [A063883 table](https://oeis.org/A063883/b063883.txt) · [Brown, *Sublime Numbers*](https://mathpages.com/home/kmath202/kmath202.htm) · [Suteu's first 58 values and code](https://github.com/trizen/experimental-projects/blob/c0d0d14a97902179f07b319d1af6c475737f07f7/oeis-research/Howard%20Berman/Numbers%20m%20such%20that%20sigma%28m%29%20is%20a%20perfect%20number/prog.sf)
