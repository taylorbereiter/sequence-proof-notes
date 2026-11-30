# How often decimal prime descendants occur

For a nonnegative integer $n$, a prime decimal child is a prime $10n+d$, where $0\le d\le9$. A prime descendant is reached by taking one or more child steps, with every new number prime. Write $A(n)$ for the number of descendants, allowing the value $+\infty$. Ya-Ping Lu conjectured in 2021 that $A(n)=0$ has natural density one and that $A(n)\le83$ for all $n$. Alex Ratushnyak proposed a bound for prime roots in 2012. Lorenzo Sauras Altuzarra discusses these proposed uniform bounds in his 2023 dissertation. [Lu, A346979](https://oeis.org/A346979) · [Ratushnyak, A214342](https://oeis.org/A214342) · [Sauras Altuzarra, §3.3.5](https://repositum.tuwien.at/bitstream/20.500.12708/194134/1/Sauras%20Altuzarra%20Lorenzo%20-%202023%20-%20From%20logic%20to%20discrete%20geometry%20via%20lattices.pdf)

**Theorem.** Put $D_k(X)=\#\{1\le n\le X:A(n)\ge k\}$. For fixed $k\ge1$,

$$
 D_k(X)\ll_k\frac{X}{(\log X)^k},\qquad
 \#\{p\le X:p\text{ prime},\ A(p)\ge k\}
 \ll_k\frac{X}{(\log X)^{k+1}}.
$$

Moreover,

$$
 D_1(X)=\pi(10X)+O\!\left(\frac{X}{(\log X)^2}\right),
 \qquad
 \#\{1\le n\le X:A(n)=1\}
 =\pi(10X)+O\!\left(\frac{X}{(\log X)^2}\right).
$$

Thus $A(n)=0$ has density one, and among roots with at least one descendant the proportion having exactly one tends to one. The Hardy–Littlewood prime-tuples conjecture predicts that the two upper bounds in the first display have the correct order for every fixed $k$. Dickson's conjecture alone implies that no uniform upper bound on $A(n)$ exists, even among prime roots. These implications leave Lu's uniform bound undecided unconditionally.

**Proof of the density assertion.** A root has a descendant precisely when it has a prime child. For integer $X\ge1$, the total number of children of roots $1,\ldots,X$ is $\pi(10X+9)-4$. Thus $D_1(X)\le\pi(10X+9)$, and the prime number theorem gives the asserted density one immediately. The zero set is the empty-decade sequence A032352, and its prime members form A119289. [A032352](https://oeis.org/A032352) · [A119289](https://oeis.org/A119289)

**Proof of the bounds.** For $n\ge1$, every prime child ends in a digit from $\mathcal D=\{1,3,7,9\}$. If at least $k$ descendants occur, take the first $k$ in order of increasing depth, breaking ties by numerical order. All their nonroot ancestors are included. This selects a set of exactly $k$ nonempty digit strings, each of length at most $k$. There are finitely many possible sets for fixed $k$.

The integer at a string $w$ is $L_w(n)=10^{|w|}n+[w]_{10}$, where $[w]_{10}$ is its decimal value. Distinct strings give nonproportional linear forms. For equal lengths their constant coefficients differ. For different lengths, proportionality would force the longer constant coefficient to be a multiple of 10, which its final digit forbids. The extra form $L_0(n)=n$ is also nonproportional to every descendant form.

For any fixed collection of $j$ such forms, the upper-bound sieve gives $O(X/(\log X)^j)$ simultaneous prime values up to $X$. If a prime divides their product for every input, simultaneous primality confines $n$ to the finitely many places where one form equals that prime. Otherwise the standard prime-tuples upper bound applies. Sum over the finite set of possible strings, with $j=k$ for general roots and $j=k+1$ for prime roots. [Green and Tao, *Restriction theory of the Selberg sieve, with applications*, equation (1.8)](https://arxiv.org/pdf/math/0405581#page=4)

The excess of the total child count over $D_1(X)$ is at most three times the number of roots with two or more descendants, since each root has at most four children. The $k=2$ bound now gives the first asymptotic formula. Subtracting $D_2(X)$ gives the second formula. These arguments also apply if a finite number or even infinitely many of the forests are infinite.

**Conditional lower bounds.** Append the digit 3 repeatedly. The resulting $j$-th form is

$$
 L_j(n)=10^j n+\frac{10^j-1}{3},\qquad
 3L_j(n)+1=10^j(3n+1),\qquad L_0(n)=n.
$$

For any prime $\ell\ne3$, choose $n\equiv-1/3\pmod\ell$. Then every $L_j(n)\equiv-1/3\not\equiv0\pmod\ell$, including $L_0(n)$. For $\ell=3$, choose $n\equiv1\pmod3$: the recursion $L_{j+1}=10L_j+3$ gives $L_j(n)\equiv1\pmod3$ for every $j$. Thus the whole chain of any fixed length is admissible, even when the root is required to be prime. Dickson's conjecture gives infinitely many such prime roots. The quantitative Hardy–Littlewood conjecture gives $\gg_k X/(\log X)^k$ starting integers with the $k$ descendants prime and $\gg_k X/(\log X)^{k+1}$ with the root also prime. [Prime-tuples conjecture for linear forms, Green and Tao, equation (1.6)](https://arxiv.org/pdf/math/0405581#page=3)

**The first branching coefficient.** The quantitative conjecture predicts

$$
 D_2(X)\sim \frac{656}{3}\,C_2\,\frac{X}{(\log X)^2},
 \qquad C_2=\prod_{\ell>2\text{ prime}}\left(1-\frac{1}{(\ell-1)^2}\right).
$$

Two vertices can be witnessed by one of six pairs of siblings or by one of sixteen two-step chains. Distinct witnesses occurring together require at least three distinct prime forms; the sieve bounds their overlap by $O(X/(\log X)^3)$. For digits $a,b\in\mathcal D$, the sibling forms are $10n+a,10n+b$, with $a<b$. The chain forms are $10n+a,100n+10a+b$. At 2 and 5 no input is forbidden. At any other prime $\ell$ there are two forbidden residues, except that the two coincide if $\ell\mid b-a$ for siblings or $\ell\mid b$ for chains. The common singular series for two distinct forbidden residues at all $\ell\ne2,5$ is

$$
 4\cdot\frac{25}{16}\cdot\frac{16}{15} C_2=\frac{20}{3}C_2.
$$

A prime with coinciding residues multiplies this by $(\ell-1)/(\ell-2)$. The six sibling multipliers add to $8$, since exactly two differences equal 6. For a chain the multipliers at final digits $1,3,7,9$ are $1,2,6/5,2$; summing over four first digits gives $124/5$. The stated coefficient follows. This prediction also applies to exactly two descendants, because $D_3(X)\ll X/(\log X)^3$.

The companion verifier enumerates the first 21 full forests and checks the two-vertex multipliers using rational arithmetic. An independent child-and-grandchild sieve through $X=100{,}000$ finds 59,364 roots with at least one descendant, including 19,213 with exactly one. [Verification program](check_decimal_prime_descendants.py)
