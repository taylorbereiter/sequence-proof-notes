import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.Tactic

namespace PrivateLatticeGF

open PowerSeries

/-- The A005103 identity in the public statement fails for every possible
natural-valued count. Its coefficient at degree nine would be negative. -/
theorem no_natural_sequence (a : ℕ → ℕ) :
    ((1 : PowerSeries ℤ) - 2 * X + 2 * X ^ 3) *
      mk (fun n => (a n : ℤ)) ≠ 1 + X + 2 * X ^ 2 + 2 * X ^ 3 + 6 * X ^ 4 := by
  intro target
  let F := mk (fun n => (a n : ℤ))
  have h :
      F - (X^1*F + X^1*F) + (X^3*F + X^3*F) =
      1 + X^1 + (X^2 + X^2) + (X^3 + X^3) +
      (X^4 + X^4 + X^4 + X^4 + X^4 + X^4) := by
    calc
      _ = ((1 : PowerSeries ℤ) - 2 * X + 2 * X^3) * F := by ring
      _ = _ := target.trans (by ring)
  have atDegree (n : ℕ) := congrArg (coeff n) h
  simp only [map_sub, map_add, coeff_X_pow_mul', F, coeff_mk, coeff_X_pow,
    coeff_one] at atDegree
  have h0 := atDegree 0
  have h1 := atDegree 1
  have h2 := atDegree 2
  have h3 := atDegree 3
  have h4 := atDegree 4
  have h5 := atDegree 5
  have h6 := atDegree 6
  have h7 := atDegree 7
  have h8 := atDegree 8
  have h9 := atDegree 9
  norm_num at h0 h1 h2 h3 h4 h5 h6 h7 h8 h9
  omega

#print axioms no_natural_sequence

end PrivateLatticeGF
