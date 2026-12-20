module

public import Erdos160.Solitarias

@[expose] public section
namespace Erdos160.Solitarias

abbrev Par := Nat × Nat
abbrev Bits := Bool × Bool × Bool
def lecturas := casos.flatMap fun e => [false,true].map fun b => leer e.1 b
def comparar (q : Par) (c : Nat → Nat) := decide (c q.1 = c q.2)
def legal (p : Par) := 1 ≤ p.1 ∧ p.1 < p.2 ∧ p.2 ≤ 65

def adaptar (c : Nat → Nat) : Bits :=
  if comparar (1,38) c then (true,comparar (5,65) c,comparar (11,62) c)
  else (false,comparar (1,3) c,comparar (4,8) c)

theorem conserva (c f : Nat → Nat) (hf : Function.Injective f) :
    adaptar (f ∘ c) = adaptar c := by simp [adaptar, comparar, hf.eq_iff]

theorem noDos (g : (Nat → Nat) → Bool × Bool) : ¬ (lecturas.map g).Nodup := by
  intro h
  let posibles := [(false,false),(false,true),(true,false),(true,true)]
  have todos : ∀ b : Bool × Bool, b ∈ posibles := by
    rintro ⟨a,b⟩
    cases a <;> cases b <;> decide
  have tam := h.length_le_of_subset (show lecturas.map g ⊆ posibles from fun y _ => todos y)
  simp [lecturas,casos,posibles] at tam

theorem tresAdaptativas : (lecturas.map adaptar).Nodup := by decide +kernel

set_option maxHeartbeats 6000000 in
/-- Toda comparación equilibrada coincide en las orientaciones directas de las listas 2 y 3. -/
theorem equilibradas : ∀ i ∈ List.range 65, ∀ j ∈ List.range i,
    lecturas.countP (comparar (j+1,i+1)) = 4 →
    comparar (j+1,i+1) lecturas[2] = comparar (j+1,i+1) lecturas[4] := by
  decide +kernel

private def codigos : List Bits :=
  [false,true].flatMap fun a => [false,true].flatMap fun b => [false,true].map fun c => (a,b,c)

private theorem agota {l : List Bits} (h : l.Nodup) (hl : l.length = 8) : l.Perm codigos := by
  have todo (x : Bits) : x ∈ codigos := by
    obtain ⟨a,b,c⟩ := x
    cases a <;> cases b <;> cases c <;> decide
  apply (List.perm_ext_iff_of_nodup h (by decide : codigos.Nodup)).mpr
  intro x
  refine ⟨fun _ => todo _, fun _ => ?_⟩
  apply Classical.byContradiction
  intro no
  have nodup : (x::l).Nodup := List.nodup_cons.mpr ⟨no,h⟩
  have le := nodup.length_le_of_subset (show x::l ⊆ codigos from fun y _ => todo y)
  rw [List.length_cons,hl,show codigos.length = 8 by decide] at le
  omega

theorem noTresFijas {p q r : Par} (hp : legal p) (hq : legal q) (hr : legal r) :
    ¬ (lecturas.map fun c => (comparar p c,comparar q c,comparar r c)).Nodup := by
  intro h
  have perm := agota h (by simp [lecturas,casos])
  have coincide (x : Par) (hx : legal x) (hb : lecturas.countP (comparar x) = 4) :
      comparar x lecturas[2] = comparar x lecturas[4] := by
    obtain ⟨a,b⟩ := x
    simp [legal] at hx
    have ea := Nat.sub_add_cancel (by omega : 1 ≤ a)
    have eb := Nat.sub_add_cancel (by omega : 1 ≤ b)
    simpa only [ea,eb] using equilibradas (b-1) (List.mem_range.mpr (by omega)) (a-1)
      (List.mem_range.mpr (by omega)) (by simpa only [ea,eb] using hb)
  have imp := List.pairwise_iff_getElem.mp h 2 4 (by simp [lecturas,casos])
    (by simp [lecturas,casos]) (by decide)
  rw [List.getElem_map,List.getElem_map] at imp
  apply imp
  refine Prod.ext (coincide p hp ?_) (Prod.ext (coincide q hq ?_) (coincide r hr ?_))
  · simpa [List.filter_map,Function.comp_def,← List.countP_eq_length_filter] using
      (perm.filter (fun v => v.1)).length_eq.trans
        (by decide +kernel : (codigos.filter fun v => v.1).length = 4)
  · simpa [List.filter_map,Function.comp_def,← List.countP_eq_length_filter] using
      (perm.filter (fun v => v.2.1)).length_eq.trans
        (by decide +kernel : (codigos.filter fun v => v.2.1).length = 4)
  · simpa [List.filter_map,Function.comp_def,← List.countP_eq_length_filter] using
      (perm.filter (fun v => v.2.2)).length_eq.trans
        (by decide +kernel : (codigos.filter fun v => v.2.2).length = 4)

#print axioms conserva
#print axioms noDos
#print axioms tresAdaptativas
#print axioms equilibradas
#print axioms noTresFijas
end Erdos160.Solitarias
