module

public import Erdos160.Controles

@[expose] public section
namespace Erdos160

def otra : List Nat :=
  [5, 5, 6, 2, 2, 4, 1, 0, 4, 2, 1, 2, 3, 3, 0, 4, 1, 5, 4, 5, 0, 6, 0, 2,
   3, 3, 6, 1, 3, 3, 5, 2, 5, 1, 6, 5, 4, 4, 2, 5, 2, 0, 5, 4, 0, 0, 6, 1,
   2, 6, 2, 0, 1, 3, 6, 3, 1, 6, 1, 5, 4, 4, 0, 1, 3, 4, 2, 6, 4, 0, 5, 6,
   1, 5, 3, 0, 2, 2, 5]

/-- Una selección de progresiones, identificadas por comienzo y salto. -/
def Admite (P : Nat → Nat → Prop) : Prop :=
  ∃ c : Nat → Nat, (∀ i, 1 ≤ i → i ≤ 79 → c i < 7) ∧
    ∀ a d, 1 ≤ a → 1 ≤ d → a + 3*d ≤ 79 → P a d →
      3 ≤ [c a, c (a+d), c (a+2*d), c (a+3*d)].eraseDups.length

theorem otraExacta :
    (∀ i, 1 ≤ i → i ≤ 79 → pintar otra i < 7) ∧
    ∀ a d, 1 ≤ a → 1 ≤ d → a + 3*d ≤ 79 →
      ([pintar otra a, pintar otra (a+d), pintar otra (a+2*d),
        pintar otra (a+3*d)].eraseDups.length < 3 ↔ a = 53 ∧ d = 2) := by
  have verificada : Prueba 79 7 otra (53,2) := by decide +kernel
  obtain ⟨hc, hp⟩ := desdeListaSalvo verificada
  refine ⟨hc, ?_⟩
  intro a d ha hd had
  constructor
  · intro hm
    exact Prod.mk.inj ((hp a d ha hd had).resolve_right (Nat.not_le.mpr hm))
  · rintro ⟨rfl, rfl⟩
    decide +kernel

theorem necesaria {P : Nat → Nat → Prop} (h : ¬ Admite P)
    {a d : Nat} (w : List Nat) (hw : Prueba 79 7 w (a,d)) : P a d := by
  obtain ⟨hc, hp⟩ := desdeListaSalvo hw
  apply Classical.byContradiction
  intro falta
  apply h
  refine ⟨pintar w, hc, ?_⟩
  intro i j hi hj hij hpij
  rcases hp i j hi hj hij with heq | h3
  · obtain ⟨rfl,rfl⟩ := Prod.mk.inj heq
    exact (falta hpij).elim
  · exact h3

theorem cuatroNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 :=
  ⟨necesaria h casi (by decide +kernel),
   necesaria h casi.reverse (by decide +kernel),
   necesaria h otra (by decide +kernel),
   necesaria h otra.reverse (by decide +kernel)⟩

def consecutiva : List Nat :=
  [6, 3, 2, 4, 5, 5, 6, 3, 2, 1, 4, 0, 1, 5, 5, 3, 4, 2, 5, 2, 3, 1, 0, 0,
   6, 2, 1, 0, 3, 6, 0, 6, 4, 4, 3, 5, 5, 1, 4, 5, 5, 6, 1, 2, 2, 3, 1, 3,
   0, 6, 6, 4, 0, 4, 2, 0, 6, 3, 2, 3, 5, 1, 5, 5, 6, 1, 4, 2, 1, 2, 0, 4,
   1, 0, 5, 3, 3, 1, 0]

theorem consecutivaExacta :
    Prueba 79 7 consecutiva (61,1) ∧
    [pintar consecutiva 61, pintar consecutiva 62, pintar consecutiva 63,
      pintar consecutiva 64].eraseDups.length = 2 := by decide +kernel

theorem seisNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 := by
  obtain ⟨a,b,c,d⟩ := cuatroNecesarias h
  exact ⟨a,b,c,d, necesaria h consecutiva consecutivaExacta.1,
    necesaria h consecutiva.reverse (by decide +kernel)⟩

def desplazada : List Nat :=
  [3, 3, 0, 2, 2, 5, 4, 3, 5, 4, 4, 3, 1, 0, 1, 6, 0, 0, 3, 2, 0, 2, 6, 6,
   3, 1, 2, 1, 6, 2, 6, 4, 5, 4, 4, 1, 5, 5, 3, 0, 0, 5, 3, 4, 2, 0, 0, 4,
   1, 6, 2, 6, 5, 3, 2, 5, 6, 4, 4, 3, 1, 3, 0, 1, 6, 0, 0, 2, 4, 2, 5, 6,
   0, 3, 4, 1, 2, 5, 2]

def invertida : List Nat :=
  [4, 2, 1, 6, 1, 0, 6, 4, 4, 0, 5, 6, 3, 5, 0, 3, 0, 4, 5, 4, 3, 2, 2, 6,
   1, 2, 2, 5, 0, 1, 1, 5, 2, 4, 6, 3, 6, 1, 1, 4, 3, 3, 5, 0, 4, 0, 5, 5,
   0, 3, 2, 3, 4, 6, 6, 0, 2, 2, 4, 1, 1, 6, 5, 4, 3, 1, 6, 1, 3, 2, 2, 5,
   0, 6, 5, 5, 1, 0, 3]

theorem diezNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 := by
  obtain ⟨a,b,c,d,e,f⟩ := seisNecesarias h
  exact ⟨a,b,c,d,e,f, necesaria h desplazada (by decide +kernel),
    necesaria h desplazada.reverse (by decide +kernel),
    necesaria h invertida (by decide +kernel),
    necesaria h invertida.reverse (by decide +kernel)⟩

def salto18 : List Nat :=
  [4, 2, 0, 5, 1, 2, 5, 1, 5, 3, 4, 3, 6, 6, 2, 5, 3, 6, 4, 3, 0, 1, 0, 6,
   6, 4, 2, 1, 0, 1, 2, 5, 5, 0, 1, 2, 5, 5, 3, 2, 3, 4, 2, 1, 4, 4, 3, 0,
   3, 6, 6, 4, 5, 0, 6, 5, 1, 6, 1, 5, 2, 2, 4, 3, 2, 3, 1, 6, 4, 0, 0, 5,
   3, 2, 0, 3, 5, 4, 4]

theorem doceNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 := by
  obtain ⟨a,b,c,d,e,f,g,i,j,k⟩ := diezNecesarias h
  exact ⟨a,b,c,d,e,f,g,i,j,k, necesaria h salto18 (by decide +kernel),
    necesaria h salto18.reverse (by decide +kernel)⟩

def salto17 : List Nat :=
  [4, 6, 2, 5, 0, 6, 6, 4, 2, 1, 3, 3, 6, 2, 0, 5, 5, 3, 0, 3, 6, 6, 4, 1,
   4, 5, 1, 4, 5, 0, 0, 2, 5, 6, 3, 1, 3, 2, 1, 3, 6, 3, 2, 6, 6, 0, 1, 0,
   2, 4, 4, 5, 1, 4, 4, 0, 2, 5, 2, 3, 3, 1, 5, 1, 0, 5, 3, 6, 6, 2, 0, 3,
   1, 2, 4, 1, 5, 6, 0]

theorem catorceNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 := by
  obtain ⟨a,b,c,d,e,f,g,i,j,k,l,m⟩ := doceNecesarias h
  exact ⟨a,b,c,d,e,f,g,i,j,k,l,m, necesaria h salto17 (by decide +kernel),
    necesaria h salto17.reverse (by decide +kernel)⟩

def salto7 : List Nat :=
  [5, 5, 2, 6, 1, 6, 4, 2, 2, 3, 5, 4, 3, 6, 5, 0, 1, 4, 1, 6, 6, 3, 2, 0,
   0, 3, 4, 1, 3, 1, 0, 4, 4, 5, 2, 0, 5, 5, 2, 1, 6, 6, 4, 2, 6, 2, 3, 1,
   0, 3, 3, 5, 1, 1, 0, 2, 5, 2, 1, 5, 1, 4, 6, 4, 0, 3, 2, 0, 2, 6, 6, 0,
   1, 4, 5, 6, 0, 3, 5]

theorem dieciseisNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 ∧ P 40 7 ∧ P 19 7 := by
  obtain ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o⟩ := catorceNecesarias h
  exact ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o, necesaria h salto7 (by decide +kernel),
    necesaria h salto7.reverse (by decide +kernel)⟩

#print axioms otraExacta
#print axioms necesaria
#print axioms cuatroNecesarias
#print axioms consecutivaExacta
#print axioms seisNecesarias
#print axioms diezNecesarias
#print axioms doceNecesarias
#print axioms catorceNecesarias
#print axioms dieciseisNecesarias

end Erdos160
