import Std

namespace PrivatePartitionShift

-- The list is in weakly increasing order, with all entries at least 'floor'.
def AscFrom (floor : Nat) : List Nat → Prop
  | [] => True
  | a :: tail => floor ≤ a ∧ AscFrom a tail

-- Canonical partition notation: the full list consists of 'ones' copies of 1
-- followed by 'larger'. Its length is therefore ones + larger.length.
structure Balanced (n : Nat) where
  ones : Nat
  larger : List Nat
  sorted : AscFrom 2 larger
  twiceOnes : ones + ones = ones + larger.length
  weight : ones + larger.sum = n

-- The full partition is 3 :: rest, weakly increasing.
structure LeastThree (n : Nat) where
  rest : List Nat
  sorted : AscFrom 3 rest
  weight : 3 + rest.sum = n

theorem asc_succ (l : List Nat) (floor : Nat) (h : AscFrom floor l) :
    AscFrom (floor + 1) (l.map Nat.succ) := by
  induction l generalizing floor with
  | nil => trivial
  | cons a t ih =>
    exact ⟨Nat.succ_le_succ h.1, ih a h.2⟩

theorem pred_recovers (l : List Nat) (floor : Nat) (h : AscFrom (floor + 1) l) :
    AscFrom floor (l.map Nat.pred) ∧ (l.map Nat.pred).map Nat.succ = l := by
  induction l generalizing floor with
  | nil => exact ⟨True.intro, rfl⟩
  | cons a t ih =>
    obtain ⟨h₁, h₂⟩ := h
    cases a with
    | zero => omega
    | succ a =>
      obtain ⟨ht, he⟩ := ih a h₂
      refine ⟨⟨by simpa using h₁, ht⟩, ?_⟩
      simpa only [List.map_cons, Nat.pred_succ, List.cons.injEq, true_and] using he

theorem sum_succ (l : List Nat) : (l.map Nat.succ).sum = l.length + l.sum := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, ih]
    omega

def forward {n} (q : Balanced n) : LeastThree (n+3) where
  rest := q.larger.map Nat.succ
  sorted := asc_succ q.larger 2 q.sorted
  weight := by
    rw [sum_succ]
    have h := q.twiceOnes
    have hn := q.weight
    omega

def backward {n} (p : LeastThree (n+3)) : Balanced n where
  ones := p.rest.length
  larger := p.rest.map Nat.pred
  sorted := (pred_recovers p.rest 2 p.sorted).1
  twiceOnes := by simp
  weight := by
    have recover := (pred_recovers p.rest 2 p.sorted).2
    have h := sum_succ (p.rest.map Nat.pred)
    rw [recover, List.length_map] at h
    have hn := p.weight
    omega

theorem backward_forward {n} (p : Balanced n) : backward (forward p) = p := by
  cases p with
  | mk ones larger hsort heq hweight =>
    have ho : ones = larger.length := by omega
    subst ones
    simp [backward, forward, List.map_map, Function.comp_def]

theorem forward_backward {n} (p : LeastThree (n+3)) : forward (backward p) = p := by
  cases p with
  | mk rest hsort hweight =>
    have recover := (pred_recovers rest 2 hsort).2
    simp only [backward, forward, LeastThree.mk.injEq]
    exact recover

-- Counterexample n=2 to the conjectured shift by four.
theorem balanced_two_empty (p : Balanced 2) : False := by
  obtain ⟨ones, larger, hsort, heq, hweight⟩ := p
  cases larger with
  | nil =>
    simp only [List.length_nil, List.sum_nil, Nat.add_zero] at *
    omega
  | cons a t =>
    have ha := hsort.1
    simp only [List.length_cons, List.sum_cons] at *
    omega

def leastThreeSix : LeastThree 6 := ⟨[3], ⟨by decide, True.intro⟩, rfl⟩

theorem leastThreeSix_unique (p : LeastThree 6) : p = leastThreeSix := by
  obtain ⟨rest, hsort, hweight⟩ := p
  cases rest with
  | nil => contradiction
  | cons a t =>
    obtain ⟨ha, ht⟩ := hsort
    cases t with
    | nil =>
      simp only [List.sum_cons, List.sum_nil, Nat.add_zero] at hweight
      have ea : a = 3 := by omega
      subst a
      rfl
    | cons b t =>
      have hb := ht.1
      simp only [List.sum_cons] at hweight
      omega

theorem shift_four_counterexample : ¬ Nonempty (LeastThree (2+4) → Balanced 2) := by
  rintro ⟨map⟩
  exact balanced_two_empty (map leastThreeSix)

#print axioms backward_forward
#print axioms forward_backward
#print axioms leastThreeSix_unique
#print axioms shift_four_counterexample

end PrivatePartitionShift
