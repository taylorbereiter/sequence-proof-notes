# The eight base-four permutable primes

Exactly eight primes remain prime after every permutation of their base-four digits. In decimal these are **2, 3, 5, 7, 13, 23, 29 and 53**. Thus base four answers Open 6(3) of Gasarch, Gezalyan and Patrick, who ask for a base with finitely many permutable primes. Xinyao Chen's table, added to *World of Numbers* in November 2022, already lists the seven nonrepunits and states the near-repdigit restriction for every base through ten and every even base through 32. Chen's accompanying table also describes the base-four circular-prime data as complete. Since every permutable prime is circular, that claim already implies finiteness in base four. The OEIS circular-prime entry labels its own stronger list conjectural. Our contribution is an independent all-length proof of the permutable-prime classification. A separate argument below shows why testing a fixed set of possible prime divisors cannot suffice in any base at least three. A structural restriction in every base also addresses Open 6(1). [Open Problems Column, p. 4](https://www.cs.umd.edu/~gasarch/open/don.pdf#page=4) · [Chen's tables](https://www.worldofnumbers.com/circular.htm) · [OEIS A293657](https://oeis.org/A293657)

Lean 4.33.1 verifies the equivalence for every natural number using its ordinary base-four digits. The proof uses Mathlib and reports only the standard axioms of propositional extensionality, classical choice and quotient soundness. [Complete Lean proof](../lean/BaseFourClassification.lean)

## A constraint in every base

Every multidigit permutable prime uses only digits coprime to its base $b$. If the digit zero appears, place it last and a nonzero digit first. The resulting positive multiple of $b$ is composite unless it equals the prime $b$, whose two digits can be reversed to give $1$. Once zero is excluded, any nonunit digit in last place gives a multiple of a prime divisor of $b$, larger than that divisor.

Fix a prime $p\nmid b(b-1)$. Suppose a base-$b$ permutable prime has $L\ge 2(p-1)$ digits and $b^{L-1}>p$. There is a residue class modulo $p$ containing at least $L-p+2$ of the digits, counted with multiplicity.

To prove this, let $m$ be the largest multiplicity of a residue. A multiset of size $L$ contains at least $\min(\lfloor L/2\rfloor,L-m)$ disjoint pairs with different residues. If $m>L/2$, pair every item outside the largest class with an item in that class. Otherwise arrange equal residues consecutively and pair position $j$ with $j+\lceil L/2\rceil$ for the first $\lfloor L/2\rfloor$ positions. If $m\le L-p+1$, select $p-1$ disjoint unequal pairs and put each pair in consecutive places of the word. Swapping pair $j$ adds a nonzero residue $c_j$ modulo $p$, since its place-value difference is $b^{2j}(b-1)$. Independently applying swaps produces a translate of the subset sums of $c_0,\ldots,c_{p-2}$. These cover every residue. Indeed a nonempty proper set $S\subset\mathbb F_p$ is never invariant under a nonzero translation, so $|S\cup(S+c_j)|\ge\min(p,|S|+1)$. Starting with $\{0\}$ gives the assertion after $p-1$ additions. Some permutation is therefore divisible by $p$. Its value is still at least $b^{L-1}>p$, which contradicts primality.

Choosing any prime $p>b$ shows that all but $p-2$ digits of a sufficiently long permutable prime coincide. In particular their number at width $L$ is $O_b(L^{p-2})$ for fixed $b$ and fixed $p>b$.

## Two movable exceptional digits

Suppose a word has a frequently occurring digit $a$ and two exceptional digits $c,d$, which may equal each other. For a prime $p\nmid b$ put $H=\langle b\rangle$ in $\mathbb F_p^\times$ and $h=|H|$. If at least $2(h-1)$ copies of $a$ are available, put one exceptional digit in each of two adjacent blocks of $h$ places, filling remaining block positions with $a$. Moving these two digits independently realizes, up to translation, all residues in

$$
(c-a)H+(d-a)H.
$$

The second block has the same powers because $b^h\equiv1\pmod p$. If this sum is $\mathbb F_p$ and all arrangements exceed $p$, the word cannot be permutable prime. In particular when $p>b$ and $b$ generates the nonzero residues, both summands equal $\mathbb F_p^\times$ and their sum fills $\mathbb F_p$ for odd $p$.

The accompanying script verifies a finite consequence. For **every base $2\le b\le100$ and width $L\ge200$**, a permutable prime has at most one exceptional digit. For each $b$ it first selects the least prime $q>b$, so that at least $L-q+2$ copies of one digit are available. For each pair of possible nonzero exceptional differences it finds a witnessing prime $p$ and explicitly checks the residue sum above. It checks $L\ge2(q-1)$, $L-q+2\ge2(h-1)$, $L\ge2h$ and $b^{L-1}>\max(p,q)$ at its individually computed threshold, whose maximum is 200. [Python checker](check_permutable_structure.py)

## The limitation of a fixed set of prime divisors

In every fixed base $b\ge3$ and for every finite set $S$ of primes, there are arbitrarily long words with exactly one exceptional digit such that **every digit permutation is coprime to every prime in $S$**. In base four, at least one of these permutations is nevertheless composite at each such even length $L\ge4$. Thus any proof that uses only a fixed list of possible prime divisors leaves arbitrarily long candidates.

Choose two digits $a<c$ coprime to $b$ such that every prime divisor of $c-a$ divides $b$. For odd $b$ take $1,2$. For $4\mid b$ take $b/2-1,b/2+1$. For $b\equiv2\pmod4$, $b\ge6$, take $b/2-2,b/2+2$. In the latter two cases the differences are 2 and 4, and the displayed odd digits are coprime to $b$.

Let $Q$ be the product of the primes in $S$ that do not divide $b$. Take $L$ to be any positive even multiple of the multiplicative order of $b$ modulo $(b-1)Q$. Then $Q$ divides $R_L=(b^L-1)/(b-1)$. Every permutation has value $aR_L+(c-a)b^i$ for some $0\le i<L$. Modulo each prime dividing $Q$ the second term is a unit, and modulo each prime dividing $b$ the units digit is either $a$ or $c$. This proves the assertion. In base four the even-length factorization below gives the promised composite member.

## The base-four classification

Only digits 1 and 3 may occur in a multidigit base-four permutable prime. At width $L\ge13$ take $q=5$ in the swap argument. At least $L-3\ge10$ digits coincide. Modulo 13, $H=\langle4\rangle=\{1,3,4,9,10,12\}$ has size six and $H+H=\mathbb F_{13}$, by adding its six displayed residues. Any two exceptional digits have the same difference from the majority, either 2 or $-2$. The two-block obstruction rules them out. For $2\le L\le12$ the checker enumerates the number of threes and all their choices of positions, with primality tested by trial division. The complete lists are $11,13,31$ at width 2 and $113,131,311$ at width 3, all written in base four. Widths 4 through 12 have no examples. An independent sieve groups every prime below $4^{12}$ by its digit counts and compares the size of each group with the exact number of rearrangements, including those with initial zeros. [Independent short-width check](check_base_four_by_orbits.py)

The base-four repunit $R_L=(4^L-1)/3=(2^L-1)(2^L+1)/3$ is composite for $L\ge3$, since the factor divisible by 3 then exceeds 3. All-threes words are multiples of 3. A single three in a word of ones gives the values $N_i=R_L+2\cdot4^i$, $0\le i<L$. For $L\ge4$ at least one is composite, as follows.

* If $L$ is even set $i=(L-2)/2$. Then $3N_i=(2^{L+1}-1)(2^{L-1}+1)$. Both factors exceed 3, and after removing 3 the product still has two nontrivial factors.
* If $L\equiv1\pmod3$, each $N_i\equiv L+2\equiv0\pmod3$. If $L\equiv2\pmod3$, then $R_L\equiv5\pmod7$ because 4 has order 3 modulo 7, so $N_0\equiv0\pmod7$.
* The remaining lengths are odd multiples of 3 and at least 9. Then $4^L\equiv-1\pmod{13}$ and $4^4\equiv9\equiv1/3\pmod{13}$. Thus $N_4\equiv0\pmod{13}$. All divisible values in these last two cases exceed their divisors.

The last family has one digit 1 in a word of threes. Its members are $4^L-1-2\cdot4^i$. Put that digit in the $4^1$ position. The result is $4^L-9=(2^L-3)(2^L+3)$, composite for every $L\ge3$. This disposes of all long words. The two single-digit primes are 2 and 3; the two- and three-digit words listed above give 5, 7, 13, 23, 29 and 53 in decimal.

The classical decimal restrictions were studied by Bhargava and Doyle, Boal and Bevis, and Mavlo. Seidov also considered decimal computation. [Bhargava and Doyle](https://www.cs.umd.edu/~gasarch/TOPICS/permprimes/pp-bha-1974.pdf) · [Boal and Bevis](https://www.cs.umd.edu/~gasarch/TOPICS/permprimes/pp-boal-1982.pdf) · [Mavlo](https://www.cs.umd.edu/~gasarch/TOPICS/permprimes/pp-mavlo-1995.pdf) · [Seidov](https://arxiv.org/abs/math/9907064)
