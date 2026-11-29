import Std

namespace TensorCone

/-- Constant and linear coefficient in the quotient by t². -/
abbrev Jet := Int × Int

def mul (p q : Jet) : Jet := (p.1*q.1, p.1*q.2 + p.2*q.1)

/-- The product t(t-1)⋯(t-k) modulo t². -/
def falling : Nat → Jet
  | 0 => (0,1)
  | k+1 => mul (falling k) (-(k+1 : Int),1)

def signedFactorial : Nat → Int
  | 0 => 1
  | k+1 => signedFactorial k * (-(k+1 : Int))

theorem falling_formula (k : Nat) : falling k = (0,signedFactorial k) := by
  induction k with
  | zero => rfl
  | succ k ih => simp [falling, mul, signedFactorial, ih]

theorem linear_nonzero (k : Nat) : signedFactorial k ≠ 0 := by
  induction k with
  | zero => decide
  | succ k ih => exact Int.mul_ne_zero ih (by omega)

theorem separates (k : Nat) : (falling k).1 = 0 ∧ falling k ≠ (0,0) := by
  rw [falling_formula]
  exact ⟨rfl, fun h => linear_nonzero k (congrArg Prod.snd h)⟩

#print axioms separates
end TensorCone
