import HaoA215926Support

/-!
# Exact dyadic thresholds for the least deficient multiplier

The local support module imports the pinned `FormalConjectures.OEIS.«215926»`
definition of `a` and checks Hao Li's divisor-sum and admissibility lemmas.
See `verify_dyadic.py` for the exact dependency revision and build procedure.
The new theorem below treats every threshold `2^m ≥ 4` and every input `n ≥ 2`.
-/

namespace OeisA215926

/-- A deficient multiplier greater than `2 ^ m` is needed exactly below the
abundancy threshold `2 * 2 ^ m / (2 * 2 ^ m - 1)`. All products are natural
numbers, so the criterion can be used without rational division. -/
theorem dyadic_threshold {m n : ℕ} (hm : 4 ≤ 2 ^ m) (hn : 2 ≤ n) :
    2 ^ m < a n ↔ S (2 ^ m) * S n < (S (2 ^ m) + 1) * n := by
  have hn0 : 0 < n := by omega
  have hK : S (2 ^ m) + 1 = 2 * 2 ^ m := by rw [S_two_pow, pow_succ]; omega
  constructor
  · intro h
    rcases Nat.even_or_odd n with he | ho
    · have h3 := a_le (three_mem hn0 he)
      omega
    · by_contra! hb
      have hle := a_le ((two_pow_mem_iff m hn0 ho).2 hb)
      omega
  · intro h
    have exists_multiplier : (T n).Nonempty := by
      rcases Nat.even_or_odd n with he | ho
      · exact ⟨3, three_mem hn0 he⟩
      · have h3 : 3 ≤ n := by obtain ⟨v, hv⟩ := ho; omega
        exact ⟨_, two_pow_log_mem h3 ho⟩
    obtain ⟨hdef, _, hprod⟩ := (mem_iff n (a n)).1 (a_mem exists_multiplier)
    have hs := S_mul_le (a n) n
    have hpos : S (a n) + 1 ≤ 2 * a n := by omega
    have hprod' := Nat.mul_le_mul_right (S n) hpos
    obtain ⟨r, hr⟩ : ∃ r : ℕ, S n = n + r :=
      ⟨_, (S_eq n).trans (Nat.add_comm _ _)⟩
    rw [hr] at hprod' hs h
    have ha : n + r ≤ (2 * a n) * r := by nlinarith
    have hb : (2 * 2 ^ m) * r < n + r := by nlinarith [congrArg (· * r) hK]
    by_contra! hle
    have hc := Nat.mul_le_mul_right (2 * r) hle
    nlinarith

#print axioms dyadic_threshold

end OeisA215926
