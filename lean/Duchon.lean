import Mathlib.RingTheory.PowerSeries.Exp
import Mathlib.RingTheory.PowerSeries.Substitution
import Mathlib.Data.Nat.Choose.Basic

namespace PrivateDuchon

open PowerSeries

-- The finite binomial formula printed on the A060941 record.
def paths (n : Nat) : ℚ :=
  ∑ i ∈ Finset.range (n+1), ((5*n+1).choose (n-i) : ℚ) *
    ((5*n+2*i).choose i : ℚ) / (5*n+i+1 : Nat)

-- The coefficient at zero is zero, since the OEIS exponent begins at k=1.
def logTerm (n : Nat) : ℚ := if n=0 then 0 else paths n / n

noncomputable def logSeries : PowerSeries ℚ := PowerSeries.mk logTerm

noncomputable def v (n : Nat) : ℚ :=
  coeff n (((PowerSeries.exp ℚ).subst logSeries)^n)

-- Cauchy multiplication computes a coefficient of a finite power.
def powerCoeff (f : Nat → ℚ) : Nat → Nat → ℚ
  | 0,n => if n=0 then 1 else 0
  | j+1,n => ∑ i ∈ Finset.range (n+1), powerCoeff f j i * f (n-i)

private theorem coeff_power (f : Nat → ℚ) (j n : Nat) :
    coeff n ((PowerSeries.mk f)^j) = powerCoeff f j n := by
  induction j generalizing n with
  | zero => simp [powerCoeff,PowerSeries.coeff_one]
  | succ j ih =>
    simp only [pow_succ,PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,
      PowerSeries.coeff_mk,ih,powerCoeff]

private theorem logSeries_zero : logSeries.constantCoeff = 0 := by
  rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply]
  simp [logSeries,logTerm]

def finiteValue (f : Nat → ℚ) (n : Nat) : ℚ :=
  ∑ j ∈ Finset.range (n+1), (n:ℚ)^j * (1 / (Nat.factorial j : ℚ)) * powerCoeff f j n

theorem actual_coeff_eq (n : Nat) : v n = finiteValue logTerm n := by
  have h := PowerSeries.HasSubst.of_constantCoeff_zero' logSeries_zero
  rw [v, ← PowerSeries.subst_pow h,PowerSeries.exp_pow_eq_rescale_exp,PowerSeries.coeff_subst' h]
  let terms := fun j : Nat => coeff j (PowerSeries.rescale (n:ℚ) (PowerSeries.exp ℚ)) •
    coeff n (logSeries^j)
  have sub : Function.support terms ⊆ ↑(Finset.range (n+1)) := by
    intro j hj
    by_contra hmem
    have hjn : n<j := by simpa using hmem
    have hz : coeff n (logSeries^j)=0 := PowerSeries.coeff_of_lt_order _
      ((show (n : ENat)<(j : ENat) by exact_mod_cast hjn).trans_le
        (PowerSeries.le_order_pow_of_constantCoeff_eq_zero j logSeries_zero))
    exact hj (by simp [terms,hz])
  change (∑ᶠ j, terms j) = _
  rw [finsum_eq_sum_of_support_subset _ sub]
  simp only [terms,PowerSeries.coeff_rescale,PowerSeries.coeff_exp,Algebra.algebraMap_self,
    RingHom.id_apply,smul_eq_mul,logSeries,coeff_power,finiteValue]

-- Replace the same binomial values by Mathlib's equivalent descending-factorial formula.
private def fastPaths (n : Nat) : ℚ :=
  ∑ i ∈ Finset.range (n+1), (((5*n+1).descFactorial (n-i) / (n-i).factorial : Nat) : ℚ) *
    (((5*n+2*i).descFactorial i / i.factorial : Nat) : ℚ) / (5*n+i+1 : Nat)

private def fastLog (n : Nat) : ℚ := if n=0 then 0 else fastPaths n / n

private theorem logTerm_fast : logTerm = fastLog := by
  funext n
  simp only [logTerm,fastLog,paths,fastPaths,Nat.choose_eq_descFactorial_div_factorial]

set_option maxRecDepth 16000
set_option maxHeartbeats 1600000

theorem v_one : v 1 = 2 := by
  rw [actual_coeff_eq,logTerm_fast]
  decide +kernel

theorem v_seven : v 7 = 4425312797/20 := by
  rw [actual_coeff_eq,logTerm_fast]
  decide +kernel

-- The nonzero residue of the numerator disproves the tower already modulo 7.
theorem fails_mod_seven : ¬ (7 : Int) ∣ (v 7 - v 1).num := by
  rw [v_seven,v_one]
  decide +kernel

theorem denominator_is_unit : ¬ 7 ∣ (v 7 - v 1).den := by
  rw [v_seven,v_one]
  decide +kernel

-- For reduced rational differences with denominator prime to p, divisibility of the
-- numerator is exactly the p-adic congruence. This is the requested tower at i=2.
def recursiveTower : Prop :=
  ∀ p n k : Nat, p.Prime → 7≤p → 0<n → 0<k →
    ((p^(3*k) : Nat) : Int) ∣ (v (n*p^k) - v (n*p^(k-1))).num

theorem recursiveTower_false : ¬ recursiveTower := by
  intro h
  have hw := h 7 1 1 (by decide) (by decide) (by decide) (by decide)
  change (343:Int) ∣ (v 7 - v 1).num at hw
  exact fails_mod_seven (dvd_trans (by decide : (7:Int) ∣ (343:Int)) hw)

#print axioms actual_coeff_eq
#print axioms v_one
#print axioms v_seven
#print axioms fails_mod_seven
#print axioms denominator_is_unit
#print axioms recursiveTower_false

end PrivateDuchon
