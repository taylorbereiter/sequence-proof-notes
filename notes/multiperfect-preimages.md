# Divisor-sum witnesses for a catalogue of 5,880 multiperfect numbers

Write $\sigma(x)$ for the sum of the positive divisors of $x$. Jaroslav Křížek asked whether $8128$ is the only multiperfect number outside the image of $\sigma$. A number $m$ is multiperfect when $\sigma(m)=km$ for an integer $k$, called its abundancy. The following results cover a finite catalogue and, using an earlier exhaustive enumeration, an entire initial interval. [Original conjecture, A354073](https://oeis.org/A354073)

* All **5,880** numbers of abundancy $k>2$ in Achim Flammenkamp's December 2022 archive have explicit divisor-sum preimages. Each preimage is obtained by removing at most two complete prime-power factors of the target and inserting at most one prime power.
* Below $e^{350}$, **8128 is the unique exception**. The completeness of this interval uses Flammenkamp's report of his March 2008 exhaustive enumeration, which found exactly 730 multiperfect numbers below that bound, counting 1. Our computation supplies the divisor-sum witnesses and verifies the exception.
* Among the 52 even perfect numbers on the GIMPS list in November 2026, 50 have explicit positive witnesses. Of the other two, 8128 has no preimage. The case with Mersenne exponent 756839 is reduced to a finite primality question in a [separate note](a354073-32nd-perfect.md).

The catalogue of multiperfect numbers, their discoveries and the exhaustive enumeration are prior work. The computational contribution here is the set of inverse-divisor-sum witnesses. The claim about all multiperfect numbers beyond the verified interval remains unsettled. [Flammenkamp's database, credits and exhaustive-search report](https://wwwhomes.uni-bielefeld.de/achim/mpn.html) · [GIMPS list](https://www.mersenne.org/primes/)

## A short certificate for each proper multiperfect number

Suppose $m=su$ with $\gcd(s,u)=1$ and $\sigma(m)=km$. Choose $y$ coprime to $u$ with $\sigma(y)=\sigma(s)/k$. Multiplicativity gives

$$
 \sigma(uy)=\sigma(u)\sigma(y)=\sigma(m)/k=m .
$$

For 5,879 catalogue entries one can take $y=1$ or a prime $q=\sigma(s)/k-1$, with $s$ a product of at most two complete prime-power factors of $m$. The remaining entry has $m=51\,001\,180\,160$ and $k=3$. Take $s=5\cdot19$, so $\sigma(s)=120$, and take $y=27$, for which $\sigma(y)=40$. In our [witness table](multiperfect-witnesses.tsv) the removed prime bases identify their full powers in the original archive. There are 4,224 one-factor and 1,656 two-factor witnesses.

Two removals are sometimes necessary for this kind of construction, even allowing arbitrary $y$. At $m=120=2^3\cdot3\cdot5$, $k=3$, a single removed factor would have divisor sum $15$, $4$ or $6$. The only integral targets for $\sigma(y)$ are $5$ and $2$, neither of which occurs (check $1\le y\le5$). Removing $3$ and $5$ and inserting $7$ gives $x=56$ with $\sigma(56)=120$.

## Checking the archive

The verifier authenticates the [original archive](https://wwwhomes.uni-bielefeld.de/achim/mpn.gz) by SHA-256, certifies every distinct prime base, reconstructs each $m$, and checks both $\sigma(m)=km$ and $\sigma(x)=m$ by multiplying geometric sums. The abundancies 3 through 11 contribute respectively 6, 36, 65, 245, 516, 1,136, 2,164, 1,710 and 2 distinct targets. The largest has 1,907 decimal digits. A second implementation independently produced witnesses for all 5,880.

There are 5,496 distinct input primes. Below $2^{64}$ the verifier uses strong probable-prime tests to the first twelve prime bases, in a range where Sorenson and Webster proved the combined test is deterministic. For larger inputs, up to 342 bits, it proves primality as follows. Previously certified primes give the complete factorization of $n+1$. For a fixed $D$ coprime to $n$ and each prime $r\mid n+1$, the checker finds a norm-one pair $z$ in $(\mathbb Z/n\mathbb Z)[\sqrt D]$ with $z^{n+1}=1$. If $z^{(n+1)/r}=(a,b)$, it checks $\gcd(a-1,b,n)=1$. [Sorenson and Webster, *Strong Pseudoprimes to Twelve Prime Bases*](https://arxiv.org/abs/1509.00864)

For any prime $\ell\mid n$, the last check ensures that the order of $z$ modulo $\ell$ contains the full $r$-part of $n+1$. The integers $n$ being tested are odd. As $\ell\nmid D$, the quadratic algebra over $\mathbb F_\ell$ is either split or a field. Its norm-one group has size $\ell-1$ in the split case and $\ell+1$ in the field case. This group is the same for every $r$ because $D$ is fixed. Its size is divisible by $n+1$, so $\ell\ge n$ and $n$ is prime. A certificate consists solely of modular arithmetic and the already certified prime factors.

## The interval and the perfect numbers

The verifier exhibits 730 distinct multiperfect numbers below $10^{152}<e^{350}$: 717 with abundancy above two, 12 even perfect numbers, and 1. Flammenkamp's count of 730 for the entire larger interval accounts for every target there. The perfect-number witnesses below the cutoff use only the Mersenne exponents through 127, checked by Lucas–Lehmer. For $8128$, a direct divisor-sum sieve on $1\le x<8128$ verifies impossibility, since $\sigma(x)>x$ for $x>1$.

For a Mersenne prime $M_P=2^P-1$, the even perfect number is $N_P=2^{P-1}M_P$. If distinct exponents $d$ of Mersenne primes have sum $P-1$, multiplicativity gives $\sigma(2^{P-1}\prod_d M_d)=N_P$. Kevin Brown established the even-preimage characterization in his study of sublime numbers. Applying it to GIMPS's 52 listed exponents gives witnesses for 47. Three additional odd witnesses are $5$ at $P=2$, $7\cdot61$ at $P=5$, and $127(2^{513}M_{521}-1)$ at $P=521$. The last prime factor is certified by the quadratic order test above. These three small-exponent cases also occur in earlier sequence tables. For the much larger exponents the symbolic checks use the published GIMPS primality results. [Brown, *Sublime Numbers*](https://mathpages.com/home/kmath202/kmath202.htm) · [GIMPS](https://www.mersenne.org/primes/) · [Earlier A146542 data](https://oeis.org/A146542/b146542.txt)

Run these two commands with ordinary Python and the original archive:

~~~sh
python notes/check_multiperfect_preimages.py mpn.gz --witnesses regenerated.tsv
python notes/check_known_perfect_preimages.py
~~~

The first reconstructs the published table. The second prints a subset for each of the 47 even constructions and checks the $P=521$ odd witness. The proofs, witness generation and internal review were AI-assisted.

A second implementation tests a separate collection of replacements whose prime bases can all be checked by trial division. Run it with the same archive. [Independent check](check_a354073_two_blocks.py)
