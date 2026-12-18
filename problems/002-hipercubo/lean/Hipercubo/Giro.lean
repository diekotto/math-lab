import Std

/-! Cierre aritmético de proofs/giro-tres-coordenadas.md.
    Los grafos y la reducción a estas desigualdades se justifican en el texto. -/

namespace Hipercubo.Giro

/-- Doble de ρ en cada extremo. El factor 6 evita dividir en ℤ. -/
structure Extremo (p u w e r f : Int) : Prop where
  tamano : u ≤ p
  aislados : f ≤ 8
  arboles : 6*r ≤ max 96 (max (2*p+70) (3*p+54))
  exterior : r ≤ 2*f+p-u
  pares : 2*(e-w-(p-f)) ≤ w*(w-1)
  pares' : 2*(2*(e-w)-3*(p-f)) ≤ w*(w-1)

/-- Las dos cuentas de pares son simétricas al intercambiar partes. -/
structure Datos (m p q u w e r s f g : Int) : Prop where
  noNeg : 0 ≤ u ∧ 0 ≤ w
  cortes : p+q ≤ 23+u-w
  grados : e ≤ 5*w
  ladoU : 2*(2*e-3*u) ≤ w*(w-1)
  ladoW : 2*(2*e-3*w) ≤ u*(u-1)
  izq : Extremo p u w e r f
  der : Extremo q u w e s g
  suma : 2*m ≤ 2*(1488+p+q-u-3*w+e)+r+s

private theorem cola {u w e : Int} (hu : 0 ≤ u) (suma : u+w ≤ 23)
    (hw : 8 ≤ w) (a : 2*(2*e-3*u) ≤ w*(w-1))
    (b : 2*(2*e-3*w) ≤ u*(u-1)) : e-4*w ≤ 4 := by
  by_cases h : w ≥ 12
  · have c := Int.mul_le_mul_of_nonneg_left (show u-1 ≤ 10 by omega) hu
    omega
  · have casos : w = 8 ∨ w = 9 ∨ w = 10 ∨ w = 11 := by omega
    rcases casos with rfl | rfl | rfl | rfl <;> omega

/-- Ninguna solución de las desigualdades enteras puede alcanzar 1533. -/
theorem cota {m p q u w e r s f g : Int}
    (h : Datos m p q u w e r s f g) : m ≤ 1532 := by
  rcases h with ⟨⟨hu,hw⟩, h1, h2, h3, h4, ⟨_,_,_,_,_,_⟩, ⟨_,_,_,_,_,_⟩, h5⟩
  by_cases h : 8 ≤ w
  · have := cola hu (by omega) h h3 h4
    omega
  by_cases h : w ≤ 3
  · omega
  have casos : w = 4 ∨ w = 5 ∨ w = 6 ∨ w = 7 := by omega
  rcases casos with rfl | rfl | rfl | rfl <;> omega

#print axioms cota

end Hipercubo.Giro
