# Three conjectures of Zhi-Wei Sun concerning prime square roots

Define $a(n)$ to be the number of primes $p\le(n+1)/2$ for which $\lfloor\sqrt{n-p}\rfloor$ is prime. The following three statements hold under the classical Riemann hypothesis (RH). The proof separates an explicit analytic estimate from a finite certificate.

1. For $n>5$, $a(n)>0$.
2. $a(n)=1$ exactly for $n=6,23,24,111,112,\ldots,120$.
3. For $n>2$ there is a prime $p<n$ such that $\lfloor\sqrt{n+p}\rfloor$ is prime.

The classification in statement 2 ranges over all nonnegative integers, including $n=0$. The natural-number square root in the pinned source is the floor of the nonnegative real square root. [Sun's original questions](https://oeis.org/A237720) · [Exact Lean statements](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/237720.lean)

## Prime interval theorems

Write $\log$ for the natural logarithm. Dusart's Proposition 6.8 gives a prime in $(x,x+x/(25\log^2 x)]$ for every real $x>396738$. Carneiro, Milinovich and Soundararajan's Theorem 5 gives a prime in $[x,x+(22/25)\sqrt x\log x]$ for every real $x\ge4$ under the ordinary Riemann hypothesis. [Dusart, *Estimates of Some Functions Over Primes without R.H.*, Prop. 6.8 (2010)](https://arxiv.org/pdf/1002.0442) · [Carneiro, Milinovich and Soundararajan, *Fourier optimization and prime gaps*, Thm. 5 (2019)](https://doi.org/10.4171/CMH/467)

## Inputs with $\sqrt n\ge10^6$

Set $t=\sqrt n$, $L=\log t$, and $H=t^2/(4L^2)$. For any $4\le y\le H$, the second interval theorem gives a prime in $[y,y+22t/25]$. Indeed $\sqrt y\le t/(2L)$ and $\log y\le2L$.

For the plus sign take a prime $q\in(t,t+t/(25L^2)]$ by Dusart and put $D=q^2-n$. Since $q+t\le3t$, we have $0\le D\le3t^2/(25L^2)<H$. Apply the preceding bound at $y=\max(4,D)$. It yields a prime $p$ with
$$D\le p\le D+4+22t/25\le D+2q.$$
Also $p\le H+4+22t/25<t^2=n$, since $L>1$ and $t\ge10^6$. Thus $q^2\le n+p<(q+1)^2$.

For the minus sign put $x=t-t/(8L^2)$. Then $x\ge0.99t\ge396738$ and $\log x\ge0.9L$. Dusart gives a prime $q$ such that
$$t-\frac{t}{8L^2}<q\le t-\left(\frac18-\frac4{81}\right)\frac{t}{L^2}<t-\frac{t}{16L^2}\le t-4.$$
The last inequality follows because $t/\log^2t$ increases on $[10^6,\infty)$ and $10^6/\log^2(10^6)>64$. In particular $q>0.99t$. Put $D=n-q^2$. From $4<t-q<t/(8L^2)$ it follows that $D>4(t+q)$ and $D<H$. Starting at $y=D-2q>4$, obtain a prime $p_1\le y+22t/25$. Starting again at $p_1+1$, obtain a second prime $p_2\le y+44t/25+1<D$, since $44t/25+1<2q$. The second starting value is below $D<H$, as required. Both primes lie in $[D-2q,D]$ and both are at most $D<H<n/2$. Consequently $q^2\le n-p_i<(q+1)^2$, giving $a(n)\ge2$.

## Inputs with $600\le\sqrt n\le10^6$

The accompanying sieve establishes that every real $y\in[2,10^6]$ has a prime in $[y,y+128]$. It includes the next prime after $10^6$, and its largest measured gap is 114. Throughout this range of $t$, every $y\in[4,300t]$ has a prime in $[y,y+t/4]$. For $y\le396738$ this follows from the sieve and $128\le t/4$. For larger $y$, Dusart gives an increment at most $300t/(25\log^2y)<t/4$, since $\log y>10$.

For the plus sign choose a prime $q\in[t,t+128]$ and let $D=q^2-n$. Then $0\le D\le256t+128^2\le284t$. Take a prime starting at $\max(4,D)$ with increment at most $t/4$. This gives $D\le p\le D+4+t/4\le D+2q$, and $p<n$ since $284t+4+t/4<t^2$.

For the minus sign choose a prime $q\in[t-132,t-4]$ by starting at $t-132$ in the short sieve. For $D=n-q^2$ we have $4(t+q)\le D\le264t\le n/2$. From $y=D-2q>4$ take two successive prime witnesses, starting at $y$ and then $p_1+1$, each with increment at most $t/4$. Both fit below $D$ because $t/2+1<2(t-132)\le2q$. Both starting points are within $[4,300t]$. This supplies the two required distinct primes.

## Finite range and checks

For $0\le n<600^2$, the accompanying standard-library Python program checks the exact statements by interval counting. For each pair of primes $p,q$, it adds one to the count on the integer interval $[p+q^2,p+q^2+2q]\cap[2p-1,\infty)$ for the minus sign, and on $[q^2-p,q^2+2q-p]\cap[p+1,\infty)$ for the plus sign. These are exactly the required predicates. Each $p$ gives at most one $q$ for any given $n$. Prefix sums yield all counts. A direct evaluation of both definitions gives the same counts on all $0\le n<1500$.

The minus count vanishes precisely for $n=0,\ldots,5$. The 13 indices with count one are exactly those in claim 2. The plus count is positive at every tested $n\ge3$. The analytic argument supplies at least two minus witnesses and one plus witness for every remaining integer.

**Verification and prior work.** The Lean declarations `primeCount_finite` and `primePlus_finite` certify the classifications for $n<360000$. The accompanying Python verifier also checks the finite prime-gap estimate. The analytic deductions above are mathematical proofs in prose. The cited RH theorem concerns the classical Riemann zeta function. [Lean FRO and Mathlib Initiative, 21 November 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)

Sun recorded the conjectures on OEIS in February 2014. Earlier catalog work reported finite checks, including the singleton classification through 1,001,200. A search by sequence number and by the mathematical statements located no earlier complete argument for these three all-input claims. The search was last checked on 29 November 2026. [Sun, A237720](https://oeis.org/A237720) · [Earlier catalog work](https://lefttosolve.com/p/OeisA237720.conjecture_2/agent.txt) · [Python verifier](check_sqrtprime.py)
