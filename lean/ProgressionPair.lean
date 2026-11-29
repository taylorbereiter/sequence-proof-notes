import FormalConjecturesForMathlib.Combinatorics.AP.Basic

namespace PrivateProgressionPair

theorem pair_free_iff (s : Set ℕ) :
    s.IsAPOfLengthFree 2 ↔ s.Subsingleton := by
  constructor
  · intro h x hx y hy
    rcases lt_trichotomy x y with hlt | heq | hgt
    · have hsub : {x, y} ⊆ s := by
        intro z hz
        rcases hz with rfl | hz
        · exact hx
        · simpa only [Set.mem_singleton_iff.mp hz] using hy
      have hbad := h {x, y} hsub (Nat.isAPOfLength_pair hlt)
      norm_num at hbad
    · exact heq
    · have hsub : {y, x} ⊆ s := by
        intro z hz
        rcases hz with rfl | hz
        · exact hy
        · simpa only [Set.mem_singleton_iff.mp hz] using hx
      have hbad := h {y, x} hsub (Nat.isAPOfLength_pair hgt)
      norm_num at hbad
  · intro h t ht hap
    have hs : t.Subsingleton := fun _ hx _ hy => h (ht hx) (ht hy)
    have hcard := Set.encard_le_one_iff_subsingleton.mpr hs
    change ENat.card t ≤ 1 at hcard
    rw [hap.card] at hcard
    exact hcard

theorem maxCard_two {N : ℕ} (hN : 0 < N) :
    Set.IsAPOfLengthFree.maxCard 2 N = 1 := by
  unfold Set.IsAPOfLengthFree.maxCard
  apply IsGreatest.csSup_eq
  constructor
  · refine ⟨{1}, ?_, ?_, by simp⟩
    · simpa using (show 1 ≤ N by omega)
    · simpa only [Nat.cast_ofNat, Finset.coe_singleton, pair_free_iff] using
        (Set.subsingleton_singleton : ({1} : Set ℕ).Subsingleton)
  · rintro m ⟨s, _, hs, rfl⟩
    exact Finset.card_le_one_iff_subsingleton.mpr ((pair_free_iff _).mp hs)

#print axioms maxCard_two

end PrivateProgressionPair
