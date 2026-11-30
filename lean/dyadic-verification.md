# Checking the dyadic threshold in Lean

`DyadicThreshold.lean` proves the exact arithmetic criterion for A215926. For every $n\ge2$ and every power $K=2^m\ge4$, it checks

$$
 K<a(n)\quad\Longleftrightarrow\quad\sigma(K)\sigma(n)<(\sigma(K)+1)n.
$$

Here $\sigma(K)=2K-1$, so this is the threshold $\sigma(n)/n<1+1/(2K-1)$. The proof imports the definition of $a(n)$ from Google's statement and uses Hao Li's arithmetic lemmas about the same set of deficient multipliers. The limit distribution and the asymptotic tail are proved in the accompanying mathematical note. [Pinned OEIS definition](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/215926.lean) · [Pinned arithmetic lemmas](https://github.com/Leo309/lean-open-problems/blob/b9574732725ecd12aad97a4024f856b78321504b/a215926/A215926.lean)

To reproduce, use Lean 4.33.1 and the formal-conjectures checkout at `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with its locked dependencies and Mathlib cache. Save the linked Hao Li source locally. Place `verify_dyadic.py` and `DyadicThreshold.lean` together. From the formal-conjectures checkout run the following command, substituting their actual paths.

```text
python /path/to/verify_dyadic.py /path/to/HaoLi-A215926.lean
```

The verifier checks the source digest, compiles the pinned OEIS module, and builds a temporary support module from the supplied upstream lemmas. It then elaborates `DyadicThreshold.lean` and prints the proof's axiom dependencies. The expected three names are `propext`, `Classical.choice`, and `Quot.sound`.
