import SunFinite
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Nat

namespace PrivateSun

set_option maxRecDepth 16000
set_option maxHeartbeats 1600000


-- The prime count uses the exact summand and interval in the pinned source.
def primeCount (n : Nat) : Nat :=
  ∑ p ∈ Finset.Icc 1 ((n+1)/2), if p.Prime ∧ (Nat.sqrt (n-p)).Prime then 1 else 0

def squareCount (n : Nat) : Nat :=
  ((Finset.Icc 1 n).filter (fun p => p.Prime ∧ (Nat.sqrt (n-p)).sqrt^2=Nat.sqrt (n-p))).card

theorem square_membership (n p : Nat) :
    p ∈ (Finset.Icc 1 n).filter (fun u => u.Prime ∧ (Nat.sqrt (n-u)).sqrt^2=Nat.sqrt (n-u))
      ↔ p.Prime ∧ p≤n ∧ ∃ m : Nat, Nat.sqrt (n-p)=m^2 := by
  constructor
  · intro h
    obtain ⟨hp, hprime,hs⟩ := Finset.mem_filter.mp h
    obtain ⟨m,hm⟩ := (Nat.exists_mul_self' _).mpr hs
    exact ⟨hprime,(Finset.mem_Icc.mp hp).2,m,hm.symm⟩
  · rintro ⟨hp,hbound,m,hm⟩
    exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hp.pos,hbound⟩,hp,
      (Nat.exists_mul_self' _).mp ⟨m,hm.symm⟩⟩

private theorem two_le {t : Finset Nat} {p r : Nat}
    (hp : p∈t) (hr : r∈t) (h : p≠r) : 2≤t.card := by
  calc
    2 = ({p,r} : Finset Nat).card := (Finset.card_pair h).symm
    _ ≤ t.card := Finset.card_le_card (by simpa only [Finset.insert_subset_iff,
      Finset.singleton_subset_iff] using And.intro hp hr)

theorem primeCount_ge_two {n} (h : Witnessed .primeMinus n) : 2≤primeCount n := by
  rcases h with ⟨p,r,hp,hr,hd⟩
  have mem {x} (hx : Good .primeMinus n x) :
      x ∈ (Finset.Icc 1 ((n+1)/2)).filter (fun u => u.Prime ∧ (Nat.sqrt (n-u)).Prime) := by
    obtain ⟨hprime,hb,hs⟩ := hx
    have hpos := hprime.pos
    exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hpos,by omega⟩,hprime,hs⟩
  simpa only [primeCount,Finset.sum_boole,Nat.cast_id] using
    two_le (mem hp) (mem hr) (hd.resolve_left (by decide))

theorem squareCount_ge_two {n} (h : Witnessed .squareMinus n) : 2≤squareCount n := by
  rcases h with ⟨p,r,hp,hr,hd⟩
  have mem {x} (hx : Good .squareMinus n x) :
      x ∈ (Finset.Icc 1 n).filter (fun u => u.Prime ∧
        (Nat.sqrt (n-u)).sqrt^2=Nat.sqrt (n-u)) := by
    obtain ⟨hprime,hb,m,hm⟩ := hx
    exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hprime.pos,hb⟩,
      hprime,(Nat.exists_mul_self' _).mp ⟨m,hm.symm⟩⟩
  exact two_le (mem hp) (mem hr) (hd.resolve_left (by decide))

def primeExceptions (n : Nat) : Prop := n=6 ∨ n=23 ∨ n=24 ∨ (111≤n ∧ n≤120)
instance (n : Nat) : Decidable (primeExceptions n) := by unfold primeExceptions; infer_instance

def squareExceptions (n : Nat) : Prop := n=2 ∨ (9≤n ∧ n≤12) ∨ (15≤n ∧ n≤17)
instance (n : Nat) : Decidable (squareExceptions n) := by unfold squareExceptions; infer_instance

theorem primeCount_small : ∀ n : Fin 121, (5<n.val ↔ 0<primeCount n.val) ∧
    (primeCount n.val=1 ↔ primeExceptions n.val) := by decide +kernel

theorem squareCount_small : ∀ n : Fin 18, (1<n.val ↔ 0<squareCount n.val) ∧
    (squareCount n.val=1 ↔ squareExceptions n.val) := by decide +kernel


theorem primeCount_finite (n : Nat) (hn : n<360000) :
    (5<n ↔ 0<primeCount n) ∧ (primeCount n=1 ↔ primeExceptions n) := by
  by_cases h : n<121
  · exact primeCount_small ⟨n,h⟩
  · have hw := primeCount_ge_two (primeMinus_cover n (by omega) (by omega))
    unfold primeExceptions
    omega

theorem primePlus_finite (n : Nat) (h : 2<n) (hn : n<360000) :
    ∃ p : Nat, p.Prime ∧ p<n ∧ (Nat.sqrt (n+p)).Prime := by
  obtain ⟨p,_,hp,_,_⟩ := primePlus_cover n (by omega) (by omega)
  exact ⟨p,hp⟩

theorem squareCount_finite (n : Nat) (hn : n<21028) :
    (1<n ↔ 0<squareCount n) ∧ (squareCount n=1 ↔ squareExceptions n) := by
  by_cases h : n<18
  · exact squareCount_small ⟨n,h⟩
  · have hw := squareCount_ge_two (squareMinus_cover n (by omega) (by omega))
    unfold squareExceptions
    omega

#print axioms primeCount_finite
#print axioms primePlus_finite
#print axioms squareCount_finite

end PrivateSun
