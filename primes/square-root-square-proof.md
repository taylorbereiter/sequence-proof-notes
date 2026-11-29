# Prime subtractions with a square integer square root

Let $b(n)$ be the number of primes $p\le n$ such that $\lfloor\sqrt{n-p}\rfloor$ is a square, including zero. Then $b(n)>0$ for every $n>1$, and $b(n)=1$ exactly for $n=2,9,10,11,12,15,16,17$. This is Sun's February 2014 conjecture, including its complete list of singleton cases. We deduce it using the classical Riemann hypothesis (RH) and explicit prime intervals. [Sun, A237721](https://oeis.org/A237721) · [Exact catalog statement](https://lefttosolve.com/p/oeis-a237721/agent.txt)

Use two estimates with natural logarithms. Dusart gives a prime in $(y,y+y/(25\log^2 y)]$ for $y>396738$. On RH, Carneiro, Milinovich and Soundararajan give a prime in $[y,y+(22/25)\sqrt y\log y]$ for $y\ge4$. [Dusart, *Estimates of Some Functions Over Primes without R.H.*, Prop. 6.8 (2010)](https://arxiv.org/pdf/1002.0442) · [Carneiro, Milinovich and Soundararajan, *Fourier optimization and prime gaps*, Thm. 5 (2019)](https://doi.org/10.4171/CMH/467)

Take $n\ge 21028$, and let $m$ be the largest integer such that $m^4+2m^2+4\le n$. In particular $m\ge12$. Put $D=n-m^4$. Then
$$2m^2+4\le D<4m^3+8m^2+8m+7\le5m^3.$$
For the middle inequality use maximality at $m+1$. The last follows by dividing by $m^3$ and evaluating the decreasing remainder $8/m+8/m^2+7/m^3$ at $m=12$.

For every $4\le y\le5m^3$, there is a prime in $[y,y+0.97m^2]$. There are three cases.

- For $12\le m\le3000$ and $y\le396738$, the accompanying sieve finds a maximum gap of 112 between consecutive primes whose lower endpoints are at most 396738, and includes the first prime beyond this limit. Use $112\le 0.97(12)^2$.
- For $12\le m\le3000$ and $y>396738$, Dusart puts a prime in $(y,y+y/(25\log^2y)]$. The function $u/\log^2u$ increases for $u>e^2$. Thus the excess is at most $m^2\,m/(5\log^2(5m^3))$. The ratio $m/\log^2(5m^3)$ increases for $\log(5m^3)>6$, which holds for $m\ge12$. Hence its contribution as a fraction of $m^2$ is at most $3000/(5\cdot25^2)=0.96$, since $\log(5\cdot3000^3)>25$.
- For $m\ge3000$, apply Carneiro–Milinovich–Soundararajan's interval theorem. The excess is at most $m^2(22/25)\sqrt5\,\log(5m^3)/\sqrt m$. The ratio $\log(5m^3)/\sqrt m$ decreases when $\log(5m^3)>6$. Using $\log(5\cdot3000^3)<26$, the coefficient is less than $(22/25)\sqrt{5/3000}\,26<0.94$.

Starting at $y=D-2m^2\ge4$, obtain a prime $p_1$ and then apply the same bound at $p_1+1$ to obtain a distinct prime $p_2$. There is room for both because $1+2(0.97m^2)\le2m^2$. Consequently the second starting value is below $D<5m^3$. For each prime we have $D-2m^2\le p_i\le D\le n$, so
$$m^4\le n-p_i\le m^4+2m^2=(m^2+1)^2-1.$$
This proves $b(n)\ge2$ throughout the tail.

For $0\le n<21028$, the companion Python program counts directly via the same integer intervals: for each prime $p$ and integer $m\ge0$, add one to every $n$ in $[p+m^4,p+m^4+2m^2]$. Prefix sums of the endpoints supply all counts. For fixed $p$, the intervals for different $m$ are disjoint. Only 0 and 1 have count zero. Exactly $2,9,10,11,12,15,16,17$ have count one. A definition-based check over all $0\le n<1000$ returns the same counts.

**Verification and prior work.** Sun reported a finite check through $10^6$ in the original OEIS entry. The Lean declaration `squareCount_finite` checks both classifications for $n<21028$. The Python verifier independently recovers that classification and the finite prime-gap bound. The infinite tail is a prose deduction. A literature search through 29 November 2026 located Sun's finite verification and no earlier proof of the complete classification. [Sun's reported bound](https://oeis.org/A237721) · [Python verifier](check_square_root_square.py) · [Lean FRO and Mathlib Initiative, 21 November 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
