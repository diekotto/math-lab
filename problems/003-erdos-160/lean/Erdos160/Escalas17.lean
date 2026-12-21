module

public import Erdos160.Bloques

@[expose] public section
namespace Erdos160.Escalas17
set_option autoImplicit false

abbrev Restringida := Bloques.Acotada 16 4

/-- Exclusiones que se comprueban fuera de Lean. -/
def Cortes : Prop :=
  ¬Restringida 74 1 ∧ ¬Restringida 71 2 ∧ ¬Restringida 73 3 ∧ ¬Restringida 79 4

theorem alcanzadas : Restringida 73 1 ∧ Restringida 70 2 ∧ Restringida 72 3 :=
  ⟨Bloques.ejemplo 16 4 73 1 43 120013454033626515361146552123044306506462235311251132355204460630643041
    [1,2,3,5] (by decide +kernel),
   Bloques.ejemplo 16 4 70 2 38 102134003425236615014502523613414336146052245461601320266356151020542
    [1,2,5,6] (by decide +kernel),
   Bloques.ejemplo 16 4 72 3 10 1213450342353662165541105320540306642661552124324510306164125206033215
    [1,3,5,6] (by decide +kernel)⟩

theorem limites (hc : Cortes) {n d : Nat} (hd : d ≤ 3) :
    Restringida n d ↔ 16*d < n ∧ ((d=1 ∧ n≤73) ∨ (d=2 ∧ n≤70) ∨ (d=3 ∧ n≤72)) := by
  obtain ⟨h1,h2,h3,_⟩ := hc
  constructor
  · intro h
    obtain ⟨a,_,_,ha,hp,hb,_⟩ := id h
    refine ⟨by omega,?_⟩
    rcases (by omega : d=1 ∨ d=2 ∨ d=3) with rfl | rfl | rfl
    · have : n<74 := Nat.lt_of_not_ge fun t => h1 (Bloques.recortar h (by decide) t)
      omega
    · have : n<71 := Nat.lt_of_not_ge fun t => h2 (Bloques.recortar h (by decide) t)
      omega
    · have : n<73 := Nat.lt_of_not_ge fun t => h3 (Bloques.recortar h (by decide) t)
      omega
  · rintro ⟨hm,h⟩
    obtain ⟨a,b,c⟩ := alcanzadas
    rcases h with ⟨rfl,t⟩ | ⟨rfl,t⟩ | ⟨rfl,t⟩
    · exact Bloques.recortar a hm t
    · exact Bloques.recortar b hm t
    · exact Bloques.recortar c hm t

theorem cinco (hc : Cortes) {n : Nat} (h : 79 ≤ n) (hu : n ≤ 80) (d : Nat) :
    ¬ Restringida n d := by
  intro t
  have hd : d ≤ 4 := by obtain ⟨_,_,_,_,_,_,_⟩ := t; omega
  by_cases e : d=4
  · subst d
    exact hc.2.2.2 (Bloques.recortar t (by decide) h)
  have := (limites hc (by omega)).mp t
  omega

#print axioms alcanzadas
#print axioms limites
#print axioms cinco
end Erdos160.Escalas17
