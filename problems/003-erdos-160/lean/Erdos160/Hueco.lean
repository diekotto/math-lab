module

public import Erdos160.Seis
public import Erdos160.SinUnPunto

@[expose] public section
namespace Erdos160.Hueco
open Seis

/-- El valor en t se ignora. Las distancias siguen siendo las del intervalo. -/
def Admite (n k t : Nat) (c : Nat → Nat) : Prop :=
  (∀ i, 1 ≤ i → i ≤ n → i ≠ t → c i < k) ∧
  ∀ a d, 1 ≤ a → 1 ≤ d → a+3*d ≤ n →
    a ≠ t → a+d ≠ t → a+2*d ≠ t → a+3*d ≠ t →
    3 ≤ [c a, c (a+d), c (a+2*d), c (a+3*d)].eraseDups.length

/-- El cálculo externo impide terminar un tramo con 35 posiciones a la
izquierda y 17 a la derecha del hueco en un intervalo de m posiciones. -/
def Cota (m : Nat) : Prop :=
  ∀ t, 36 ≤ t → t+17 ≤ m → ∀ c, ¬ Admite m 6 t c

theorem recortar {n k t p u s : Nat} {c : Nat → Nat}
    (h : Admite n k t c) (hs : s+p ≤ n) (hu : s+u = t) :
    Admite p k u (fun i => c (s+i)) := by
  refine ⟨fun i a b ne => h.1 _ (by omega) (by omega) (by omega), ?_⟩
  intro i d hi hd hb h0 h1 h2 h3
  simpa only [Nat.add_assoc] using h.2 (s+i) d (by omega) hd (by omega)
    (by omega) (by omega) (by omega) (by omega)

theorem vuelta : ∀ a ∈ List.range 6, ∀ b ∈ List.range 6, ∀ c ∈ List.range 6, ∀ d ∈ List.range 6,
    3 ≤ [a,b,c,d].eraseDups.length → 3 ≤ [d,c,b,a].eraseDups.length := by decide +kernel

theorem invertirHasta {n t k : Nat} {c : Nat → Nat} (hk : k ≤ 6) (h : Admite n k t c) (ht : t ≤ n) :
    Admite n k (n+1-t) (fun i => c (n+1-i)) := by
  refine ⟨fun i a b ne => h.1 _ (by omega) (by omega) (by omega), ?_⟩
  intro i d hi hd hb h0 h1 h2 h3
  have r := h.2 (n+1-(i+3*d)) d (by omega) hd (by omega)
    (by omega) (by omega) (by omega) (by omega)
  rw [show n+1-(i+3*d)+d = n+1-(i+2*d) by omega,
      show n+1-(i+3*d)+2*d = n+1-(i+d) by omega, show n+1-(i+3*d)+3*d = n+1-i by omega] at r
  have ok (j : Nat) (a : 1 ≤ j) (b : j ≤ n) (g : j ≠ n+1-t) :
      c (n+1-j) ∈ List.range 6 :=
    List.mem_range.mpr (Nat.lt_of_lt_of_le (h.1 _ (by omega) (by omega) (by omega)) hk)
  exact vuelta _ (ok _ (by omega) hb h3) _ (ok _ (by omega) (by omega) h2)
    _ (ok _ (by omega) (by omega) h1) _ (ok i hi (by omega) h0) r

theorem invertir {n t : Nat} {c : Nat → Nat} (h : Admite n 6 t c) (ht : t ≤ n) :
    Admite n 6 (n+1-t) (fun i => c (n+1-i)) := invertirHasta (by decide) h ht

theorem lados {n t : Nat} {c : Nat → Nat} (hc : Exhaustiva datos)
    (h : Admite n 6 t c) (ht : 1 ≤ t) (ht' : t ≤ n) :
    t ≤ 54 ∧ n ≤ t+53 := by
  have izq : Colorea (t-1) 6 c := by
    refine ⟨fun i a b => h.1 i a (by omega) (by omega), ?_⟩
    intro i d hi hd hb
    exact h.2 i d hi hd (by omega) (by omega) (by omega) (by omega) (by omega)
  have der : Colorea (n-t) 6 (fun i => c (t+i)) := by
    refine ⟨fun i a b => h.1 _ (by omega) (by omega) (by omega), ?_⟩
    intro i d hi hd hb
    simpa only [Nat.add_assoc] using h.2 (t+i) d (by omega) hd (by omega)
      (by omega) (by omega) (by omega) (by omega)
  have := maximoSeis hc izq
  have := maximoSeis hc der
  omega

theorem imposible {n m t : Nat} {c : Nat → Nat} (hc : Exhaustiva datos)
    (hm : Cota m) (hm₁ : 53 ≤ m) (hm₂ : m ≤ n) (hn : 71 ≤ n)
    (ht : 1 ≤ t) (ht' : t ≤ n) (h : Admite n 6 t c) : False := by
  have hl := lados hc h ht ht'
  have caso (x : Nat) (v : Nat → Nat) (hx : 36 ≤ x) (hb : x+17 ≤ n) (hv : Admite n 6 x v) :
      False := by
    let s := min (x-36) (n-m)
    have hs : s+m ≤ n ∧ s+36 ≤ x ∧ x+17 ≤ s+m := by unfold s; omega
    exact hm (x-s) (by omega) (by omega) _ (recortar hv hs.1 (by omega))
  by_cases a : 36 ≤ t
  · exact caso t c a (by omega) h
  · exact caso (n+1-t) _ (by omega) (by omega) (invertir h ht')

def SinHueco (m : Nat) : Prop :=
  ∀ t, 1 ≤ t → t ≤ m → ∀ c, ¬ Admite m 6 t c

theorem acotarHueco {n m t : Nat} {c : Nat → Nat} (hm : SinHueco m)
    (hm₁ : 1 ≤ m) (hm₂ : m ≤ n) (ht : 1 ≤ t) (ht' : t ≤ n)
    (hc : Admite n 6 t c) : False := by
  let s := min (t-1) (n-m)
  have hs : s+m ≤ n ∧ s < t ∧ t ≤ s+m := by unfold s; omega
  exact hm (t-s) (by omega) (by omega) _ (recortar hc hs.1 (by omega))

theorem minimo {n m : Nat} (hm : SinHueco m) (hm₁ : 1 ≤ m) (hm₂ : m ≤ n)
    (hn : n ≤ 79) (t : Nat) (ht : 1 ≤ t) (ht' : t ≤ n) :
    (∃ c, Admite n 7 t c) ∧ (∀ k c, Admite n k t c → 7 ≤ k) := by
  constructor
  · obtain ⟨c,hcol,h⟩ := sinUnPunto t ht (by omega)
    exact ⟨c,fun i a b _ => hcol _ a (by omega),
      fun a d ha hd hb => h a d ha hd (by omega)⟩
  · intro k c h
    apply Nat.le_of_not_gt
    intro hk
    have seis : Admite n 6 t c :=
      ⟨fun i a b e => Nat.lt_of_lt_of_le (h.1 i a b e) (by omega), h.2⟩
    exact acotarHueco hm hm₁ hm₂ ht ht' seis

theorem intervalo {n m : Nat} (hc : Exhaustiva datos) (hm : Cota m)
    (hm₁ : 53 ≤ m) (hm₂ : m ≤ 71) (hn : 71 ≤ n) (hn' : n ≤ 79)
    (t : Nat) (ht : 1 ≤ t) (ht' : t ≤ n) :
    (∃ c, Admite n 7 t c) ∧ (∀ k c, Admite n k t c → 7 ≤ k) := by
  have veto : SinHueco 71 :=
    fun u hu huv _ h => imposible hc hm hm₁ hm₂ (by decide) hu huv h
  exact minimo veto (by decide) hn hn' t ht ht'

abbrev Test (n t : Nat) (w : Nat → Nat) : Prop :=
  (∀ i ∈ List.range n, w (i+1) < 6) ∧
  ∀ d ∈ List.range (n/3+1), 1 ≤ d → ∀ i ∈ List.range (n - 3*d),
    let a := i + 1
    3 ≤ [w a, w (a+d), w (a+2*d), w (a+3*d)].eraseDups.length ∨
      t ∈ [a, a+d, a+2*d, a+3*d]

theorem testigo {n t : Nat} {w : Nat → Nat} (h : Test n t w) : Admite n 6 t w := by
  constructor
  · intro i hi hin _
    simpa only [Nat.sub_add_cancel hi] using h.1 (i-1) (List.mem_range.mpr (by omega))
  · intro a d ha hd hb h0 h1 h2 h3
    have r := h.2 d (List.mem_range.mpr (by omega)) hd (a-1) (List.mem_range.mpr (by omega))
    rw [show a-1+1 = a by omega] at r
    rcases r with ok | r
    · exact ok
    · simp only [List.mem_cons, List.not_mem_nil, or_false] at r
      rcases r with rfl | rfl | rfl | rfl <;> contradiction

def ejemplo : List Nat :=
  [0,1,2,2,3,0,2,0,4,4,3,2,5,2,4,5,4,1,1,5,0,3,5,3,1,0,2,4,3,3,
   2,0,0,4,1,0,0,1,5,5,2,4,3,4,5,0,1,3,2,2,4,3,4,1,3,0,1,1,4,5]

theorem alcanza60 : ∃ c, Admite 60 6 36 c := by
  exact ⟨pintar ejemplo, testigo (by decide +kernel)⟩

#print axioms alcanza60
#print axioms imposible
#print axioms minimo
#print axioms intervalo

end Erdos160.Hueco
