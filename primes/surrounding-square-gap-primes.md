# A111252 and the prime difference between surrounding squares

Let $H(x)$ count primes $p\le x$ for which $\lfloor\sqrt p\rfloor=k$ and $2k+1$ is prime. Then, unconditionally,
$$
                   H(x)\sim \frac{4x}{(\log x)^2}.
$$
In particular there are infinitely many such primes. The difference between the two surrounding squares is $(k+1)^2-k^2=2k+1$, so this proves precisely the infinitude requested in the Lean statement. For example, 29 lies strictly between 25 and 36, whose difference is 11. [OEIS A111252](https://oeis.org/A111252) · [Exact statement, PR 17274](https://github.com/lefttosolve2/open-math-agents/pull/17274/files)

**Infinitude.** Bazzanella's unconditional Theorem 1 says that, for every fixed relative tolerance and every $\varepsilon>0$, all but $O(X^{1/4+\varepsilon})$ of the complete square intervals below $X$ have the expected prime count. Among the $k$ between $K/2$ and $K$, the prime number theorem supplies $\gg K/\log K$ with $2k+1$ prime, by counting odd primes in $[K+1,2K+1]$. Set $X=(K+1)^2$ and $\varepsilon=1/16$. Only $O(K^{5/8})$ intervals can be exceptional, which leaves eligible intervals containing primes for every sufficiently large $K$. This proves the catalog target without an assumption on zeta zeros or a computation. [Bazzanella, *Primes between consecutive squares*, Theorem 1, 2000](https://iris.polito.it/retrieve/handle/11583/1397858/44330)

**Counting asymptotic.** Let $C(k)$ count the primes strictly between $k^2$ and $(k+1)^2$. The expected value in Bazzanella's theorem is asymptotic to $k/\log k$. More explicitly, the paper controls the increment of $\psi$ across the interval relative to $2k+1$. The contribution of higher prime powers is $O((\log k)^2)$, since for each exponent $j\ge2$ the interval $(k^2,(k+1)^2]$ contains at most one $j$-th power. Indeed the $j/2$-powers of successive positive integers are spaced by at least 1, and the square roots of numbers in the interval lie in $(k,k+1]$. There are $O(\log k)$ possible exponents, each contributing weight $O(\log k)$. Each prime in the interval has logarithm $2\log k+O(1/k)$.

It follows that for any $\delta>0$ there are $O_\delta(K^{5/8})$ exceptional $k\le K$ outside of which $C(k)$ differs from $k/\log k$ by at most a relative error $\delta$, upon absorbing finitely many small $k$. Each exceptional interval contains at most $2K+1$ integers, so its total contribution together with all other exceptional intervals is $O_\delta(K^{13/8})=o(K^2/\log^2 K)$. Their predicted counts satisfy the same estimate. Summing over $2k+1$ prime and letting $\delta\to0$ therefore yields
$$
 \sum_{\substack{2\le k\le K\\2k+1\ {\rm prime}}} C(k)
 \sim \sum_{\substack{2\le k\le K\\2k+1\ {\rm prime}}} \frac{k}{\log k}
 \sim \frac{K^2}{\log^2 K}.
$$
For the last step put $q=2k+1$, use $k/\log k\sim q/(2\log q)$, and apply the prime number theorem by partial summation to obtain $\sum_{q\le u,\ q\ {\rm prime}}q/\log q\sim u^2/(2\log^2u)$. Taking $K=\lfloor\sqrt x\rfloor$ introduces at most one partial interval of size $O(\sqrt x)$. Since $\log K\sim(\log x)/2$, the result follows.

**Relation to prior work.** Bazzanella's 2000 exceptional-set estimate predates the OEIS question and implies its infinitude immediately by the prime number theorem. The calculation above extracts the leading constant as well. This is a mathematical corollary of Bazzanella's theorem, with no separate Lean certificate. The available OEIS and catalog records list the infinitude conjecture and its formal statement. We have not established priority for the corollary. [Bazzanella, *Archiv der Mathematik* 75 (2000), 29–34](https://doi.org/10.1007/s000130050469) · [OEIS A111252](https://oeis.org/A111252)
