import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.LucasLehmer

/-! An explicit positive case of OEIS A354072 and A354073 beyond the perfect
numbers represented in the 99-row reference table for A146542. -/

namespace PerfectPreimage1279

open ArithmeticFunction

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

private theorem sigma_mersenne_prime {p : ℕ} (hp : (mersenne p).Prime) :
    sigma 1 (mersenne p) = 2 ^ p := by
  have h := sigma_one_apply_prime_pow (i := 1) hp
  simp only [pow_one, Finset.sum_range_succ, Finset.sum_range_zero, zero_add, pow_zero] at h
  rw [h, mersenne]
  have hp' : 0 < (2:ℕ)^p := pow_pos (by decide) _
  omega

private theorem sigma_two_pow (n : ℕ) : sigma 1 (2 ^ n) = mersenne (n+1) := by
  rw [sigma_one_apply_prime_pow Nat.prime_two, mersenne]
  simpa using geom_sum_mul_of_one_le (by decide : 1 ≤ (2:ℕ)) (n+1)

private theorem insert_mersenne (p n : ℕ) (hp : (mersenne p).Prime)
    (hc : (mersenne p).Coprime n) : sigma 1 (mersenne p*n) = 2^p * sigma 1 n := by
  rw [isMultiplicative_sigma.map_mul_of_coprime hc, sigma_mersenne_prime hp]

def target : ℕ := mersenne 1279 * 2^1278

def witness : ℕ := mersenne 61 * (mersenne 89 * (mersenne 521 * (mersenne 607 * 2^1278)))

theorem witness_has_sum : sigma 1 witness = target := by
  unfold witness target
  repeat' rw [insert_mersenne _ _ (lucas_lehmer_sufficiency _ (by decide) (by norm_num)) (by decide +kernel)]
  rw [sigma_two_pow]
  decide +kernel

theorem target_perfect : target.Perfect := by
  apply (Nat.perfect_iff_sum_divisors_eq_two_mul (by decide +kernel : 0 < target)).mpr
  rw [← sigma_one_apply]
  unfold target
  rw [insert_mersenne _ _ (lucas_lehmer_sufficiency _ (by decide) (by norm_num)) (by decide +kernel), sigma_two_pow]
  decide +kernel

theorem positive_case : target.Perfect ∧ ∃ n : ℕ, 1 ≤ n ∧ sigma 1 n = target :=
  ⟨target_perfect, witness, by decide +kernel, witness_has_sum⟩

#print axioms positive_case

end PerfectPreimage1279
