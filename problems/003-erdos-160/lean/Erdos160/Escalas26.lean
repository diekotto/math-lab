module

public import Erdos160.Bloques

@[expose] public section
namespace Erdos160.Escalas26
set_option autoImplicit false

abbrev Restringida := Bloques.Acotada 25 5

/-- Exclusiones que se comprueban fuera de Lean. -/
def Cortes : Prop :=
  ¬Restringida 67 1 ∧ ¬Restringida 67 2 ∧ ¬Restringida 76 3

theorem alcanzadas : Restringida 66 1 ∧ Restringida 66 2 :=
  ⟨Bloques.ejemplo 25 5 66 1 38 10213234552064041132613606434522032315564146605061145400151655326
    [0,1,4,5,6] (by decide +kernel),
   Bloques.ejemplo 25 5 66 2 13 10232400534462362611353152425466026641040115350416625125263244603
    [1,2,4,5,6] (by decide +kernel)⟩

theorem limites (hc : Cortes) {n d : Nat} (hd : d ≤ 3) :
    Restringida n d ↔ 1 ≤ d ∧ 25*d < n ∧ n ≤ 66 := by
  obtain ⟨h1,h2,h3⟩ := hc
  constructor
  · intro h
    obtain ⟨_,_,_,_,hp,_,_⟩ := id h
    refine ⟨hp,by omega,?_⟩
    rcases (by omega : d=1 ∨ d=2 ∨ d=3) with rfl | rfl | rfl
    · exact Nat.le_of_not_gt fun t => h1 (Bloques.recortar h (by decide) t)
    · exact Nat.le_of_not_gt fun t => h2 (Bloques.recortar h (by decide) t)
    · exact False.elim (h3 (Bloques.recortar h (by decide) (by omega)))
  · rintro ⟨hp,hm,hu⟩
    rcases (by omega : d=1 ∨ d=2) with rfl | rfl
    · exact Bloques.recortar alcanzadas.1 hm hu
    · exact Bloques.recortar alcanzadas.2 hm hu

theorem seis (hc : Cortes) {n : Nat} (h : 67 ≤ n) (hu : n ≤ 100) (d : Nat) :
    ¬ Restringida n d := by
  intro t
  have hd : d ≤ 3 := by obtain ⟨_,_,_,_,_,_,_⟩ := t; omega
  have := (limites hc hd).mp t
  omega

#print axioms alcanzadas
#print axioms limites
#print axioms seis
end Erdos160.Escalas26
