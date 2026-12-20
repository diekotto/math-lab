module

public import Erdos160.Pesos

@[expose] public section
namespace Erdos160.Grupos
open Pesos

structure Grupo where
  primera : Muestra
  otras : List Muestra
  union : List Nat

def miembros (g : Grupo) := g.primera :: g.otras

/-- La unión es una cota superior para los fallos de cada lista del grupo. -/
def cubierta (g : Grupo) : Muestra := { g.primera with excepciones := g.union }
def demanda (g : Grupo) := ((miembros g).length + 1) / 2 * g.primera.peso

/-- Atajo para contar al menos tres colores. Su corrección se comprueba sobre la paleta. -/
def tres (a b c d : Nat) : Bool :=
  if a == b then c != a && d != a && c != d
  else (c != a && c != b) || (d != a && d != b)

abbrev Comprobada (m : Muestra) : Prop :=
  (∀ i ∈ List.range 79, color m (i+1) < 7) ∧
  ∀ d ∈ List.range 27, d > 0 → ∀ i ∈ List.range (79 - 3*d),
    let a := i + 1
    tres (color m a) (color m (a+d)) (color m (a+2*d)) (color m (a+3*d)) = true ∨
      numero (a,d) ∈ m.excepciones

theorem correcta {m : Muestra} (hm : Comprobada m) : Correcta m := by
  have control : ∀ a ∈ List.range 7, ∀ b ∈ List.range 7, ∀ c ∈ List.range 7, ∀ d ∈ List.range 7,
      tres a b c d = true → 3 ≤ [a,b,c,d].eraseDups.length := by decide +kernel
  have hcol (i : Nat) (hi : 1 ≤ i) (hl : i ≤ 79) : color m i ∈ List.range 7 := by
    have h := hm.1 (i-1) (List.mem_range.mpr (by omega))
    rw [show i-1+1 = i by omega] at h
    exact List.mem_range.mpr h
  refine ⟨hm.1, ?_⟩
  intro d hd hpos i hi
  have hit := List.mem_range.mp hi
  rcases hm.2 d hd hpos i hi with h | h
  · exact Or.inl (control _ (hcol _ (by omega) (by omega)) _ (hcol _ (by omega) (by omega))
      _ (hcol _ (by omega) (by omega)) _ (hcol _ (by omega) (by omega)) h)
  · exact Or.inr h

def veces (ms : List Muestra) (i : Nat) :=
  (ms.map (fun m => if i ∈ m.excepciones then 1 else 0)).sum

abbrev Valido (g : Grupo) : Prop :=
  (∀ m ∈ miembros g, Comprobada m ∧ ∀ i ∈ m.excepciones, i ∈ g.union) ∧
  (∀ i ∈ g.union, veces (miembros g) i ≤ 2)

theorem inferior (ms : List Muestra) (rs : List Fila) (dir : Fila → Fila)
    (toca : ∀ m ∈ ms, ∃ r ∈ rs, numero (dir r) ∈ m.excepciones) :
    ms.length ≤ (rs.map (fun r => veces ms (numero (dir r)))).sum := by
  induction ms with
  | nil => exact Nat.zero_le _
  | cons m ms ih =>
    rw [List.forall_mem_cons] at toca
    obtain ⟨r, hr, hit⟩ := toca.1
    let f := fun s => if numero (dir s) ∈ m.excepciones then 1 else 0
    have uno := cabe (f r) (rs.map f) (List.mem_map_of_mem hr)
    rw [show f r = 1 by simp [f,hit]] at uno
    rw [List.length_cons, suma rs _ f (fun s => veces ms (numero (dir s)))
      (by intro s; simp [veces,f])]
    have previo := ih toca.2
    omega

def incluye (g : Grupo) (i : Nat) := if i ∈ g.union then 1 else 0

theorem superior {g : Grupo} (hg : Valido g) (i : Nat) :
    veces (miembros g) i ≤ 2 * incluye g i := by
  by_cases hi : i ∈ g.union
  · simpa [incluye,hi] using hg.2 i hi
  have cero (ms : List Muestra) (h : ∀ m ∈ ms, i ∉ m.excepciones) : veces ms i = 0 := by
    induction ms with
    | nil => rfl
    | cons m ms ih =>
      rw [List.forall_mem_cons] at h
      have hh := ih h.2
      simp [veces] at hh
      simp [veces,h.1,hh]
  rw [cero (miembros g) (fun m hm h => hi ((hg.1 m hm).2 i h))]
  exact Nat.zero_le _

theorem unSentido {g : Grupo} (hg : Valido g) (rs : List Fila) (dir : Fila → Fila)
    (toca : ∀ m ∈ miembros g, ∃ r ∈ rs, numero (dir r) ∈ m.excepciones) :
    demanda g ≤ (rs.map (fun r => parte (cubierta g) (dir r))).sum := by
  let k := fun r => incluye g (numero (dir r))
  have doble : (rs.map (fun r => veces (miembros g) (numero (dir r)))).sum ≤
      2 * (rs.map k).sum := by
    clear toca
    induction rs with
    | nil => simp
    | cons r rs ih =>
      simp only [List.map_cons,List.sum_cons,Nat.mul_add]
      exact Nat.add_le_add (superior hg _) ih
  have bajo := inferior _ rs dir toca
  have limite : ((miembros g).length+1)/2 ≤ (rs.map k).sum := by omega
  have factor : (rs.map (fun r => parte (cubierta g) (dir r))).sum =
      (rs.map k).sum * g.primera.peso := by
    clear toca bajo doble limite
    induction rs with
    | nil => simp
    | cons r rs ih =>
      simp only [List.map_cons,List.sum_cons,ih,Nat.add_mul]
      by_cases h : numero (dir r) ∈ g.union <;> simp [k,parte,cubierta,incluye,h]
  rw [factor]
  exact Nat.mul_le_mul_right _ limite

theorem necesaria (gs : List Grupo) (rs : List Fila)
    (hc : ∀ g ∈ gs, Valido g) (h : ¬ Admite (fun a d => (a,d) ∈ rs)) :
    2*(gs.map demanda).sum ≤ (rs.map (carga (gs.map cubierta))).sum := by
  induction gs with
  | nil => simp
  | cons g gs ih =>
    rw [List.forall_mem_cons] at hc
    have hi := ih hc.2
    have u := unSentido hc.1 rs id (fun m hm => (encuentros (correcta (hc.1.1 m hm).1) rs h).1)
    have v := unSentido hc.1 rs reflejo (fun m hm => (encuentros (correcta (hc.1.1 m hm).1) rs h).2)
    change demanda g ≤ (rs.map (parte (cubierta g))).sum at u
    rw [List.map_cons, List.sum_cons, List.map_cons,
        suma rs (carga (cubierta g :: gs.map cubierta)) (coste (cubierta g))
          (carga (gs.map cubierta)) (by intro r; simp [carga]),
        suma rs (coste (cubierta g)) (parte (cubierta g))
          (fun r => parte (cubierta g) (reflejo r)) (fun _ => rfl)]
    omega

theorem garantia {gs : List Grupo} {b q : Nat}
    (hc : ∀ g ∈ gs, Valido g) (hb : Acotada (gs.map cubierta) b)
    (hs : q*b < 2*(gs.map demanda).sum)
    (rs : List Fila) (hl : rs.length ≤ q)
    (hr : ∀ r ∈ rs, 1 ≤ r.1 ∧ 1 ≤ r.2 ∧ r.1+3*r.2 ≤ 79) :
    Admite (fun a d => (a,d) ∈ rs) := by
  apply Classical.byContradiction
  intro h
  have h₁ := necesaria gs rs hc h
  have h₂ := cota hb rs hr
  have h₃ := Nat.mul_le_mul_right b hl
  omega

#print axioms garantia

end Erdos160.Grupos
