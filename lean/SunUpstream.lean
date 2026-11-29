import SunClassifier
import FormalConjectures.OEIS.«237720»

namespace PrivateSun

theorem upstream_count_eq (n : Nat) : OeisA237720.a n = primeCount n := rfl

theorem upstream_conjecture_1_finite (n : Nat) (hn : 5<n) (hbound : n<360000) :
    0<OeisA237720.a n :=
  (primeCount_finite n hbound).1.mp hn

theorem upstream_conjecture_2_finite (n : Nat) (hbound : n<360000) :
    OeisA237720.a n=1 ↔ n=6 ∨ n=23 ∨ n=24 ∨ (111≤n ∧ n≤120) :=
  (primeCount_finite n hbound).2

theorem upstream_conjecture_3_finite (n : Nat) (hn : 2<n) (hbound : n<360000) :
    ∃ p : Nat, p.Prime ∧ p<n ∧ (Nat.sqrt (n+p)).Prime :=
  primePlus_finite n hn hbound

#print axioms upstream_count_eq
#print axioms upstream_conjecture_1_finite
#print axioms upstream_conjecture_2_finite
#print axioms upstream_conjecture_3_finite

end PrivateSun
