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
def demanda (g : Grupo) :=
  if g.otras.isEmpty then g.primera.peso else 2*g.primera.peso

abbrev Valido (g : Grupo) : Prop :=
  (∀ m ∈ miembros g, Correcta m ∧ ∀ i ∈ m.excepciones, i ∈ g.union) ∧
  (g.otras.isEmpty = false → ∀ i ∈ g.union, ∃ m ∈ miembros g, i ∉ m.excepciones)

theorem dosCaben (rs : List Fila) (f : Fila → Nat) (r s : Fila)
    (hr : r ∈ rs) (hs : s ∈ rs) (hne : r ≠ s) :
    f r + f s ≤ (rs.map f).sum := by
  induction rs with
  | nil => contradiction
  | cons a l ih =>
    rw [List.mem_cons] at hr hs
    rw [List.map_cons, List.sum_cons]
    rcases hr with rfl | hr
    · have h := cabe (f s) (l.map f) (List.mem_map_of_mem (hs.resolve_left (Ne.symm hne)))
      omega
    rcases hs with rfl | hs
    · have h := cabe (f r) (l.map f) (List.mem_map_of_mem hr)
      omega
    have h := ih hr hs
    omega

theorem unSentido {g : Grupo} (hg : Valido g) (rs : List Fila) (dir : Fila → Fila)
    (toca : ∀ m ∈ miembros g, ∃ r ∈ rs, numero (dir r) ∈ m.excepciones) :
    demanda g ≤ (rs.map (fun r => parte (cubierta g) (dir r))).sum := by
  let f := fun r => parte (cubierta g) (dir r)
  have valor (r : Fila) (hr : numero (dir r) ∈ g.union) : f r = g.primera.peso := by
    simp [f,parte,cubierta,hr]
  have hp : g.primera ∈ miembros g := List.mem_cons_self
  obtain ⟨r, hr, h₁⟩ := toca g.primera hp
  have hu := (hg.1 _ hp).2 _ h₁
  have hv := valor r hu
  change demanda g ≤ (rs.map f).sum
  unfold demanda
  cases h : g.otras.isEmpty with
  | true =>
    have h' := cabe (f r) (rs.map f) (List.mem_map_of_mem hr)
    simpa [hv] using h'
  | false =>
    obtain ⟨m, hm, fuera⟩ := hg.2 h _ hu
    obtain ⟨s, hs, h₂⟩ := toca m hm
    have hne : r ≠ s := by intro he; subst s; exact fuera h₂
    have hb := dosCaben rs f r s hr hs hne
    rw [hv, valor s ((hg.1 _ hm).2 _ h₂)] at hb
    simpa [Nat.two_mul] using hb

theorem necesaria (gs : List Grupo) (rs : List Fila)
    (hc : ∀ g ∈ gs, Valido g) (h : ¬ Admite (fun a d => (a,d) ∈ rs)) :
    2*(gs.map demanda).sum ≤ (rs.map (carga (gs.map cubierta))).sum := by
  induction gs with
  | nil => simp
  | cons g gs ih =>
    rw [List.forall_mem_cons] at hc
    have hi := ih hc.2
    have u := unSentido hc.1 rs id (fun m hm => (encuentros (hc.1.1 m hm).1 rs h).1)
    have v := unSentido hc.1 rs reflejo (fun m hm => (encuentros (hc.1.1 m hm).1 rs h).2)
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
