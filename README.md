# Proofs on integer sequences

Mathematical proofs, counterexamples and reproducible checks released by [@taylorbereiter](https://github.com/taylorbereiter) with OpenAI Codex. The derivations, code and internal proof checks were AI-assisted. Each result identifies its source, verification method and known earlier work.

## A counterexample for the Duchon numbers

Peter Bala's October 24, 2024 conjecture on the OEIS record A060941 asserts a divisibility law for recursively transformed sequences of lattice-path counts. At the first recursive step, the conjecture predicts agreement between indices 1 and 7 modulo 343. Their values already differ modulo 7. An October 2026 paper identified this recursive case as open. [Original conjecture](https://oeis.org/A060941) · [Earlier paper](https://doi.org/10.5281/zenodo.23433600)

The two values are

$$
v(1)=2,\qquad v(7)=\frac{4\,425\,312\,797}{20}\equiv4\pmod7.
$$

The denominator 20 is invertible modulo 7. Lean 4.33.1 verified the two values from the defining power series and checked that the proposed universal statement fails. The format of the counterexample is indexed by the sequence author's conventions, with iterate $i=2$, prime $p=7$ and $n=k=1$. [Lean proof](lean/Duchon.lean)

Ravi Bajaj's August 2026 checker had already listed both exact values. The accompanying manuscript described the recursive divisibility question as unresolved. We independently recomputed the coefficients, identified their incompatible residues and formalized the disproof. [Earlier numerical values](https://github.com/rbajaj5/a183068-supercongruence/blob/4a1f7969174cd1aa2800082cda38b35da81f4723/verification/related/verify_exponential_coefficient_cartier.py#L166-L180) · [Previous reduction](https://github.com/rbajaj5/a183068-supercongruence/blob/4a1f7969174cd1aa2800082cda38b35da81f4723/related-results/ExponentialCoefficientCartierReduction.md#L157-L171)

The research was directed and released under the GitHub account above. The conjectures and theorems cited in the notes are credited to their authors. Publication here is a dated research record. Priority and external peer review are separate questions.

## Reproduce the formal check

In a Lake project with Lean 4.33.1 and Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`, run `lake env lean lean/Duchon.lean` from the repository root. The file prints the axioms of the six main declarations. Only Lean's standard `propext`, `Classical.choice` and `Quot.sound` were reported.

## Manuscripts and verification

| Result | What was established | Evidence |
| --- | --- | --- |
| A096352 | Plewe's proposed row lengths first fail at row 8. The exact formula counts consecutive strict increases until stabilization. | [Counterexample, formula and credits](primes/dyadic-almost-prime-rows.md) |
| A354072 and A354073 | Explicit divisor-sum preimages for all 5,880 proper multiperfect numbers in Flammenkamp's 2022 data, and for 50 of the 52 known even perfect numbers. Applying Flammenkamp's exhaustive enumeration verifies the conjecture throughout the interval below $e^{350}$. | [Proof and witness table](notes/multiperfect-preimages.md) · [Remaining perfect-number case](notes/a354073-32nd-perfect.md) |
| A146542 | An exact enumeration gives 115 consecutive terms beyond the earlier 99-row table. The odd-preimage counts for the three new target perfect numbers are 0, 0 and 77. | [Proof and attribution](notes/a146542-perfect-preimages.md) · [Terms 100–214](notes/a146542-extension.tsv) |
| A120934 | Every positive count occurs infinitely often in prime-anchored windows of logarithmic length. This answers the 2006 existence question by applying existing prime-gap theorems. | [Proof and quantitative corollary of Freiberg](primes/logarithmic-prime-windows.md) |
| A380277 | Every row of von Brömssen's duplicate-free array continues indefinitely. The rows partition all primes and start at the successive Ramanujan primes. | [Proof and original question](primes/disjoint-bertrand-rows.md) · [Finite certificate](primes/check_disjoint_bertrand.py) |
| A323653 | If the divisor sum of a positive integer is a prime power times that integer, an exact divisibility criterion decides whether its divisor sum is also multiperfect. This covers a subcase of Karttunen's conjectures. | [Proof, credits and Lean verification](lean/a323653-prime-power.md) |
| A206622 | An independent modular-form proof gives 14 finite certificates for cases of Lien-Hung Su's earlier all-depth theorem. | [Sturm certificates and Su's theorem](congruences/a206622-sturm.md) · [Checker](congruences/check_a206622_sturm.py) |
| A229607–A229610 | Every row of Kimberling's four arrays has a positive finite scaled limit. Exact bounds certify all sixteen decimal prefixes reported in 2013. | [Proof and bounds](primes/prime-array-limits.md) · [Shevelev's earlier first-column characterization](primes/tripling-first-columns.md) |
| A055496 and A006992 | Ordowski's two Bertrand prime sequences have a limiting ratio strictly between 5.1648264069 and 5.1648264086. Bounds also certify the reported nine and twelve decimals of the individually normalized limits. | [Ratio and historical numerical estimates](primes/bertrand-prime-ratio.md) · [Twelve-decimal proof](primes/bertrand-lower-constant.md) |
| A362676 | The exponent of 2 in the nth term is $3v_2(n)+s_2(n)+1$, where $s_2(n)$ counts its binary ones. This treats the prime 2. Wentao Li previously proved the original conjecture for primes at least 5. | [Binary valuation and prior work](congruences/a362676-binary.md) |
| A215926 | Every attained multiplier has a positive natural density. The density above threshold $y$ is asymptotic to $e^{-\gamma}/\log y$. This extends Li's structural analysis and applies a classical abundance estimate of Erdős. Marcus's original conjectures remain open. | [Distribution proof and sources](notes/deficient-multiplier-distribution.md) |
| A060941 | A counterexample at the first recursive step of Bala's conjecture. Blanco Gómez had already proved the distinct conjecture about direct powers. | [Short proof and previous work](congruences/duchon-counterexample.md) · [Independent path-count calculation](congruences/check_duchon.py) |
| A376466 | Independent proof of the ordinary cubic congruence, with a repair for an auxiliary valuation bound in an earlier public proof draft. Our extension at the prime 3 gives exponent $3e-1$, sharp already at the first level. | [Ordinary proof](congruences/a376466-ordinary.md) · [Ternary extension](congruences/a376466-ternary.md) · [Quadratic kernel](congruences/a376466-cartier.md) · [Earlier draft](https://github.com/rbajaj5/a183068-supercongruence/pull/118) |
| A365029 | For all $A\ge2$, $B\ge1$, and primes $p\ge5$, the mixed binomial sum obeys the adjacent congruence at every level. Sarvesh Kapre had already formalized the entire family, including $B=0$. This is an independent paper derivation. | [Proof and prior work](congruences/a365029-full.md) · [Higher-level checks](congruences/check_binomial_levels.py) |
| A362732 and A362733 | Independent proofs of the prime-3 congruences at every iterate. Sarvesh Kapre’s Lean proofs appeared earlier on November 29. The note also treats specific exceptional primes for five related sequences. | [Proof, exact ranges and sources](congruences/exceptional-primes-and-duchon.md) · [Computational checks](congruences/check_exceptional.py) |
| A237720 and A237721 | Three prime square-root assertions and a fourth assertion on square-valued integer square roots. The prose proofs combine explicit analytic estimates under the classical Riemann hypothesis with finite Lean certificates. The proofs use the Lean community’s published certification of RH. | [Three prime-root assertions](primes/sqrtprime-proof.md) · [Square-valued roots](primes/square-root-square-proof.md) · [Exact finite statements against upstream](lean/SunUpstream.lean) · [Unconditional growth estimates](primes/unconditional-optimal-order.md) |
| A061232 | If $a(n)$ counts primes between $n!$ and $(n+1)!$, then $\lfloor a(n+1)/a(n)\rfloor=n$ for every $n\ge3$. The proof is unconditional. The stronger printed inequality already has a public disproof. | [All-input proof and asymptotic](primes/factorial-prime-ratios.md) · [Exact finite checks](primes/check_factorial_prime_ratios.py) |
| A060199 and A111252 | At least $\max(4,2n+1)$ primes lie strictly between successive positive cubes, by Schoenfeld's bound under RH and a finite check. The infinitude and count of primes between consecutive squares with prime difference follow from Bazzanella's earlier theorem. | [Cube bound](primes/prime-cubes-proof.md) · [Square gaps](primes/surrounding-square-gap-primes.md) |
| Cellular automata | Inductive proofs and exact certificates describe 116 sequences for 41 two-dimensional rules. Among the tested formulas, 34 recurrence assertions and three closed forms fail as printed. The ledger identifies the affected indices. | [Proof and ledger](automata/README.md) · [12 additional one-dimensional cases](automata/line-automata.txt) |
| Earlier results and corrections | A079489 is a consequence of Blanco Gómez’s prior theorems and Lagrange inversion. The A005103 disproof and the triangular-grid counterexample also have earlier public proofs. The original A026796 shift already has a public disproof. We give a bijection for the corrected shift. | [A079489](congruences/a079489-full.md) · [A005103 and two short deductions](notes/short-proofs.txt) · [Earlier triangular-grid proof](https://github.com/lefttosolve2/open-math-agents/pull/49923) · [Previously published shift disproof](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a026796.lean) · [Corrected partition bijection](lean/PartitionShift.lean) |

The [remaining congruence notes](congruences/) give independent derivations of previously treated families, with references to the earlier work. The [shorter sequence notes](notes/) include the three-row lattice-strip generating functions and a partial reduction for the prime values of a divisor sum.

A [separate proof-complexity note](notes/binary-pigeonhole.md) gives bounds for bit-query trees on binary pigeonhole formulas and explains what a deterministic verifier must inspect. NP versus coNP remains open.

Two computations extend finite bounds. The smaller member of a pair of perfect powers differing by two was checked through $10^{50}$, with the sole pair $(25,27)$. Three conditions on $\pi(n-p)$ were checked through one billion. The unrestricted questions remain open. [Perfect-power check](bounds/perfect-powers-notes.md) · [Prime-count check](bounds/sun-pi-sieve-notes.md)

The proof files in [lean](lean/) identify precisely which declarations were machine-checked. The all-level binomial arguments and analytic prime estimates are manuscripts. They have received internal AI-assisted review and exact computational checks. External peer review is pending. [Reproduction instructions](REPRODUCE.md) · [Data attribution](automata/NOTICE.md)
