module

public import Erdos160.Marca

@[expose] public section
namespace Erdos160.Solitarias
open Seis Marca

abbrev Caso := List Nat × Nat × Nat

/-- Lista de 65, desplazamiento del tramo y posición relativa del color solitario. -/
def casos : List Caso :=
  [([0,0,1,2,3,2,4,5,3,4,6,1,6,3,1,3,4,2,4,5,6,6,2,5,3,1,2,1,4,0,1,4,
      5,6,5,4,3,1,6,3,5,3,2,2,6,1,2,4,1,6,4,4,1,2,5,0,0,2,4,3,5,0,6,0,1], 2, 28),
   ([0,1,0,2,3,4,2,5,2,1,6,6,0,3,0,1,3,4,6,5,6,3,4,0,1,0,4,2,5,5,1,0,
      5,0,3,6,3,1,1,6,4,3,6,4,3,4,6,5,0,1,0,4,4,1,5,6,3,5,0,3,0,6,6,3,2], 10, 18),
   ([0,1,0,2,3,4,5,2,5,1,6,6,0,3,0,1,3,4,6,2,6,3,4,0,1,0,4,5,2,2,1,0,
      2,0,3,6,3,1,1,6,4,3,6,4,3,4,6,2,0,1,0,4,4,1,2,6,3,2,0,3,0,6,6,3,5], 10, 18),
   ([0,1,2,2,3,1,3,4,1,2,4,5,6,6,3,5,3,4,2,6,1,6,2,1,6,2,5,5,1,2,1,3,
      4,3,5,4,4,0,6,3,5,3,6,1,2,4,2,6,1,5,3,1,3,2,2,5,0,4,0,6,1,4,3,5,0], 2, 36)]

def leer (w : List Nat) (rev : Bool) := pintar (if rev then w.reverse else w)

def señales (c : Nat → Nat) : List Bool :=
  [(1,38),(4,30),(11,62),(1,65)].map fun (i,j) => decide (c i = c j)

theorem invariantes (c f : Nat → Nat) (hf : Function.Injective f) :
    señales (f ∘ c) = señales c := by simp [señales, hf.eq_iff]

theorem distintas :
    casos.length = 4 ∧
    (casos.flatMap fun e => [false,true].map fun b => señales (leer e.1 b)).Nodup := by
  decide +kernel

theorem controles : ∀ e ∈ casos,
    Prueba 65 7 e.1 ∧ e.2.1 + 53 ≤ 65 ∧ 1 ≤ e.2.2 ∧ e.2.2 ≤ 53 ∧
    (∀ i ∈ List.range 53,
      pintar e.1 (e.2.1+(i+1)) = pintar e.1 (e.2.1+e.2.2) → i+1 = e.2.2) ∧
    ∀ b : Bool, sinExtension 7 1 65 (leer e.1 b) = true := by
  simp only [casos, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

theorem cuatro (e : Caso) (he : e ∈ casos) :
    Colorea 65 7 (pintar e.1) ∧ e.2.1 + 53 ≤ 65 ∧ 1 ≤ e.2.2 ∧ e.2.2 ≤ 53 ∧
    Unica (pintar e.1) e.2.1 e.2.2 := by
  obtain ⟨h,hs,hi,hj,hu,_⟩ := controles e he
  refine ⟨desdeLista h,hs,hi,hj,?_⟩
  intro i ha hb
  simpa only [Nat.sub_add_cancel ha] using hu (i-1) (List.mem_range.mpr (by omega))

/-- Premisa de los dos recorridos, solo para listas de 65. -/
def Catalogo : Prop :=
  ∀ c, Colorea 65 7 c → ∀ s, s+53 ≤ 65 → ∀ p, 1 ≤ p → p ≤ 53 → Unica c s p →
    ∃ e ∈ casos, ∃ (b : Bool) (f : Nat → Nat),
      (∀ y, y < 7 → ∃ z, z < 7 ∧ f z = y) ∧ EnTramo c (leer e.1 b) f 0 65

theorem maximo (hc : Catalogo) {n s p : Nat} {c : Nat → Nat}
    (h : Colorea n 7 c) (hs : s+53 ≤ n) (hp : 1 ≤ p) (hp' : p ≤ 53)
    (hu : Unica c s p) : n ≤ 65 := by
  by_cases hn : 65 ≤ n
  · let r := min s (n-65)
    have hr : r ≤ s ∧ r+65 ≤ n ∧ s-r+53 ≤ 65 := by unfold r; omega
    let v := fun i => c (r+i)
    have hv : Colorea 65 7 v := by
      constructor
      · exact fun i hi hi' => h.1 _ (by omega) (by omega)
      · intro a d ha hd hb
        simpa only [v,Nat.add_assoc] using h.2 (r+a) d (by omega) hd (by omega)
    have uv : Unica v (s-r) p := by
      intro i hi hj e
      apply hu i hi hj
      simpa only [v,← Nat.add_assoc, Nat.add_sub_of_le hr.1] using e
    obtain ⟨e,he,b,f,hf,ht⟩ := hc v hv (s-r) hr.2.2 p hp hp' uv
    have tramo : EnTramo c (leer e.1 b) f r 65 := by
      intro i hi hj
      simpa only [v,Nat.zero_add] using ht i hi hj
    have := limite h hf 1 tramo hr.2.1 ((controles e he).2.2.2.2.2 b)
    omega
  · omega

private theorem separar {a b c d z : Nat}
    (h : 3 ≤ [a,b,c,d].eraseDups.length) (hb : b ≠ z) (hc : c ≠ z) (hd : d ≠ z) :
    3 ≤ [z,b,c,d].eraseDups.length := by
  by_cases e : c = b
  · subst c
    by_cases f : d = b
    · subst d
      by_cases eq : b = a <;> simp [List.eraseDups_cons,eq] at h
    · simp [List.eraseDups_cons,hb,hd,f]
  · by_cases f : d = b <;> by_cases g : d = c <;>
      simp [List.eraseDups_cons,hb,hc,hd,e,f,g] <;> grind

theorem completos : ∀ e ∈ casos, ∀ b : Bool, ∀ s ∈ List.range 13, ∀ z ∈ List.range 7,
    ∃ i ∈ List.range 53, leer e.1 b (s+(i+1)) = z := by
  decide +kernel

/-- Al tener una marca solitaria desde longitud 65, todos los tramos usan los siete colores. -/
private theorem toca (hc : Catalogo) {n r p : Nat} {c : Nat → Nat}
    (h : Colorea n 7 c) (hn : 65 ≤ n) (hr : r+53 ≤ n) (hp : 1 ≤ p) (hq : p ≤ 53)
    (hu : Unica c r p) (z : Nat) (hz : z < 7) {s : Nat} (hs : s+53 ≤ n) :
    ∃ i, 1 ≤ i ∧ i ≤ 53 ∧ c (s+i) = z := by
  have top := maximo hc h hr hp hq hu
  have eq : n = 65 := by omega
  subst n
  obtain ⟨e,he,b,f,hf,ht⟩ := hc c h r hr p hp hq hu
  obtain ⟨x,hx,rfl⟩ := hf z hz
  obtain ⟨i,hi,hit⟩ := completos e he b s (List.mem_range.mpr (by omega)) x (List.mem_range.mpr hx)
  have := List.mem_range.mp hi
  refine ⟨i+1,by omega,by omega,?_⟩
  simpa only [Nat.zero_add,hit] using ht (s+(i+1)) (by omega) (by omega)

theorem aparece (hc : Catalogo) {n s : Nat} {c : Nat → Nat}
    (h : Colorea n 7 c) (hn : 65 ≤ n) (hs : s+53 ≤ n)
    (z : Nat) (hz : z < 7) :
    ∃ p, 1 ≤ p ∧ p ≤ 53 ∧ c (s+p) = z := by
  apply Classical.byContradiction
  intro ausente
  -- Si un tramo carece de z, una primera aparición al salir daría una marca solitaria.
  have ampliar (k i : Nat) (hi : 1 ≤ i) (hi' : i ≤ n)
      (hl : s < i+k) (hr : i ≤ s+53+k) : c i ≠ z := by
    induction k generalizing i with
    | zero =>
      intro e
      exact ausente ⟨i-s, by omega, by omega, by rwa [Nat.add_sub_of_le (by omega)]⟩
    | succ k ih =>
      intro e
      by_cases izq : i+k = s
      · have hu : Unica c (i-1) 1 := by
          intro j hj hj' eq
          by_cases g : j = 1
          · exact g
          rw [Nat.sub_add_cancel hi, e] at eq
          exact (ih (i-1+j) (by omega) (by omega) (by omega) (by omega) eq).elim
        exact ausente (toca hc h hn (by omega : i-1+53 ≤ n) (by decide) (by decide) hu z hz hs)
      by_cases der : i = s+53+k+1
      · have hu : Unica c (i-53) 53 := by
          intro j hj hj' eq
          by_cases g : j = 53
          · exact g
          rw [Nat.sub_add_cancel (by omega : 53 ≤ i), e] at eq
          exact (ih (i-53+j) (by omega) (by omega) (by omega) (by omega) eq).elim
        exact ausente (toca hc h hn (by omega : i-53+53 ≤ n) (by decide) (by decide) hu z hz hs)
      exact ih i hi hi' (by omega) (by omega) e
  have falta (i : Nat) (hi : 1 ≤ i) (hi' : i ≤ n) : c i ≠ z :=
    ampliar n i hi hi' (by omega) (by omega)
  -- Un color que no se usa en ninguna posición puede darse a la primera.
  let f := fun i => if i = 1 then z else c i
  have hf : Colorea n 7 f := by
    constructor
    · intro i hi hj
      unfold f
      split
      · exact hz
      · exact h.1 i hi hj
    · intro a d ha hd he
      simp only [f, ite_eq_right (by omega : a+d ≠ 1), ite_eq_right (by omega : a+2*d ≠ 1),
        ite_eq_right (by omega : a+3*d ≠ 1)]
      split
      · exact separar (h.2 a d ha hd he) (falta _ (by omega) (by omega))
          (falta _ (by omega) (by omega)) (falta _ (by omega) (by omega))
      · exact h.2 a d ha hd he
  have hu : Unica f 0 1 := by
    intro i hi hj e
    by_cases g : i = 1
    · exact g
    simp [f,g] at e
    exact (falta i hi (by omega) e).elim
  obtain ⟨i,hi,hj,he⟩ := toca hc hf hn (by omega : 0+53 ≤ n) (by decide) (by decide)
    hu z hz (by omega : 12+53 ≤ n)
  exact falta (12+i) (by omega) (by omega) (by simpa [f,show 12+i ≠ 1 by omega] using he)

theorem clasificacion (hc : Catalogo) {s z : Nat} {c : Nat → Nat}
    (h : Colorea 65 7 c) (hs : s+53 ≤ 65) (hz : z < 7)
    (hu : ∀ i j, 1 ≤ i → i ≤ 53 → 1 ≤ j → j ≤ 53 → c (s+i) = z → c (s+j) = z → i = j) :
    ∃ e ∈ casos, ∃ (b : Bool) (f : Nat → Nat),
      (∀ y, y < 7 → ∃ z, z < 7 ∧ f z = y) ∧ EnTramo c (leer e.1 b) f 0 65 := by
  obtain ⟨p,hp,hq,hz'⟩ := aparece hc h (by decide) hs z hz
  exact hc c h s hs p hp hq fun i hi hj e => hu i p hi hj hp hq (e.trans hz') hz'

theorem dosEn53 (hc : Catalogo)
    {n s : Nat} {c : Nat → Nat} (h : Colorea n 7 c) (hn : 66 ≤ n) (hs : s+53 ≤ n)
    (z : Nat) (hz : z < 7) :
    ∃ i j, 1 ≤ i ∧ i < j ∧ j ≤ 53 ∧ c (s+i) = z ∧ c (s+j) = z := by
  obtain ⟨p,hp,hq,hz'⟩ := aparece hc h (by omega) hs z hz
  apply Classical.byContradiction
  intro no
  have hu : Unica c s p := by
    intro i hi hj he
    have iz := he.trans hz'
    by_cases hlt : i < p
    · exact False.elim (no ⟨i,p,hi,hlt,hq,iz,hz'⟩)
    by_cases hgt : p < i
    · exact False.elim (no ⟨p,i,hp,hgt,hj,hz',iz⟩)
    omega
  have := maximo hc h hs hp hq hu
  omega

#print axioms invariantes
#print axioms distintas
#print axioms controles
#print axioms cuatro
#print axioms maximo
#print axioms completos
#print axioms aparece
#print axioms clasificacion
#print axioms dosEn53
end Erdos160.Solitarias
