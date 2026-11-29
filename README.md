# Proofs on integer sequences

Mathematical proofs, counterexamples and reproducible checks released by [@taylorbereiter](https://github.com/taylorbereiter) with OpenAI Codex. The derivations, code and internal proof checks were AI-assisted. Each result identifies its source, verification method and known earlier work.

## A counterexample for the Duchon numbers

Peter Bala's October 24, 2024 conjecture on the OEIS record A060941 asserts a divisibility law for recursively transformed sequences of lattice-path counts. At the first recursive step, the conjecture predicts agreement between indices 1 and 7 modulo 343. Their values already differ modulo 7. An October 2026 paper identified this recursive case as open. [Original conjecture](https://oeis.org/A060941) · [Earlier paper](https://doi.org/10.5281/zenodo.23433600)

The two values are

$$
v(1)=2,\qquad v(7)=\frac{4\,425\,312\,797}{20}\equiv4\pmod7.
$$

The denominator 20 is invertible modulo 7. Lean 4.33.1 verified the two values from the defining power series and checked that the proposed universal statement fails. The format of the counterexample is indexed by the sequence author's conventions, with iterate $i=2$, prime $p=7$ and $n=k=1$. [Lean proof](lean/Duchon.lean)

The research was directed and released under the GitHub account above. The conjectures and theorems cited in the notes are credited to their authors. Publication here is a dated research record. Priority and external peer review are separate questions.

## Reproduce the formal check

In a Lake project with Lean 4.33.1 and Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`, run `lake env lean lean/Duchon.lean` from the repository root. The file prints the axioms of the six main declarations. Only Lean's standard `propext`, `Classical.choice` and `Quot.sound` were reported.
