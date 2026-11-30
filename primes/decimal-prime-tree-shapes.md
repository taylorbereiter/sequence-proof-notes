# Forbidden complete binary trees among decimal prime descendants

Lorenzo Sauras Altuzarra asks which rooted trees occur as components of decimal prime-descendant forests. For a positive integer $n$, append one decimal digit at a time, retaining a new vertex whenever the resulting integer is prime. The children of $n$ start the components of its forest. For any prime $p>10$, the entire downward tree rooted at $p$ is a component of the forest of $\lfloor p/10\rfloor$. [Sauras Altuzarra, *From Logic to Discrete Geometry via Lattices*, Problem 3.3.5.11, pp. 88–89](https://repositum.tuwien.at/bitstream/20.500.12708/194134/1/Sauras%20Altuzarra%20Lorenzo%20-%202023%20-%20From%20logic%20to%20discrete%20geometry%20via%20lattices.pdf)

**Theorem 1.** A complete binary tree of height five cannot occur anywhere in a decimal prime-descendant tree. Height counts edges, and each edge appends exactly one digit. The exclusion allows extra children anywhere in the ambient tree. Under Dickson's conjecture, the complete binary tree of height four occurs as an entire component infinitely often. The existence of an actual height-four example is left open.

**Proof of exclusion.** Write $D=\{1,3,7,9\}$. A positive integer's prime children all have the form $10n+d$ with $d\in D$. Modulo 21 start with all the units $R_0$. For $h\ge1$ retain a unit $r$ in $R_h$ when at least two distinct digits $d\in D$ satisfy $(10r+d)\bmod21\in R_{h-1}$. These sets are nested. At a prime vertex $p>7$, the presence of a complete binary subtree of height $h$ forces $p\bmod21\in R_h$, by induction since all descendants exceed 7.

| Height $h$ | All residues in $R_h$ |
|---|---|
| 0 | 1, 2, 4, 5, 8, 10, 11, 13, 16, 17, 19, 20 |
| 1 | 1, 2, 4, 5, 8, 10, 13, 16, 17, 19 |
| 2 | 1, 2, 4, 10, 13, 16, 19 |
| 3 | 1, 10, 16, 19 |
| 4 | 16 |
| 5 | empty |

In fact the last step covers *every* positive initial integer, including the exceptional primes 3 and 7. Its prime children all exceed 7. A child supporting height four must be 16 modulo 21, but two different appended digits differ by at most 8. Thus at most one child can support height four, whereas height five requires two. This proof places no upper bound on the length of an individual branch.

A similar mod-3 calculation excludes the complete ternary tree of height two. Every prime child $q>7$ with three or more prime children is $1\bmod3$, since at $q\equiv2\bmod3$ only the digits 3 and 9 can work. At most two of any parent's four candidate children have residue 1 modulo 3. Height one is attained even with four children, at 19 with children 191, 193, 197, 199.

## An unconditional classification through seven vertices

Every unlabelled rooted tree on at most seven vertices occurs as an entire component if and only if each vertex has at most four children. There are 81 such shapes. The table gives the counts and the largest witness root used for each size.

| Vertices | Shapes | Largest witness root |
|---|---|---|
| 1 | 1 | 53 |
| 2 | 1 | 11 |
| 3 | 2 | 283 |
| 4 | 4 | 2,503 |
| 5 | 9 | 66,643 |
| 6 | 19 | 359,041 |
| 7 | 45 | 4,375,669 |

To enumerate the possible rooted shapes, begin with a single vertex and repeatedly attach a new leaf at each vertex with fewer than four children. Every larger rooted tree is obtained this way by deleting a leaf, and sorting the encodings of the child subtrees removes duplicates. For each of the 81 explicit prime roots in the verifier, trial division tests every candidate child at every vertex, including all children of the leaves. The resulting complete components give exactly the enumerated sets. All witness roots exceed 10 and hence have a positive decimal parent. [Witness roots and verification](check_decimal_forest_shapes.py)

## A local criterion for exact finite components

Represent a finite digit-labelled rooted tree by a finite prefix-closed set $T$ of words on $D$, including the empty word. For a word $w$, put
$$
 L_w(x)=10^{|w|}x+[w]_{10},\qquad L_{\varnothing}(x)=x,\qquad m=|T|.
$$
Let the boundary be the finite set of one-digit extensions of words of $T$ which do not belong to $T$. A prime root gives exactly this finite tree if the forms indexed by $T$ are prime and all boundary forms are composite. Digit endings outside $D$ are automatically composite.

**Theorem 2.** For each prime $\ell\le m$, check whether there exists a residue $r\bmod\ell$ for which every $L_w(r)$, $w\in T$, is nonzero modulo $\ell$.

* If some check fails, every actual occurrence has prime root $p\le\ell$. Exact occurrence is then decidable by testing those finitely many roots and their boundary values.
* If all checks pass, Dickson's conjecture implies that infinitely many prime roots give exactly $T$.

Thus, subject to Dickson's conjecture, this also gives a finite decision procedure for an unlabelled finite rooted shape. Enumerate the finitely many ways of assigning distinct child digits at each vertex. A vertex with more than four children makes a decimal labelling impossible. In the finite exceptional search restrict to $p\ge11$ for Sauras Altuzarra's component question, since its parent $\lfloor p/10\rfloor$ must be positive. [Dickson's conjecture for linear forms, as stated by Maynard in the introduction](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0010437X16007296)

**Proof.** If a prime $\ell$ covers all inputs, some required prime value at an actual occurrence must equal $\ell$. Every required value is at least the root. For $\ell>m$ and $\ell\nmid10$, at most $m$ residues are lost. At 2 and 5 all nonempty words have nonzero last digit modulo the prime, and the root can take residue 1. These observations prove that the finite check detects all fixed prime divisors of the product.

To enforce the exact shape, choose for each boundary word $u$ a distinct auxiliary prime $q_u>m$ which does not divide 10 or any determinant
$$
 10^{|w|}[u]_{10}-10^{|u|}[w]_{10},\qquad w\in T .
$$
All these determinants are nonzero. Words of equal length have different values. For unequal lengths, proportionality would make the longer word's constant term divisible by 10, contrary to its last digit. The empty word has constant term zero and yields the same conclusion. Choose $q_u$ outside the finitely many prime factors, and impose $L_u(x)=0\bmod q_u$. At this residue every required $L_w(x)$ is nonzero. By the Chinese remainder theorem these conditions give a progression $x=a+Mt$, $M=\prod_u q_u$.

At each prime dividing $M$, all required forms remain nonzero throughout the progression. Modulo every other prime, $a+Mt$ runs through all residues, so admissibility is preserved. The restricted forms are distinct, have positive slopes and are pairwise nonproportional. Dickson's conjecture makes them simultaneously prime for infinitely many positive $t$. For sufficiently large $t$, each boundary value exceeds its assigned divisor $q_u$, hence is composite. No further descendant can leave $T$ without crossing that boundary, proving the assertion about the entire component.

## The height-four certificate

Take the tree formed by the prefixes of the following sixteen leaves, together with the empty word.

~~~text
3333 3337 3391 3393 3931 3937 3973 3979
9313 9319 9391 9397 9931 9933 9973 9979
~~~

Each internal vertex has two children, and $m=31$. The following choices avoid divisibility at every vertex. For each column substitute $r$ into its 31 forms modulo $\ell$.

| $\ell$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $r$ | 1 | 1 | 1 | 2 | 10 | 11 | 13 | 2 | 1 | 1 | 2 |

Theorem 2 now proves the conditional assertion in Theorem 1. Exhausting digit-labelled height-four trees whose vertices can all be units modulo 21 gives 53,946 choices, counting each unordered pair of children only once. Of these, 17,199 first fail at 11 and 4,408 first fail at 17. The other 32,339 pass all local checks. The displayed example alone suffices for the proof. [Standard-library verifier](check_decimal_forest_shapes.py)

## Relation to earlier work

Ho, Yip, Wong and Tam's 2014 paper describes branching and the restriction on digits at vertices congruent to 2 modulo 3. Its Conjecture 11 concerns infinite individual branches. Miller, Peng, Popescu, Siktar and Wattanawanichkul analyze models for walks, known one-digit starting primes and smaller bases. Dubickas proved that in base ten no fixed finite set of prime divisors blocks every arbitrarily started infinite digit path. Stephan's 2026 preprint gives the one-way mod-3 transition explicitly in Lemma C.2 and studies modular cycles for infinite walks. The height computation here concerns two choices at every vertex through consecutive levels. [Ho et al., *Classification of Prime Numbers by Prime Number Trees*](https://hlma.hanglung.com/getattachment/97fc54e1-f56b-4a65-826d-d4a9bf34c8f5/009.pdf) · [Miller et al., *Integers* 24 (2024), A78](https://web.williams.edu/Mathematics/sjmiller/public_html/math/papers/PrimeSqFreeWalkRevisedV20.pdf) · [Dubickas (2006)](https://dml.cz/handle/10338.dmlcz/137479) · [Stephan (2026), Appendix C](https://www.researchgate.net/publication/412294027_On_the_composites_among_x7)

Lu and Ratushnyak proposed uniform bounds on the *total size*, a separate question. A search of open and closed Left to Solve pull requests on 30 November 2026 found one registration under A346979 and a registration and reduction under A214342. Searches there for “prime decimal descendants” and for “Sauras” together with “3.3.5.11” returned no matches. [Lu, A346979](https://oeis.org/A346979) · [Ratushnyak, A214342](https://oeis.org/A214342) · [PR 77899](https://github.com/lefttosolve2/open-math-agents/pull/77899) · [PR 19747](https://github.com/lefttosolve2/open-math-agents/pull/19747) · [PR 40597](https://github.com/lefttosolve2/open-math-agents/pull/40597)
