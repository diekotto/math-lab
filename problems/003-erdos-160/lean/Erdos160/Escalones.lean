module

public import Erdos160.Reduccion

@[expose] public section
namespace Erdos160.Prescripciones
open Escalas Seis
set_option autoImplicit false

def Uniforme (n k : Nat) : Prop :=
  ∀ (p : Nat → Nat) (m d l r : Nat), 0 < m → 0 < d → largo m d l r = n →
    Colores p m → Interior p m → Bordes p m (l/d) (r/d) → Extiende p m d l r k

def minimo (n : Nat) : Nat :=
  if n ≤ 9 then 4 else if n ≤ 12 then 5 else if n ≤ 15 then 6 else if n ≤ 36 then 7 else 8

abbrev Filas := List (Nat × Nat)
abbrev Ensayo := List (Nat × Filas)

/-- Cada hueco recibe un nombre nuevo. Se prueba una cifra donde indica el ensayo. -/
def cerrar (n k : Nat) : Ensayo → (Nat → Nat) → Bool
  | [], _ => false
  | (i,fs)::t, w => decide (1 ≤ i ∧ i ≤ n) && (List.range k).all fun z =>
    let q := fun j => if i=j then z else w j
    (fs.any fun f => decide (1 ≤ f.1 ∧ 1 ≤ f.2 ∧ f.1+3*f.2 ≤ n) && mala q f.1 f.2) ||
      cerrar n k t q

private theorem contradiccion {n k : Nat} {w c f : Nat → Nat} {t : Ensayo}
    (hc : Colorea n k c) (hf : ∀ i, i < k → f i = i)
    (he : EnTramo c w f 0 n) (hv : cerrar n k t w) : False := by
  induction t generalizing w with
  | nil => simp [cerrar] at hv
  | cons u t ih =>
    obtain ⟨i,fs⟩ := u
    rw [cerrar, Bool.and_eq_true, decide_eq_true_eq] at hv
    have hi := hc.1 i hv.1.1 hv.1.2
    have z := List.all_eq_true.mp hv.2 (c i) (List.mem_range.mpr hi)
    let q := fun j => if i=j then c i else w j
    have eq : EnTramo c q f 0 n := by
      intro j hj hu
      by_cases h : i=j
      · subst j; simp [q,hf (c i) hi]
      · simpa only [q, h, ↓reduceIte] using he j hj hu
    rcases Bool.or_eq_true_iff.mp z with hay | sigue
    · obtain ⟨⟨a,d⟩,_,e⟩ := List.any_eq_true.mp hay
      simp only [Bool.and_eq_true,decide_eq_true_eq] at e
      have hh := fila hc eq (by omega) e.1.1 e.1.2.1 e.1.2.2
      exact Bool.false_ne_true (hh.symm.trans e.2)
    · exact ih eq sigue

def leer (m w j : Nat) := (w / 10^(m-1-j)) % 10

def inicio (m w l k i : Nat) :=
  if l < i ∧ i ≤ l+m then leer m w (i-1-l) else k+i

abbrev Ver (m w l h k : Nat) (t : Ensayo) : Prop :=
  (∀ i ∈ List.range m, leer m w i < 4) ∧
  (∀ i ∈ List.range m, ∀ d ∈ List.range m, 0 < d →
    (i+3*d < m → 3 ≤ [leer m w i,leer m w (i+d),leer m w (i+2*d),
      leer m w (i+3*d)].eraseDups.length) ∧
    (i+2*d < m → leer m w i = leer m w (i+d) → leer m w i = leer m w (i+2*d) → False)) ∧
  cerrar h k t (inicio m w l k) = true

private theorem forzar {m w l h k n b : Nat} {t : Ensayo} (hm : 0 < m) (hh : l+m ≤ h)
    (hv : Ver m w l h k t) (hn : h ≤ n) (u : Uniforme n b) : k < b := by
  apply Nat.lt_of_not_ge
  intro hb
  let r := n-(l+m)
  have he : largo m 1 l r = n := by unfold largo r; rw [Nat.mul_one]; omega
  obtain ⟨col,filas,veto⟩ := hv
  have hp : Colores (leer m w) m := fun i hi => col i (List.mem_range.mpr hi)
  have hc : Interior (leer m w) m := fun i d hd hz =>
    (filas i (List.mem_range.mpr (by omega)) d (List.mem_range.mpr (by omega)) hd).1 hz
  have ht : Bordes (leer m w) m (l/1) (r/1) := fun i d hd hz e1 e2 =>
    ((filas i (List.mem_range.mpr (by omega)) d (List.mem_range.mpr (by omega)) hd).2 hz e1 e2).elim
  obtain ⟨c,ok,eq⟩ := u _ m 1 l r hm (by decide) he hp hc ht
  rw [he] at ok
  have ok' : Colorea h k c := ⟨fun i hi hj => Nat.lt_of_lt_of_le (ok.1 i hi (by omega)) hb,
    fun i d hi hd hb => ok.2 _ _ hi hd (by omega)⟩
  let f := fun i => if i<k then i else c (i-k)
  refine contradiccion (f:=f) ok' (fun i hi => by simp [f, hi]) ?_ veto
  intro i hi hj
  rw [Nat.zero_add]
  by_cases a : l < i ∧ i ≤ l+m
  · have e := eq (i-1-l) (by omega)
    rw [Nat.mul_one,show l+1+(i-1-l)=i by omega] at e
    have hl := ok'.1 i hi hj
    rw [inicio,ite_eq_left a,← e]
    exact (ite_eq_left hl).symm
  · simp [inicio,a,f,show ¬k+i<k by omega]

set_option maxHeartbeats 4000000 in
theorem inferior {n k : Nat} (hn : 0 < n) (u : Uniforme n k) : minimo n ≤ k := by
  have base : 4 ≤ k := by
    obtain ⟨c,hc,eq⟩ := u (fun _ => 3) 1 1 0 (n-1) (by decide) (by decide)
      (by simp [largo]; omega) (by intro i hi; exact (by decide : 3 < 4))
      (by intro i d hd hj; omega) (by intro i d hd hj; omega)
    have h := hc.1 1 (by decide) (by simp [largo])
    have e : c 1 = 3 := eq 0 (by decide)
    omega
  have cinco (h : 10 ≤ n) : 4 < k :=
    forzar (m:=9) (w:=1201223) (l:=0) (t:=[(10,[(1,3),(4,2),(7,1)])])
      (by decide) (by decide) (by decide +kernel) h u
  have seis (h : 13 ≤ n) : 5 < k :=
    forzar (m:=11) (w:=120332101) (l:=1)
      (t:=[(1,[(1,1),(1,3),(1,4)]),(13,[(1,4),(4,3),(10,1)])])
      (by decide) (by decide) (by decide +kernel) h u
  have siete (h : 16 ≤ n) : 6 < k :=
    forzar (m:=12) (w:=1230130123) (l:=0)
      (t:=[(13,[(1,4),(4,3)]),(16,[(1,5),(4,4),(7,3)]),
           (14,[(2,4),(5,3)]),(15,[(3,4),(6,3),(13,1)])])
      (by decide) (by decide) (by decide +kernel) h u
  have ocho (h : 37 ≤ n) : 7 < k :=
    forzar (m:=18) (w:=12030121322010331) (l:=8)
      (t:=[(1,[(1,5),(1,7),(1,11),(1,12)]),(8,[(1,7),(3,5),(8,4)]),
           (6,[(1,5),(3,3),(6,3),(6,6)]),(3,[(3,3),(3,5),(3,6),(3,8)]),
           (4,[(1,1),(2,2),(4,5),(4,6),(4,7)]),(2,[(1,1),(2,2),(2,7),(2,8)])])
      (by decide) (by decide) (by decide +kernel) h u
  unfold minimo
  repeat' first | omega | split

def niveles : List (Nat × Nat) := [(9,4),(12,5),(15,6),(36,7),(79,8)]

def Completo : Prop := ∀ z ∈ niveles, Catalogo z.1 z.2

theorem universal (h : Completo) {n k : Nat} (hn : 0 < n) (hu : n ≤ 79) :
    Uniforme n k ↔ minimo n ≤ k := by
  refine ⟨inferior hn,?_⟩
  intro hk p m d l r hm hd he hp hi ht
  have subir (a b : Nat) (hz : (a,b) ∈ niveles) (ha : a ≤ 79) (hb : 4 ≤ b) (hb' : b ≤ 8)
      (hs : n ≤ a) (hk : b ≤ k) : Extiende p m d l r k := by
    obtain ⟨c,hc,eq⟩ := (criterio ha hb hb' (h _ hz) hm hd (by omega) hp).mpr ⟨hi,ht⟩
    exact ⟨c,⟨fun i e f => Nat.lt_of_lt_of_le (hc.1 i e f) hk,hc.2⟩,eq⟩
  unfold minimo at hk
  by_cases a : n ≤ 9
  · exact subir 9 4 (by decide) (by decide) (by decide) (by decide) a (by simp [a] at hk; exact hk)
  by_cases b : n ≤ 12
  · exact subir 12 5 (by decide) (by decide) (by decide) (by decide) b (by simpa [a,b] using hk)
  by_cases c : n ≤ 15
  · exact subir 15 6 (by decide) (by decide) (by decide) (by decide) c (by simpa [a,b,c] using hk)
  by_cases e : n ≤ 36
  · exact subir 36 7 (by decide) (by decide) (by decide) (by decide) e (by simpa [a,b,c,e] using hk)
  exact subir 79 8 (by decide) (by decide) (by decide) (by decide) hu (by simpa [a,b,c,e] using hk)

theorem ocho (h : Completo) {p : Nat → Nat} {m d l r : Nat} (hm : 0 < m) (hd : 0 < d)
    (hn : largo m d l r ≤ 79) (hp : Colores p m) :
    (Extiende p m d l r 8 ↔ Interior p m ∧ Bordes p m (l/d) (r/d)) ∧
    ((∃ k, Extiende p m d l r k) ↔ Extiende p m d l r 8) := by
  have e := criterio (Nat.le_refl 79) (by decide : 4 ≤ 8) (Nat.le_refl 8)
    (h (79,8) (by decide)) hm hd hn hp
  exact ⟨e,fun ⟨_,u⟩ => e.mpr (necesaria hd u),fun u => ⟨8,u⟩⟩

#print axioms inferior
#print axioms universal
#print axioms ocho
end Erdos160.Prescripciones
