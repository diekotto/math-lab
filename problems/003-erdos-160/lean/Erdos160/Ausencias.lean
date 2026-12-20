module

public import Erdos160.Hueco
public import Erdos160.Solitario

@[expose] public section
namespace Erdos160.Ausencias
open Hueco

/-- El 6 representa el hueco, las posiciones se cuentan desde 1. -/
def leer (m x : Nat) (rev : Bool) (i : Nat) : Nat :=
  x / 10^(if rev then i-1 else m-i) % 10

/-- Premisa contrastada por los dos enumeradores en la longitud indicada. -/
def Cubre (m : Nat) (xs : List Nat) : Prop :=
  ∀ t, 1 ≤ t → t ≤ m → ∀ c, Admite m 6 t c →
    ∃ x ∈ xs, ∃ rev, ∃ f : Nat → Nat,
      Function.Injective f ∧ (∀ j, j < 6 → f j < 6) ∧ f 6 = 6 ∧
        ∀ i, 1 ≤ i → i ≤ m → leer m x rev i = if i = t then 6 else f (c i)

abbrev NoCrece (m : Nat) (w : Nat → Nat) : Prop :=
  ∀ z ∈ List.range 6, ∃ j ∈ List.range (m/3),
    let d := j+1
    let a := m+1-3*d
    w a ≠ 6 ∧ w (a+d) ≠ 6 ∧ w (a+2*d) ≠ 6 ∧
      [w a, w (a+d), w (a+2*d), z].eraseDups.length < 3

abbrev Rota (m : Nat) (w : Nat → Nat) : Prop :=
  ∃ d ∈ List.range (m/3+1), 1 ≤ d ∧ ∃ i ∈ List.range (m-3*d),
    let a := i+1
    [w a,w (a+d),w (a+2*d),w (a+3*d)].eraseDups.length < 3

theorem imposibleDerecha {m t : Nat} {xs : List Nat} (hc : Cubre m xs)
    (test : ∀ x ∈ xs, ∀ rev ∈ [true,false], NoCrece m (leer m x rev))
    (ht : 1 ≤ t) (ht' : t ≤ m) {c : Nat → Nat} (h : Admite (m+1) 6 t c) : False := by
  have prefijo : Admite m 6 t c :=
    ⟨fun i a b ne => h.1 i a (by omega) ne, fun a d ha hd hb => h.2 a d ha hd (by omega)⟩
  obtain ⟨x,hx,r,f,iny,pal,_,e⟩ := hc t ht ht' c prefijo
  have hr : r ∈ [true,false] := by cases r <;> simp
  obtain ⟨j,hj,b⟩ := test x hx r hr (f (c (m+1))) (List.mem_range.mpr
    (pal _ (h.1 _ (by omega) (by omega) (by omega))))
  have := List.mem_range.mp hj
  let d := j+1
  let a := m+1-3*d
  let w := leer m x r
  change w a ≠ 6 ∧ w (a+d) ≠ 6 ∧ w (a+2*d) ≠ 6 ∧
    [w a,w (a+d),w (a+2*d),f (c (m+1))].eraseDups.length < 3 at b
  have pos : 1 ≤ a ∧ 1 ≤ d ∧ a+3*d = m+1 := by unfold a d; omega
  have fuera (i : Nat) (ha : 1 ≤ i) (hb : i ≤ m) (hv : w i ≠ 6) :
      i ≠ t ∧ w i = f (c i) := by
    have ne : i ≠ t := fun eq => hv ((e i ha hb).trans (ite_eq_left eq))
    exact ⟨ne,(e i ha hb).trans (ite_eq_right ne)⟩
  obtain ⟨u0,v0⟩ := fuera a pos.1 (by omega) b.1
  obtain ⟨u1,v1⟩ := fuera (a+d) (by omega) (by omega) b.2.1
  obtain ⟨u2,v2⟩ := fuera (a+2*d) (by omega) (by omega) b.2.2.1
  have ok := h.2 a d pos.1 pos.2.1 (by omega) u0 u1 u2 (by omega)
  rw [pos.2.2, ← Seis.renombrar f iny] at ok
  have mal := b.2.2.2
  rw [v0,v1,v2] at mal
  exact Nat.not_lt_of_le ok mal

theorem agotado {m : Nat} {xs : List Nat} (hc : Cubre m xs) (hm : 1 ≤ m)
    (test : ∀ x ∈ xs, ∀ rev ∈ [true,false], NoCrece m (leer m x rev)) :
    SinHueco (m+1) := by
  intro t ht ht' c h
  by_cases a : t ≤ m
  · exact imposibleDerecha hc test ht a h
  · exact imposibleDerecha hc test (by omega) (by omega) (invertir h ht')

theorem sinMarca {m : Nat} {xs : List Nat} (hc : Cubre m xs)
    (test : ∀ x ∈ xs, ∀ r ∈ [true,false], Rota m (leer m x r)) :
    Solitario.Exclusion m := by
  intro c h t ht ht' hu
  let g := Seis.cambia (c t)
  have iny : Function.Injective g := (Seis.doble _).injective
  have hg : Admite m 6 t (g ∘ c) := by
    constructor
    · intro i hi hj ne
      have diff : c i ≠ c t := fun e => ne (hu i hi hj e)
      have := h.1 t ht ht'
      have := h.1 i hi hj
      simp only [Function.comp_apply,g,Seis.cambia]
      repeat' first | omega | split
    · intro a d ha hd hb _ _ _ _
      have ok := h.2 a d ha hd hb
      rw [← Seis.renombrar g iny] at ok
      exact ok
  obtain ⟨x,hx,r,f,hf,_,h6,e⟩ := hc t ht ht' _ hg
  have eq (i : Nat) (a : 1 ≤ i) (b : i ≤ m) :
      leer m x r i = (f ∘ g) (c i) := by
    rw [e i a b]
    by_cases h0 : i = t
    · rw [h0,ite_eq_left rfl,Function.comp_apply, show g (c t) = 6 by simp [g,Seis.cambia],h6]
    · rw [ite_eq_right h0]
      rfl
  obtain ⟨d,_,hd,i,hi,err⟩ := test x hx r (by cases r <;> simp)
  have := List.mem_range.mp hi
  have ok := h.2 (i+1) d (by omega) hd (by omega)
  rw [← Seis.renombrar (f ∘ g) (hf.comp iny)] at ok
  dsimp only at err
  rw [eq _ (by omega) (by omega),eq _ (by omega) (by omega),
    eq _ (by omega) (by omega),eq _ (by omega) (by omega)] at err
  exact Nat.not_lt_of_le ok err


def datos : List Nat :=
  [10231430342251145025054233633142114552010320355424100312502,
   10231430342251145025054233633142114552010420355424100311502,
   10231430342251145025054233633142114552010420355424100311503,
   12021134220353250144514516303253250522401440332152331405025,
   12103423141505424031024352516554032301302420551410334245251,
   12132344503011523254054245311601214325045323151030423450235,
   12132344503011523254054245311601214325045323151030423450245,
   12230204432524541150353102433200416015524345013224341301145,
   12230204432524541150353102433200416015524345013224345301145,
   12231300210445354254120133503025514164402300152335023415421]

set_option synthInstance.maxSize 512 in
set_option maxHeartbeats 4000000 in
theorem test : ∀ x ∈ datos, ∀ rev ∈ [true,false],
    NoCrece 60 (leer 60 x rev) ∧ Rota 60 (leer 60 x rev) := by
  simp only [datos, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

theorem tope (hc : Cubre 60 datos) : SinHueco 61 :=
  agotado hc (by decide) fun x hx r hr => (test x hx r hr).1

theorem minimoSiete (hc : Cubre 60 datos) {n : Nat} (a : 61 ≤ n) (b : n ≤ 79)
    (t : Nat) (ht : 1 ≤ t) (ht' : t ≤ n) :
    (∃ c, Admite n 7 t c) ∧ (∀ k c, Admite n k t c → 7 ≤ k) :=
  minimo (tope hc) (by decide) a b t ht ht'

def ejemploUnico : List Nat :=
  [0,1,1,2,3,2,4,4,5,0,0,2,4,2,0,3,2,5,6,4,5,5,1,3,2,3,1,1,4,0,
   2,1,3,5,4,4,0,5,3,2,5,2,3,3,0,1,0,2,1,2,4,5,5,0,4,0,3,4,1]

theorem alcanza59 : ∃ c, Colorea 59 7 c ∧ Solitario.Solo 59 c 19 := by
  refine ⟨pintar ejemploUnico, desdeLista (by decide +kernel), ?_⟩
  have h : ∀ i ∈ List.range 59, pintar ejemploUnico (i+1) = pintar ejemploUnico 19 →
      i+1 = 19 := by decide +kernel
  intro i hi hj
  simpa only [Nat.sub_add_cancel hi] using h (i-1) (List.mem_range.mpr (by omega))

theorem dosEn60 (hc : Cubre 60 datos) {n s : Nat} {c : Nat → Nat}
    (h : Colorea n 7 c) (hs : s+60 ≤ n) (z : Nat) (hz : z < 7) :
    ∃ i j, 1 ≤ i ∧ i < j ∧ j ≤ 60 ∧ c (s+i) = z ∧ c (s+j) = z :=
  Solitario.dos (sinMarca hc fun x hx r hr => (test x hx r hr).2) (by decide) h hs z hz

def aisladas : List Nat :=
  [1123244500242032564551323114021354405325233010212455040341,
   1210034321251355400621003432125135540342100313214543552024,
   1210034321251355400621003432125135540342100313214543552054,
   1213304021251055433621330402125105543042133010214540552324,
   1213304021251055433621330402125105543042133010214540552354]

/-- Cobertura de las listas de 59 que tienen un color con un único uso. -/
def CubreAisladas : Prop :=
  ∀ c, Colorea 59 7 c → ∀ i, 1 ≤ i → i ≤ 59 → Solitario.Solo 59 c i →
    ∃ x ∈ aisladas, ∃ r, ∃ f, Seis.Permuta f ∧ Seis.EnTramo c (leer 59 x r) f 0 59

theorem bloqueadas : ∀ x ∈ aisladas, ∀ rev ∈ [true,false],
    Seis.sinExtension 7 1 59 (leer 59 x rev) = true := by
  simp only [aisladas, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

theorem dosEn59 (hc : Cubre 60 datos) (ha : CubreAisladas) {n s : Nat} {c : Nat → Nat}
    (h : Colorea n 7 c) (hn : 60 ≤ n) (hs : s+59 ≤ n) (z : Nat) (hz : z < 7) :
    ∃ i j, 1 ≤ i ∧ i < j ∧ j ≤ 59 ∧ c (s+i) = z ∧ c (s+j) = z := by
  have uno : ∃ i, 1 ≤ i ∧ i ≤ 59 ∧ c (s+i) = z := by
    by_cases h0 : s = 0
    · obtain ⟨i,j,hi,hij,hj,e,_⟩ := dosEn60 hc h (s := s) (by omega) z hz
      exact ⟨i,hi,by omega,e⟩
    · obtain ⟨i,j,hi,hij,hj,_,e⟩ := dosEn60 hc h (s := s-1) (by omega) z hz
      exact ⟨j-1,by omega,by omega,by rwa [show s+(j-1) = s-1+j by omega]⟩
  have ht : Colorea 59 7 (fun i => c (s+i)) := by
    refine ⟨fun i a b => h.1 _ (by omega) (by omega), ?_⟩
    intro i d hi hd hb
    simpa only [Nat.add_assoc] using h.2 (s+i) d (by omega) hd (by omega)
  obtain ⟨i,hi,hb,eq⟩ := uno
  apply Classical.byContradiction
  intro neg
  have solo : Solitario.Solo 59 (fun i => c (s+i)) i := by
    intro j hj hj' e
    have eq' : c (s+j) = z := e.trans eq
    by_cases a : j < i
    · exact False.elim (neg ⟨j,i,hj,a,by omega,eq',eq⟩)
    by_cases b : i < j
    · exact False.elim (neg ⟨i,j,hi,b,hj',eq,eq'⟩)
    omega
  obtain ⟨x,hx,r,f,hf,he⟩ := ha _ ht i hi hb solo
  have tramo : Seis.EnTramo c (leer 59 x r) f s 59 := by
    intro j hj hj'
    simpa only [Nat.zero_add] using he j hj hj'
  have := Seis.limite h hf 1 tramo hs (bloqueadas x hx r (by cases r <;> simp))
  omega

#print axioms bloqueadas
#print axioms dosEn59
#print axioms test
#print axioms tope
#print axioms minimoSiete
#print axioms alcanza59
#print axioms dosEn60
end Erdos160.Ausencias
