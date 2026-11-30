# First columns of the two tripling prime arrays

Clark Kimberling's arrays select the least prime absent from all earlier rows as the start of each row. In A229609, each row continues by taking the largest prime below three times the previous term. In A229610 it takes the smallest prime above three times the previous term. Both entries index rows and columns starting at 1. Their first columns, in increasing order, are respectively Shevelev's 3-over-Ramanujan sequence A164952 and its 3-over-Labos counterpart A164958, with the small-prime conventions in the displayed OEIS data. [A229609](https://oeis.org/A229609/internal) · [A229610](https://oeis.org/A229610/internal) · [A164952](https://oeis.org/A164952/internal) · [A164958](https://oeis.org/A164958/internal)

## Proof

Write \(D(s)\) for the largest prime below \(3s\) and \(U(s)\) for the smallest prime above \(3s\), where \(s\) is prime. Both maps are nondecreasing and send \(s\) to a larger prime. For \(D\), Bertrand's postulate gives a prime strictly between \(s\) and \(2s\).

For either map \(F\), the first column consists exactly of the primes outside its image. Indeed, each prime \(p\) is eventually covered. Every row started while \(p\) is still absent uses a new seed at most \(p\), and there are only finitely many such seeds. If \(p=F(s)\), then \(s<p\). Before \(p\) can be chosen as a seed, \(s\) must already appear in a previous row, whose next term is \(p\). If \(p\) is outside the image, its first appearance must instead be at the start of a row. The least-unused rule lists these seeds in increasing order.

For any prime \(p\ge 11\), there are unique consecutive primes \(a,b\) satisfying \(a<p/3<b\), with \(a\ge 3\). We cannot have equality at either end because three times a prime is composite.

* For \(D\), every possible predecessor \(s\) satisfies \(s\ge b\). Since \(D(b)\ge p\), monotonicity shows that \(p\) has a predecessor precisely when \(D(b)=p\). Thus \(p\) starts a row precisely when \((p,3b)\) contains a prime. This is the defining interval condition of A164952.
* For \(U\), every possible predecessor \(s\) satisfies \(s\le a\). Since \(U(a)\le p\), monotonicity shows that \(p\) has a predecessor precisely when \(U(a)=p\). Thus \(p\) starts a row precisely when \((3a,p)\) contains a prime. This is the defining interval condition of A164958.

For \(p<11\), the down map begins \(D(2)=5,\ D(3)=7\), and the up map begins \(U(2)=7\). Both maps increase their arguments, and \(D(5)=13\) and \(U(3)=11\), so there are no additional images below 11. The first column below 11 is therefore \(2,3\) for A229609 and \(2,3,5\) for A229610. These agree with the initial terms displayed by the two target records. Their written interval conditions specify a left-hand prime at least 3, so the displayed terms fix membership for these small primes. Reading the condition as an unrestricted logical implication would make it vacuously true at all four primes below 11.

## Earlier work

Shevelev proved the greedy-orbit sieve at multiplier 2 in Theorem 21 and gives the upward analogue immediately afterward. In section 10 he describes the first sieve at arbitrary \(v\ge 2\), introduces the over-Labos definitions by symmetry, and explicitly identifies the \(v=3\) over-Ramanujan sequence with A164952 in equation (41). The argument above specializes this earlier framework to the two array records and spells out the boundary cases. [Shevelev, *Ramanujan and Labos Primes, Their Generalizations, and Classifications of Primes*, J. Integer Sequences 15 (2012), §§6, 10](https://cs.uwaterloo.ca/journals/JIS/VOL15/Shevelev/shevelev19.pdf)
