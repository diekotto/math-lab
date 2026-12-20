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

theorem dosEn53 (hd : Exhaustiva datos) (hc : Catalogo)
    {n s : Nat} {c : Nat → Nat} (h : Colorea n 7 c) (hn : 66 ≤ n) (hs : s+53 ≤ n)
    (z : Nat) (hz : z < 7) :
    ∃ i j, 1 ≤ i ∧ i < j ∧ j ≤ 53 ∧ c (s+i) = z ∧ c (s+j) = z := by
  obtain ⟨p,hp,hq,hz'⟩ := todoTramo hd h (by omega) hs z hz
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
#print axioms dosEn53
end Erdos160.Solitarias
