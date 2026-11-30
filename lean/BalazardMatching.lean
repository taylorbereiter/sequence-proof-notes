import Mathlib.Data.Nat.Factorization.Defs
import Mathlib.Data.Fin.Pigeonhole
import Mathlib.Data.Nat.Log
import Mathlib.Tactic

namespace BalazardMatching

/-- The kth level of the positive integers through x, counting prime factors with multiplicity. -/
def Level (x k : ℕ) := {n : ℕ // 0 < n ∧ n ≤ x ∧ n.primeFactorsList.length = k}

/-- Balazard's downward divisor injection, from rank k+1 to rank k. -/
def HasMatching (x k : ℕ) : Prop :=
  ∃ f : Level x (k+1) → Level x k, Function.Injective f ∧ ∀ n, (f n).val ∣ n.val

private theorem monomial_rank (a b : ℕ) :
    ((2:ℕ)^a * 3^b).primeFactorsList.length = a+b := by
  have h := (Nat.perm_primeFactorsList_mul (a:=(2:ℕ)^a) (b:=(3:ℕ)^b)
    (by positivity) (by positivity)).length_eq
  simpa [Nat.prime_two.primeFactorsList_pow, Nat.prime_three.primeFactorsList_pow] using h

private theorem monomial_twos (a b : ℕ) : (((2:ℕ)^a * 3^b).factorization) 2 = a := by
  rw [Nat.factorization_mul (by positivity) (by positivity), Nat.prime_two.factorization_pow,
    Nat.prime_three.factorization_pow]
  simp

private theorem unavailable (x k : ℕ) (hx : 3^(k+1) ≤ x) : ¬ HasMatching x k := by
  rintro ⟨f, hf, hdvd⟩
  let u (i : Fin (k+2)) : Level x (k+1) :=
    ⟨2^i.val * 3^(k+1-i.val), by positivity, by
       calc
         (2:ℕ)^i.val * 3^(k+1-i.val) ≤ 3^i.val * 3^(k+1-i.val) := by gcongr; decide
         _ = 3^(k+1) := by rw [← pow_add]; congr 1; omega
         _ ≤ x := hx,
     by rw [monomial_rank]; omega⟩
  have hu : Function.Injective u := by
    intro i j h
    have h' := congrArg (fun n : Level x (k+1) => n.val.factorization 2) h
    change (((2:ℕ)^i.val * 3^(k+1-i.val)).factorization 2) =
      (((2:ℕ)^j.val * 3^(k+1-j.val)).factorization 2) at h'
    rw [monomial_twos, monomial_twos] at h'
    exact Fin.ext h'
  have shape (i : Fin (k+2)) :
      ∃ a : Fin (k+1), (f (u i)).val = 2^a.val * 3^(k-a.val) := by
    obtain ⟨z,w,hz,hw,heq⟩ := exists_dvd_and_dvd_of_dvd_mul (hdvd (u i))
    obtain ⟨a,ha,rfl⟩ := Nat.dvd_prime_pow Nat.prime_two |>.mp hz
    obtain ⟨b,hb,rfl⟩ := Nat.dvd_prime_pow Nat.prime_three |>.mp hw
    have hr := (f (u i)).property.2.2
    rw [heq, monomial_rank] at hr
    exact ⟨⟨a, by omega⟩, by simpa [show k-a=b by omega] using heq⟩
  choose g hg using shape
  have hinj : Function.Injective g := by
    intro i j h
    apply hu (hf (Subtype.ext ?_))
    rw [hg i, hg j, h]
  have := Fin.le_of_injective g hinj
  omega

private theorem list_lower (L : List ℕ) (h : ∀ p ∈ L, 3 ≤ p) :
    3^L.length ≤ L.prod := by
  induction L with
  | nil => simp
  | cons p L ih =>
    simp only [List.length_cons, List.prod_cons, pow_succ]
    rw [Nat.mul_comm]
    exact Nat.mul_le_mul (h p (by simp)) (ih (fun q hq => h q (by simp [hq])))

private theorem available (x k : ℕ) (hx : x < 3^(k+1)) : HasMatching x k := by
  have even' (n : Level x (k+1)) : 2 ∣ n.val := by
    by_contra h
    have lower := list_lower n.val.primeFactorsList (fun p hp => by
      have h₁ := (Nat.prime_of_mem_primeFactorsList hp).two_le
      have h₂ : p ≠ 2 := by
        intro heq
        exact h (heq ▸ Nat.dvd_of_mem_primeFactorsList hp)
      omega)
    rw [n.property.2.2, Nat.prod_primeFactorsList n.property.1.ne'] at lower
    exact (Nat.not_lt_of_ge (lower.trans n.property.2.1)) hx
  have twice (n : Level x (k+1)) : 2*(n.val/2) = n.val := Nat.mul_div_cancel' (even' n)
  let f (n : Level x (k+1)) : Level x k :=
    ⟨n.val/2, by have := twice n; have := n.property.1; omega,
      (Nat.div_le_self _ _).trans n.property.2.1, by
        have hn : n.val/2 ≠ 0 := by have := twice n; have := n.property.1; omega
        have h := (Nat.perm_primeFactorsList_mul (a:=2) (b:=n.val/2) (by decide) hn).length_eq
        rw [twice n, n.property.2.2, Nat.primeFactorsList_prime Nat.prime_two,
          List.length_append] at h
        simp only [List.length_cons, List.length_nil] at h
        omega⟩
  refine ⟨f, ?_, ?_⟩
  · intro i j h
    have heq := congrArg Subtype.val h
    change i.val/2 = j.val/2 at heq
    exact Subtype.ext <| by rw [← twice i, ← twice j, heq]
  · intro n
    exact ⟨2, by change n.val = (n.val/2)*2; rw [mul_comm, twice]⟩

/-- At every positive rank, the cutoff at which a downward divisor matching fails is exact. -/
theorem matching_iff (x k : ℕ) : HasMatching x k ↔ x < 3^(k+1) :=
  ⟨fun h => by_contra fun h' => unavailable x k (by omega) h, available x k⟩

/-- The least positive source rank at which a divisor matching exists. -/
theorem least_matching_rank (x : ℕ) (hx : x ≠ 0) :
    IsLeast {r : ℕ | ∃ k, r = k+1 ∧ HasMatching x k} (Nat.log 3 x + 1) := by
  constructor
  · exact ⟨Nat.log 3 x, rfl, (matching_iff _ _).2 (Nat.lt_pow_succ_log_self (by decide) x)⟩
  · rintro r ⟨k,rfl,h⟩
    have h' := (Nat.log_lt_iff_lt_pow (by decide : 1 < 3) hx).2 ((matching_iff _ _).1 h)
    omega

end BalazardMatching

#print axioms BalazardMatching.matching_iff
#print axioms BalazardMatching.least_matching_rank
