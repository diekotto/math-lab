import Std

/-! Cuenta local de proofs/169.md en cinco bits. El camino usa los tres
primeros. Fuera de ellos bastan dos más para su entorno de radio dos. -/

namespace Hipercubo.Puentes

private def camino (l x : Nat) : Bool :=
  (List.range l).any fun i => x == 2^i - 1

/-- Signos canónicos multiplicados por (-1)^(i+1) en dirección i. -/
private def signo (x i : Nat) : Int :=
  (List.range i).foldl (fun s j => if x.testBit j then s else -s) (-1)

private def vecinos (x : Nat) (f : Nat → Int → Int) : Int :=
  (List.range 5).foldl (fun n i => n + f (x ^^^ (2^i)) (signo x i)) 0

def campo (l x : Nat) : Int :=
  if camino l x then 0 else
    vecinos x fun y m => if camino l y then m else 0

def fila (l x : Nat) : Bool :=
  let a := campo l x
  camino l x || (a.natAbs ≤ 1 &&
    (List.range 5).all (fun i =>
      0 ≤ a * signo x i * campo l (x ^^^ (2^i))) &&
    ([-1, 1] : List Int).all (fun s =>
      s == -a || 1 ≤ 2 + 2*s*a +
        vecinos x (fun y m => min 0 (-s*m*campo l y))))

theorem tabla : ([1, 2, 3, 4].all fun l => (List.range 32).all (fila l)) = true := by
  decide +kernel

/-- Cierre de la cota para las caras de catorce con g ≤ 8. -/
theorem catorce {g f k r w : Int} (coste : g = f-4-2*k) (cota : g ≤ 8)
    (fuera : 0 ≤ k) (resto : 0 ≤ r)
    (gruesa : f ≥ 12+4*k+2*r-14) (fina : f ≥ 12+4*k+r-w)
    (cero : r = 0 → w = 0) (pocos : 1 ≤ r → r ≤ 7 → w ≤ r-1) :
    g = 8 ∧ k = 0 ∧ r = 0 := by omega

#print axioms tabla
#print axioms catorce

end Hipercubo.Puentes
