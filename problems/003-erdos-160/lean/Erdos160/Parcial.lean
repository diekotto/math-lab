module

public import Erdos160.Formula
public import Erdos160.Testigos

@[expose] public section
namespace Erdos160.Prescripcion
open Std.Sat Std.Tactic.BVDecide

/-- Entre dos puntos prescritos al menos uno debe conservar su marca. -/
def casiTodo (p : Patron) : Formula :=
  p.flatMap (fun t => (p.filter (fun u => t.1 < u.1)).map
    (fun u => [(x t.1 t.2,true),(x u.1 u.2,true)]))

def siete (n : Nat) : Formula := (puntos n).map (fun i => [(x i 7,false)])

def sinUna (n : Nat) (p : Patron) (xs : List Nat) : CNF Nat :=
  formula n [] xs ++ empaquetar (siete n ++ casiTodo p)

theorem parcial {n : Nat} (hn : n < 80) {p : Patron} (hp : Datos n p)
    {i : Nat} {c : Nat → Nat} (h : Cumple n 7 (sin p i) c) :
    Vale (valor c) (siete n ++ casiTodo p) := by
  have correcta (t : Nat × Nat) (ht : t ∈ p) (e : t.1 ≠ i) :
      valor c (x t.1 t.2) = true := by
    obtain ⟨_,hb,hc⟩ := hp t ht
    rw [vx c (by omega) (by omega)]
    exact decide_eq_true (h.2 t (List.mem_filter.mpr ⟨ht,by simp [e]⟩))
  intro r hr
  rcases List.mem_append.mp hr with hr | hr
  · obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hr
    obtain ⟨a,b⟩ := rango hj
    have ne := Nat.ne_of_lt (h.1.1 _ a b)
    exact ⟨(x j 7,false),List.mem_cons_self,
      (vx c (i:=j) (a:=7) (by omega) (by decide)).trans (by simp [ne])⟩
  · obtain ⟨t,ht,hr⟩ := List.mem_flatMap.mp hr
    obtain ⟨u,hu,rfl⟩ := List.mem_map.mp hr
    obtain ⟨hu,e⟩ := List.mem_filter.mp hu
    have lt : t.1 < u.1 := of_decide_eq_true e
    by_cases hti : t.1 = i
    · exact ⟨(x u.1 u.2,true),by simp,correcta u hu (by omega)⟩
    · exact ⟨(x t.1 t.2,true),by simp,correcta t ht hti⟩

theorem exclusionParcial {n : Nat} (hn : n < 80) {p : Patron} (hp : Datos n p)
    {xs : List Nat} (hu : ∀ i ∈ xs, 1 ≤ i ∧ i ≤ n) (acciones : Array LRAT.IntAction)
    (h : LRAT.check acciones (sinUna n p xs) = true) (i : Nat) : ¬Admite n 7 (sin p i) := by
  intro ha
  have datos : Datos n (sin p i) := fun t ht => hp _ (List.mem_filter.mp ht).1
  obtain ⟨c,hc,ho⟩ := normalizar datos ha xs hu
  have hc' : Cumple n 8 [] c := ⟨⟨fun j a b => Nat.lt_succ_of_lt (hc.1.1 j a b),
    hc.1.2⟩, by simp⟩
  apply CNF.unsat_iff_not_sat.mp (LRAT.check_sound acciones _ h) (valor c)
  exact CNF.sat_append.mpr ⟨modelo hn (by simp [Datos]) hu hc' ho,
    empaquetada (parcial hn hp hc)⟩

#print axioms exclusionParcial
end Erdos160.Prescripcion
