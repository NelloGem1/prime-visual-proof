
-- OMEGA PRIME VISUAL PROOF
-- Lean 4 - Mathlib independent

def isPrimeCheck (n : Nat) : Bool :=
  decide (n >= 2) &&
  (List.range n).all (fun k =>
    decide (k <= 1) ||
    decide (n % k != 0)
  )

-- Prime verification
theorem omega_prime_check :
    isPrimeCheck 7 = true := by
  decide

-- Composite verification
theorem omega_composite_check :
    isPrimeCheck 8 = false := by
  decide

-- Smallest prime
theorem omega_prime_check_2 :
    isPrimeCheck 2 = true := by
  decide

-- One is not prime
theorem omega_nonprime_check_1 :
    isPrimeCheck 1 = false := by
  decide

