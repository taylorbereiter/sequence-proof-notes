import OMAStatements.S_oeis_a323653

/-!
For a number `m` with prime power abundancy `σ(m)/m = p^b`, this gives
an exact membership test for A323653 using the multiplicity of `p` in `m`.
-/

namespace A323653PrimePower

open ArithmeticFunction OMA.S_oeis_a323653

private theorem pow_minus_one_dvd {p : ℕ} (hp : p.Prime) (u v : ℕ) :
    (p ^ u - 1) ∣ (p ^ v - 1) ↔ u ∣ v := by
  rw [Nat.dvd_iff_mod_eq_zero, Nat.pow_sub_one_mod_pow_sub_one, Nat.dvd_iff_mod_eq_zero]
  constructor
  · intro h
    by_contra hne
    have hlt : 1 < p ^ (v % u) := one_lt_pow₀ hp.one_lt hne
    omega
  · intro h
    simp [h]

/-- If `m = p^a r` with `p` coprime to `r`, and `σ(m) = p^b m`, then `m`
and `σ(m)` are both multiperfect exactly when `a+1` divides `b`. -/
theorem isTerm_iff {m p a b r : ℕ} (hp : p.Prime) (hr : 0 < r)
    (hc : p.Coprime r) (hm : m = p ^ a * r) (hab : sig m = p ^ b * m) :
    IsTerm m ↔ a + 1 ∣ b := by
  have hmpos : 0 < m := hm ▸ Nat.mul_pos (pow_pos hp.pos _) hr
  have hmul : Multiperfect m := ⟨hmpos, hab ▸ dvd_mul_left _ _⟩
  have hσpos : 0 < sig m := sigma_pos 1 m hmpos.ne'
  have hσr : 0 < sigma 1 r := sigma_pos 1 r hr.ne'
  have fac (j : ℕ) : sig (p ^ j * r) = (∑ i ∈ Finset.range (j+1), p ^ i) * sigma 1 r := by
    unfold sig
    rw [isMultiplicative_sigma.map_mul_of_coprime (hc.pow_left j), sigma_one_apply_prime_pow hp]
  have hb : sig m = p ^ (b+a) * r := by rw [hab, hm, pow_add, Nat.mul_assoc]
  have denom : sig m = (∑ i ∈ Finset.range (a+1), p ^ i) * sigma 1 r := hm ▸ fac a
  have numer : sig (sig m) = (∑ i ∈ Finset.range (b+a+1), p ^ i) * sigma 1 r := by rw [hb, fac]
  change (Multiperfect m ∧ 0 < sig m ∧ sig m ∣ sig (sig m)) ↔ _
  simp only [hmul, hσpos, true_and]
  rw [numer, denom, Nat.mul_dvd_mul_iff_right hσr]
  have hd : 0 < p - 1 := by have := hp.one_lt; omega
  rw [← Nat.mul_dvd_mul_iff_right hd, geom_sum_mul_of_one_le hp.one_lt.le,
      geom_sum_mul_of_one_le hp.one_lt.le, pow_minus_one_dvd hp]
  rw [Nat.add_assoc]
  simp

#print axioms isTerm_iff

/-- An intrinsic form using Mathlib's prime factorization. -/
theorem isTerm_iff_factorization {m p b : ℕ} (hm : 0 < m) (hp : p.Prime)
    (hab : sig m = p ^ b * m) : IsTerm m ↔ m.factorization p + 1 ∣ b :=
  isTerm_iff hp (Nat.ordCompl_pos p hm.ne') (Nat.coprime_ordCompl hp hm.ne')
    (Nat.ordProj_mul_ordCompl_eq_self m p).symm hab

/-- For prime abundancy the coprimality clause of Karttunen's conjecture holds. -/
theorem prime_abundancy {m p : ℕ} (hm : 0 < m) (hp : p.Prime)
    (hab : sig m = p * m) : IsTerm m ↔ p.Coprime m := by
  rw [isTerm_iff_factorization hm hp (b := 1) (by simpa using hab),
      Nat.dvd_one, hp.coprime_iff_not_dvd]
  have h : m.factorization p = 0 ↔ ¬p ∣ m := by
    simp [Nat.factorization_eq_zero_iff, hp, hm.ne']
  omega

#print axioms isTerm_iff_factorization
#print axioms prime_abundancy

end A323653PrimePower
