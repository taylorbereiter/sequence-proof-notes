import Mathlib.Data.Nat.Factors
import Mathlib.Data.List.Range

namespace BalazardLogConcavity

/-- Count positive integers at most x having exactly k prime factors with multiplicity. -/
def rankCount (x k : ℕ) : ℕ :=
  (((List.range x).map Nat.succ).filter (fun n => n.primeFactorsList.length == k)).length

theorem counts_sixteen :
    rankCount 16 2 = 6 ∧ rankCount 16 3 = 2 ∧ rankCount 16 4 = 1 := by
  decide +kernel

theorem fails_at_sixteen : rankCount 16 3 ^ 2 < rankCount 16 2 * rankCount 16 4 := by
  decide +kernel

end BalazardLogConcavity

#print axioms BalazardLogConcavity.fails_at_sixteen
