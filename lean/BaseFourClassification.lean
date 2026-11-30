import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.List.Permutation
import Mathlib.Data.Nat.Digits.Defs
import Mathlib.Tactic.Basic
import Mathlib.Data.Nat.Digits.Lemmas
import Mathlib.Tactic.FinCases

/-!
# Permutable primes in base four

An integer has the property when all rearrangements of its ordinary base-four
digits represent primes. The final theorem classifies all natural numbers with
this property, including the one-digit primes.

The three sections establish the one-exception arithmetic, certify the short
digit multisets, and pass from digit words to the classification theorem.
-/

namespace BaseFourOneException

private def rep : ℕ → ℕ
  | 0 => 0
  | n + 1 => 4 * rep n + 1

private lemma rep_identity (n : ℕ) : 3 * rep n + 1 = 4 ^ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [pow_succ]
    change 3 * (4 * rep n + 1) + 1 = 4 ^ n * 4
    omega

private lemma rep_eq (n : ℕ) : (4 ^ n - 1) / 3 = rep n := by
  have := rep_identity n
  omega

private lemma square_two_power (n : ℕ) : 2 ^ n * 2 ^ n = (4 : ℕ) ^ n := by
  simpa using (mul_pow (2 : ℕ) 2 n).symm

private lemma rep_large (n : ℕ) (hn : 4 ≤ n) : 85 ≤ rep n := by
  have h : 4 ^ 4 ≤ (4 : ℕ) ^ n := Nat.pow_le_pow_right (by decide) hn
  norm_num at h
  have := rep_identity n
  omega

private lemma triple_composite (n a b : ℕ) (ha : 3 < a) (hb : 3 < b)
    (he : 3 * n = a * b) : ¬ Nat.Prime n := by
  intro hp
  have hdiv : n ∣ a * b := he ▸ dvd_mul_left n 3
  rcases hp.dvd_mul.mp hdiv with h | h
  · have hle := Nat.le_of_dvd (by omega : 0 < a) h
    have hgt := Nat.mul_lt_mul_of_pos_left hb (by omega : 0 < a)
    nlinarith
  · have hle := Nat.le_of_dvd (by omega : 0 < b) h
    have hgt := Nat.mul_lt_mul_of_pos_right ha (by omega : 0 < b)
    nlinarith

theorem repunit_composite (L : ℕ) (hL : 4 ≤ L) : ¬Nat.Prime ((4^L-1)/3) := by
  rw [rep_eq]
  have h : 2^4 ≤ (2 : ℕ)^L := Nat.pow_le_pow_right (by decide) hL
  norm_num at h
  have hsub : (2 : ℕ)^L - 1 + 1 = 2^L := by omega
  have h1 := rep_identity L
  have h2 := square_two_power L
  apply triple_composite _ (2^L-1) (2^L+1) (by omega) (by omega)
  nlinarith only [hsub, h1, h2, congrArg (fun v : ℕ => v * 2^L) hsub]

theorem all_threes_composite (L : ℕ) (hL : 4 ≤ L) : ¬Nat.Prime (4^L-1) := by
  have h := rep_identity L
  have h' := rep_large L hL
  rw [show 4^L-1 = 3 * rep L by omega]
  exact Nat.not_prime_mul (by decide) (by omega)

theorem reject_threes (L : ℕ) (hL : 4 ≤ L) :
    ∃ i < L, ¬Nat.Prime (4^L-1-2*4^i) := by
  refine ⟨1, by omega, ?_⟩
  have h : 2^4 ≤ (2 : ℕ)^L := Nat.pow_le_pow_right (by decide) hL
  norm_num at h
  have h4 : 4^4 ≤ (4 : ℕ)^L := Nat.pow_le_pow_right (by decide) hL
  norm_num at h4
  have hsub : (2 : ℕ)^L - 3 + 3 = 2^L := by omega
  have hleft : 4^L-1-2*4^1 + 9 = (4 : ℕ)^L := by norm_num; omega
  have h2 := square_two_power L
  have he : 4^L-1-2*4^1 = (2^L-3)*(2^L+3) := by
    nlinarith only [hleft, hsub, h2, congrArg (fun v : ℕ => v * 2^L) hsub]
  rw [he]
  exact Nat.not_prime_mul (by omega) (by omega)

private lemma rep_add_three (n : ℕ) : rep (n+3) = 64 * rep n + 21 := by
  simp [rep]
  ring

private lemma rep_add_six (n : ℕ) : rep (n+6) = 4096 * rep n + 1365 := by
  simp [rep]
  ring

private lemma mod_three (t : ℕ) : rep (3*t+1) % 3 = 1 := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [show 3*(t+1)+1 = (3*t+1)+3 by omega, rep_add_three]
    omega

private lemma mod_seven (t : ℕ) : rep (3*t+2) % 7 = 5 := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [show 3*(t+1)+2 = (3*t+2)+3 by omega, rep_add_three]
    omega

private lemma mod_thirteen (t : ℕ) : rep (6*t+3) % 13 = 8 := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [show 6*(t+1)+3 = (6*t+3)+6 by omega, rep_add_six]
    omega

private lemma by_factor (p n : ℕ) (hp : 1 < p) (hn : p < n) (hd : p ∣ n) :
    ¬Nat.Prime n := by
  intro h
  rcases (Nat.dvd_prime h).mp hd with h | h <;> omega

private lemma even_case (s : ℕ) (hs : 0 < s) :
    ¬Nat.Prime (rep (2*s+2) + 2*4^s) := by
  have hx : 4^1 ≤ (4 : ℕ)^s := Nat.pow_le_pow_right (by decide) hs
  norm_num at hx
  have hpow : (4 : ℕ)^(2*s+2) = 16*(4^s)*(4^s) := by
    rw [show 2*s+2 = s+s+2 by omega, pow_add, pow_add]
    ring
  have hsub : 8*(4 : ℕ)^s-1+1 = 8*4^s := by omega
  have hid := rep_identity (2*s+2)
  apply triple_composite _ (8*4^s-1) (2*4^s+1) (by omega) (by omega)
  nlinarith only [hid, hpow, hsub, congrArg (fun v : ℕ => v * 4^s) hsub]

theorem reject_ones (L : ℕ) (hL : 4 ≤ L) :
    ∃ i < L, ¬Nat.Prime (((4^L-1)/3)+2*4^i) := by
  rw [rep_eq]
  have hbig := rep_large L hL
  by_cases hEven : L % 2 = 0
  · let s := (L-2)/2
    have heq : L = 2*s+2 := by dsimp [s]; omega
    refine ⟨s, by omega, ?_⟩
    rw [heq]
    apply even_case
    omega
  · by_cases h₁ : L % 3 = 1
    · have heq : L = 3*(L/3)+1 := by omega
      have hh := mod_three (L/3)
      rw [← heq] at hh
      refine ⟨0, by omega, by_factor 3 _ (by decide) (by simp; omega) ?_⟩
      simp only [pow_zero, mul_one]
      omega
    · by_cases h₂ : L % 3 = 2
      · have heq : L = 3*(L/3)+2 := by omega
        have hh := mod_seven (L/3)
        rw [← heq] at hh
        refine ⟨0, by omega, by_factor 7 _ (by decide) (by simp; omega) ?_⟩
        simp only [pow_zero, mul_one]
        omega
      · have heq : L = 6*(L/6)+3 := by omega
        have hh := mod_thirteen (L/6)
        rw [← heq] at hh
        refine ⟨4, by omega, by_factor 13 _ (by decide) (by omega) ?_⟩
        norm_num
        omega

end BaseFourOneException

/-! Small digit multisets for base-four permutable primes. -/

namespace BaseFourShort

/-- For each width from 2 to 12 and each number of threes, a mask of the
positions of the threes and a proper divisor of the resulting numeral.
The zero-divisor entries denote the three surviving multisets. -/
private def table : List (List (ℕ × ℕ)) := [
  [(0,0), (0,0), (3,3)],
  [(0,3), (0,0), (5,5), (7,3)],
  [(0,5), (1,3), (3,5), (13,13), (15,3)],
  [(0,11), (1,7), (3,3), (22,19), (15,7), (31,3)],
  [(0,3), (4,11), (3,5), (7,3), (15,5), (31,23), (63,3)],
  [(0,43), (1,3), (5,5), (11,11), (15,3), (47,7), (95,5), (127,3)],
  [(0,5), (1,7), (3,3), (7,43), (15,5), (31,3), (63,5), (127,7), (255,3)],
  [(0,3), (2,31), (3,281), (7,3), (15,29), (31,83), (63,3), (127,197), (383,5), (511,3)],
  [(0,5), (1,3), (3,5), (19,17), (15,3), (31,11), (63,5), (127,3), (255,5), (895,13), (1023,3)],
  [(0,23), (1,7), (3,3), (7,101), (15,7), (31,3), (63,251), (127,7), (255,3), (511,71), (1023,7), (2047,3)],
  [(0,3), (2,1427), (3,5), (7,3), (15,5), (31,19), (63,3), (127,1039), (255,5), (511,3), (1023,5), (2047,47), (4095,3)]
]

private def entry (a b : ℕ) : ℕ × ℕ :=
  ((table[a+b-2]?).getD [])[b]?.getD (0,0)

private def word (a b : ℕ) : List ℕ :=
  (List.range (a+b)).map fun i => if (entry a b).1.testBit i then 3 else 1

private def survives (a b : ℕ) : Prop :=
  (a=2 ∧ b=0) ∨ (a=1 ∧ b=1) ∨ (a=2 ∧ b=1)

private instance (a b : ℕ) : Decidable (survives a b) := by
  unfold survives
  infer_instance

set_option maxRecDepth 100000 in
set_option maxHeartbeats 3000000 in
private theorem checked : ∀ a b : Fin 13,
    2 ≤ a.val+b.val → a.val+b.val ≤ 12 → ¬ survives a.val b.val →
    (word a b).Perm (List.replicate a.val 1 ++ List.replicate b.val 3) ∧
    (entry a b).2 ∣ Nat.ofDigits 4 (word a b) ∧
    2 ≤ (entry a b).2 ∧ (entry a b).2 < Nat.ofDigits 4 (word a b) := by
  decide +kernel

/-- The only possible counts of ones and threes at widths two through twelve. -/
theorem short_vectors {a b : ℕ} (lower : 2 ≤ a+b) (upper : a+b ≤ 12)
    (permPrime : ∀ w : List ℕ, w.Perm (List.replicate a 1 ++ List.replicate b 3) →
      Nat.Prime (Nat.ofDigits 4 w)) :
    (a=2 ∧ b=0) ∨ (a=1 ∧ b=1) ∨ (a=2 ∧ b=1) := by
  by_contra h
  obtain ⟨hp, hd, hle, hlt⟩ := checked ⟨a, by omega⟩ ⟨b, by omega⟩ lower upper h
  exact Nat.not_prime_of_dvd_of_lt hd hle hlt (permPrime _ hp)

end BaseFourShort

namespace BaseFourPermutable

def word (a b : ℕ) := List.replicate a 1 ++ List.replicate b 3

def Permutable (n : ℕ) : Prop :=
  ∀ w : List ℕ, w.Perm (Nat.digits 4 n) → Nat.Prime (Nat.ofDigits 4 w)

def Good (a b : ℕ) : Prop :=
  ∀ w : List ℕ, w.Perm (word a b) → Nat.Prime (Nat.ofDigits 4 w)

private theorem perm_join (a b c d : ℕ) :
    (word a b ++ word c d).Perm (word (a+c) (b+d)) := by
  apply List.perm_iff_count.2
  intro z
  simp only [word, List.count_append, List.count_replicate]
  split <;> split <;> omega

/-- A low-order block can be joined to any fixed prefix if its words cover every
possible additive residue of the prefix. Each block value exceeds the divisor. -/
private theorem reject_block {a b p : ℕ} (hp : Nat.Prime p)
    (m : ∀ r : Fin p, ∃ w : List ℕ, w.Perm (word a b) ∧
      p < Nat.ofDigits 4 w ∧ (Nat.ofDigits 4 w + r.val) % p = 0)
    (c d : ℕ) : ¬ Good (a+c) (b+d) := by
  intro hg
  let z := 4^(a+b) * Nat.ofDigits 4 (word c d)
  obtain ⟨w,hw,hle,hr⟩ := m ⟨z%p, Nat.mod_lt _ hp.pos⟩
  have h := hg (w ++ word c d) ((hw.append_right _).trans (perm_join a b c d))
  rw [Nat.ofDigits_append] at h
  have hlen : w.length = a+b := hw.length_eq.trans (by simp [word])
  rw [hlen] at h
  change Nat.Prime (Nat.ofDigits 4 w + z) at h
  have hd : p ∣ Nat.ofDigits 4 w + z := by
    rw [Nat.dvd_iff_mod_eq_zero, Nat.add_mod]
    simpa [Nat.add_mod] using hr
  have heq := (Nat.dvd_prime h).1 hd
  rcases heq with h1 | h2
  · exact hp.ne_one h1
  · omega


/- In each of the following three tables, row r lists the digits from least
to most significant. The numeral in row r is congruent to -r modulo p.
One can regenerate the rows by enumerating the arrangements of the indicated
digit counts in any order and retaining the first witness for each residue.
The kernel checks the multiset, lower bound, and congruence for every row. -/
private theorem block_4_4 :
    ∀ r : Fin 5, ∃ w : List ℕ, w.Perm (word 4 4) ∧
      5 < Nat.ofDigits 4 w ∧ (Nat.ofDigits 4 w + r.val) % 5 = 0 := by
  intro r
  let table : List (List ℕ) := [[3, 3, 3, 3, 1, 1, 1, 1],
    [3, 3, 3, 1, 3, 1, 1, 1],
    [3, 1, 3, 1, 3, 1, 3, 1],
    [1, 3, 1, 3, 1, 3, 1, 3],
    [3, 3, 1, 3, 1, 3, 1, 1]]
  refine ⟨table[r.val]!, ?_⟩
  fin_cases r <;> decide +kernel

private theorem block_10_2 :
    ∀ r : Fin 13, ∃ w : List ℕ, w.Perm (word 10 2) ∧
      13 < Nat.ofDigits 4 w ∧ (Nat.ofDigits 4 w + r.val) % 13 = 0 := by
  intro r
  let table : List (List ℕ) := [[3, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1],
    [1, 1, 3, 1, 3, 1, 1, 1, 1, 1, 1, 1],
    [3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [3, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1],
    [3, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [3, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1],
    [1, 3, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 3, 1, 3, 1, 1, 1, 1, 1, 1],
    [3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1],
    [1, 3, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1],
    [1, 3, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1],
    [1, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
  refine ⟨table[r.val]!, ?_⟩
  fin_cases r <;> decide +kernel

private theorem block_2_10 :
    ∀ r : Fin 13, ∃ w : List ℕ, w.Perm (word 2 10) ∧
      13 < Nat.ofDigits 4 w ∧ (Nat.ofDigits 4 w + r.val) % 13 = 0 := by
  intro r
  let table : List (List ℕ) := [[3, 3, 3, 3, 3, 3, 3, 3, 1, 3, 3, 1],
    [3, 3, 3, 3, 3, 3, 3, 1, 1, 3, 3, 3],
    [3, 3, 3, 3, 3, 3, 3, 1, 3, 3, 3, 1],
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 1, 3],
    [3, 3, 3, 3, 3, 3, 3, 3, 1, 1, 3, 3],
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 3, 1],
    [3, 3, 3, 3, 3, 3, 3, 1, 3, 1, 3, 3],
    [3, 3, 3, 3, 3, 3, 1, 3, 3, 3, 1, 3],
    [3, 3, 3, 3, 3, 3, 1, 3, 1, 3, 3, 3],
    [3, 3, 3, 3, 3, 3, 1, 3, 3, 3, 3, 1],
    [3, 3, 3, 3, 3, 3, 1, 1, 3, 3, 3, 3],
    [3, 3, 3, 3, 3, 3, 3, 3, 1, 3, 1, 3],
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 1]]
  refine ⟨table[r.val]!, ?_⟩
  fin_cases r <;> decide +kernel

/-- At width at least thirteen, two occurrences of each digit force one
of the three forbidden low-order blocks. -/
private theorem sparse {a b : ℕ} (hL : 13 ≤ a+b) (h : Good a b) : a ≤ 1 ∨ b ≤ 1 := by
  by_contra! hs
  have block (u v p : ℕ) (hu : u ≤ a) (hv : v ≤ b) (hp : p.Prime)
      (hh : ∀ r : Fin p, ∃ w : List ℕ, w.Perm (word u v) ∧
        p < Nat.ofDigits 4 w ∧ (Nat.ofDigits 4 w + r.val) % p = 0) : False := by
    apply reject_block hp hh (a-u) (b-v)
    simpa [Nat.add_sub_of_le hu, Nat.add_sub_of_le hv] using h
  by_cases hb : b ≤ 3
  · exact block 10 2 13 (by omega) (by omega) (by decide) block_10_2
  by_cases ha : a ≤ 3
  · exact block 2 10 13 (by omega) (by omega) (by decide) block_2_10
  exact block 4 4 5 (by omega) (by omega) (by decide) block_4_4

private theorem mem_le_value {w : List ℕ} {d : ℕ} (hd : d ∈ w) : d ≤ Nat.ofDigits 4 w := by
  induction w with
  | nil => simp at hd
  | cons x w ih =>
    rw [Nat.ofDigits_cons]
    rcases List.mem_cons.mp hd with rfl|hm
    · omega
    · have := ih hm; omega

private theorem alphabet {n : ℕ} (hn : 3 < n) (h : Permutable n) :
    ∀ d ∈ Nat.digits 4 n, d = 1 ∨ d = 3 := by
  have hp : Nat.Prime n := by simpa only [Nat.ofDigits_digits] using h _ (.refl _)
  have hne : n ≠ 2 := by omega
  have hodd := hp.odd_of_ne_two hne
  rcases hD : Nat.digits 4 n with _ | ⟨e,t⟩
  · simp
  have hv := Nat.ofDigits_digits 4 n
  rw [hD, Nat.ofDigits_cons] at hv
  intro d hd
  have hbase := Nat.digits_lt_base (by decide : 1<4) (hD ▸ hd : d ∈ Nat.digits 4 n)
  by_contra! hbad
  have he : e ≠ d := by obtain ⟨k,hk⟩ := hodd; omega
  have hepos : 0 < e := by obtain ⟨k,hk⟩ := hodd; omega
  have hpw := List.perm_cons_erase hd
  have hnew := h (d :: (e::t).erase d) (hpw.symm.trans (hD ▸ List.Perm.refl _))
  rw [Nat.ofDigits_cons] at hnew
  have he_mem : e ∈ (e::t).erase d := by simp [he]
  have hh := mem_le_value he_mem
  have hd2 : 2 ∣ d + 4 * Nat.ofDigits 4 ((e::t).erase d) := by omega
  rcases (Nat.dvd_prime hnew).1 hd2 with h1 | h2 <;> omega

private theorem word_shape {w : List ℕ} (h : ∀ d ∈ w, d=1 ∨ d=3) :
    w.Perm (word (w.count 1) (w.count 3)) := by
  apply List.perm_iff_count.2
  intro z
  by_cases h1 : z=1
  · subst z; simp [word, List.count_replicate]
  by_cases h3 : z=3
  · subst z; simp [word, List.count_replicate]
  have hz : z ∉ w := fun hm => (h z hm).elim h1 h3
  simpa [word,List.count_replicate,Ne.symm h1,Ne.symm h3] using List.count_eq_zero.mpr hz

private theorem rep_value (m d : ℕ) :
    3 * Nat.ofDigits 4 (List.replicate m d) + d = d * 4^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [List.replicate_succ,Nat.ofDigits_cons,pow_succ]
    nlinarith [ih]

private def exceptionWord (a c L i : ℕ) :=
  List.replicate i a ++ c :: List.replicate (L-1-i) a

private theorem exception_eq (a c L i : ℕ) (hi : i < L) :
    3 * Nat.ofDigits 4 (exceptionWord a c L i) + a + 3*a*4^i =
      a*4^L + 3*c*4^i := by
  let j := L-1-i
  have he : L=i+(j+1) := by dsimp [j]; omega
  have hr := rep_value i a
  have hs := rep_value j a
  have hmul := congrArg (fun z : ℕ => 4*4^i*z) hs
  change 3 * Nat.ofDigits 4 (List.replicate i a ++ c :: List.replicate j a) + a + 3*a*4^i = _
  rw [Nat.ofDigits_append,List.length_replicate,Nat.ofDigits_cons]
  conv_rhs => rw [he,pow_add,pow_succ]
  nlinarith [hr,hmul]

private theorem exception_perm (L i : ℕ) (hi : i<L) :
    (exceptionWord 1 3 L i).Perm (word (L-1) 1) ∧
    (exceptionWord 3 1 L i).Perm (word 1 (L-1)) := by
  constructor <;> apply List.perm_iff_count.2 <;> intro z
  all_goals
    by_cases h1 : z=1
    · subst z; simp [exceptionWord,word,List.count_replicate] <;> omega
    by_cases h3 : z=3
    · subst z; simp [exceptionWord,word,List.count_replicate] <;> omega
    simp [exceptionWord,word,List.count_replicate,Ne.symm h1,Ne.symm h3]

end BaseFourPermutable


namespace BaseFourPermutable

private theorem no_long {a b : ℕ} (hL : 13 ≤ a+b) (hg : Good a b) : False := by
  rcases sparse hL hg with ha | hb
  · by_cases hz : a=0
    · subst a
      have h := hg _ (.refl (word 0 b))
      have hr := rep_value b 3
      have he : Nat.ofDigits 4 (word 0 b) = 4^b-1 := by simp [word]; omega
      rw [he] at h
      exact BaseFourOneException.all_threes_composite b (by omega) h
    · have ha' : a=1 := by omega
      subst a
      obtain ⟨i,hi,hn⟩ := BaseFourOneException.reject_threes (b+1) (by omega)
      have hw := (exception_perm (b+1) i hi).2
      have hp := hg _ (by simpa using hw)
      have he := exception_eq 3 1 (b+1) i hi
      have heq : Nat.ofDigits 4 (exceptionWord 3 1 (b+1) i) = 4^(b+1)-1-2*4^i := by omega
      exact hn (heq ▸ hp)
  · by_cases hz : b=0
    · subst b
      have hp := hg _ (.refl (word a 0))
      have he := rep_value a 1
      have heq : Nat.ofDigits 4 (word a 0) = (4^a-1)/3 := by simp [word]; omega
      exact BaseFourOneException.repunit_composite a (by omega) (heq ▸ hp)
    · have hb' : b=1 := by omega
      subst b
      obtain ⟨i,hi,hn⟩ := BaseFourOneException.reject_ones (a+1) (by omega)
      have hw := (exception_perm (a+1) i hi).1
      have hp := hg _ (by simpa using hw)
      have he := exception_eq 1 3 (a+1) i hi
      have heq : Nat.ofDigits 4 (exceptionWord 1 3 (a+1) i) = (4^(a+1)-1)/3+2*4^i := by omega
      exact hn (heq ▸ hp)

private theorem classify_small (n : ℕ) (h : n < 64) :
    Permutable n ↔ n ∈ ([2,3,5,7,13,23,29,53] : List ℕ) := by
  have k : ∀ i : Fin 64, (∀ w ∈ (Nat.digits 4 i.val).permutations', Nat.Prime (Nat.ofDigits 4 w))
      ↔ i.val ∈ ([2,3,5,7,13,23,29,53] : List ℕ) := by decide +kernel
  simpa only [Permutable, List.mem_permutations'] using k ⟨n,h⟩

/-- Complete classification using the ordinary base-four expansion of every natural number. -/
theorem classify (n : ℕ) : Permutable n ↔ n ∈ ([2,3,5,7,13,23,29,53] : List ℕ) := by
  by_cases hs : n<64
  · exact classify_small n hs
  have notmem : n ∉ ([2,3,5,7,13,23,29,53] : List ℕ) := by simp; omega
  refine ⟨fun hp => ?_, fun hm => (notmem hm).elim⟩
  have hw := word_shape (alphabet (by omega) hp)
  let a := (Nat.digits 4 n).count 1
  let b := (Nat.digits 4 n).count 3
  have hg : Good a b := fun w h => hp w (h.trans hw.symm)
  have hl : 4 ≤ a+b := by
    have h4 := (Nat.lt_digits_length_iff (k:=3) (by decide : 1<4) n).2 (by omega)
    have e := hw.length_eq
    change _ = (word a b).length at e
    simp [word] at e
    omega
  by_cases hlong : 13≤a+b
  · exact (no_long hlong hg).elim
  · have := BaseFourShort.short_vectors (a:=a) (b:=b) (by omega) (by omega) hg
    omega

end BaseFourPermutable

#print axioms BaseFourPermutable.classify
