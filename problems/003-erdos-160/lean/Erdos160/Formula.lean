module

public import Erdos160.Orden
public import Std.Tactic.BVDecide.LRAT.Checker
public import Std.Sat.CNF.Dimacs

@[expose] public section
namespace Erdos160.Prescripcion
open Std.Sat Std.Tactic.BVDecide

abbrev Clausula := List (Literal Nat)
abbrev Formula := List Clausula
abbrev Vale (v : Nat → Bool) (f : Formula) :=
  ∀ r ∈ f, ∃ l ∈ r, v l.1 = l.2

def empaquetar (f : Formula) : CNF Nat := ⟨(f.map CNF.Clause.ofLiterals).toArray⟩

theorem empaquetada {v : Nat → Bool} {f : Formula} (h : Vale v f) :
    CNF.Sat v (empaquetar f) := by
  apply CNF.sat_of_all_mem_sat
  intro r hr
  rw [CNF.Internal.mem_iff] at hr
  simp only [empaquetar, List.mem_toArray, List.mem_map] at hr
  obtain ⟨q,hq,rfl⟩ := hr
  obtain ⟨l,hl,e⟩ := h q hq
  exact CNF.Clause.sat_of_mem_of_eq (lit:=l) (by
    rw [← CNF.Clause.mem_literals_iff,CNF.Clause.literals_ofLiterals]
    exact hl) e

def x (i a : Nat) := 8*i+a
def y (i j : Nat) := 640+80*i+j

def valor (c : Nat → Nat) (u : Nat) : Bool :=
  if u < 640 then decide (c (u/8) = u%8)
  else decide (c ((u-640)/80) = c ((u-640)%80))

theorem vx (c : Nat → Nat) {i a : Nat} (hi : i < 80) (ha : a < 8) :
    valor c (x i a) = decide (c i = a) := by
  rw [valor, x, ite_eq_left (by omega), show (8*i+a)/8 = i by omega,
      show (8*i+a)%8 = a by omega]

theorem vy (c : Nat → Nat) (i : Nat) {j : Nat} (hj : j < 80) :
    valor c (y i j) = decide (c i = c j) := by
  rw [valor, y, ite_eq_right (by omega), show (640+80*i+j-640)/80 = i by omega,
      show (640+80*i+j-640)%80 = j by omega]

def aLoSumoUna : List Nat → Formula
  | [] => []
  | i::xs => xs.map (fun j => [(i,false),(j,false)]) ++ aLoSumoUna xs

abbrev Unica (bs : List Bool) := bs.Pairwise (fun a b => a = false ∨ b = false)

theorem aLoSumoUna_ok {v : Nat → Bool} {xs : List Nat}
    (h : Unica (xs.map v)) : Vale v (aLoSumoUna xs) := by
  induction xs with
  | nil => simp [aLoSumoUna, Vale]
  | cons i xs ih =>
    rw [List.map_cons, Unica, List.pairwise_cons] at h
    intro r hr
    rw [aLoSumoUna] at hr
    rcases List.mem_append.mp hr with hr | hr
    · obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hr
      rcases h.1 _ (List.mem_map_of_mem hj) with hi | hj'
      · exact ⟨(i,false), by simp, hi⟩
      · exact ⟨(j,false), by simp, hj'⟩
    · exact ih h.2 _ hr

def paleta (i : Nat) : Formula :=
  let ids := (List.range 8).map (x i)
  ids.map (fun u => (u,true)) :: aLoSumoUna ids

theorem paleta_ok {c : Nat → Nat} {i : Nat} (hi : i < 80) (hu : c i < 8) :
    Vale (valor c) (paleta i) := by
  intro r hr
  rcases List.mem_cons.mp hr with rfl | hr
  · exact ⟨(x i (c i), true), List.mem_map.mpr ⟨_,List.mem_map.mpr
      ⟨c i,List.mem_range.mpr hu,rfl⟩,rfl⟩, (vx c hi hu).trans (by simp)⟩
  · apply aLoSumoUna_ok _ _ hr
    have test : ∀ a ∈ List.range 8, Unica ((List.range 8).map (fun b => decide (a = b))) :=
      by decide +kernel
    rw [List.map_map, List.map_congr_left (f:=valor c ∘ x i) (g:=fun b => decide (c i = b))
      (fun _ hb => vx c hi (List.mem_range.mp hb))]
    exact test _ (List.mem_range.mpr hu)

def relacion (i j : Nat) : Formula :=
  (List.range 8).map (fun a => [(x i a,false),(x j a,false),(y i j,true)])

theorem relacion_ok (c : Nat → Nat) {i j : Nat} (hi : i < 80) (hj : j < 80) :
    Vale (valor c) (relacion i j) := by
  intro r hr
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hr
  have ha' := List.mem_range.mp ha
  by_cases e : c i = a
  · by_cases f : c j = a
    · exact ⟨(y i j,true),by simp,(vy c i hj).trans (by simp [e,f])⟩
    · exact ⟨(x j a,false),by simp,(vx c hj ha').trans (by simp [f])⟩
  · exact ⟨(x i a,false),by simp,(vx c hi ha').trans (by simp [e])⟩

def fila (a d : Nat) : Formula :=
  let b := a+d
  let u := a+2*d
  let z := a+3*d
  aLoSumoUna [y a b,y a u,y a z,y b u,y b z,y u z]

theorem tres : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, ∀ u ∈ List.range 8,
    ∀ z ∈ List.range 8, 3 ≤ [a,b,u,z].eraseDups.length →
    Unica [decide (a=b),decide (a=u),decide (a=z),decide (b=u),decide (b=z),decide (u=z)] := by
  decide +kernel

theorem fila_ok {n a d : Nat} {c : Nat → Nat} (hn : n < 80) (h : Colorea n 8 c)
    (ha : 1 ≤ a) (hd : 1 ≤ d) (hb : a+3*d ≤ n) : Vale (valor c) (fila a d) := by
  apply aLoSumoUna_ok
  have usado (i : Nat) (hi : 1 ≤ i) (hi' : i ≤ n) := List.mem_range.mpr (h.1 i hi hi')
  simp only [List.map_cons,List.map_nil,vy c _ (show a+d < 80 by omega),
    vy c _ (show a+2*d < 80 by omega),vy c _ (show a+3*d < 80 by omega)]
  exact tres _ (usado _ ha (by omega)) _ (usado _ (by omega) (by omega))
    _ (usado _ (by omega) (by omega)) _ (usado _ (by omega) hb) (h.2 a d ha hd hb)

def precedencia : List Nat → Formula
  | [] => []
  | i::xs => precedencia xs ++ pasos.map (fun t =>
    (x i t.2,false) :: xs.map (fun j => (x j t.1,true)))

theorem precedencia_ok {xs : List Nat} {c : Nat → Nat} (h : Orden c xs)
    (hu : ∀ i ∈ xs, i < 80) : Vale (valor c) (precedencia xs) := by
  induction xs with
  | nil => simp [precedencia, Vale]
  | cons i xs ih =>
    rw [Orden] at h
    intro r hr
    rw [precedencia] at hr
    rcases List.mem_append.mp hr with hr | hr
    · exact ih h.1 (fun j hj => hu _ (List.mem_cons_of_mem _ hj)) _ hr
    obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hr
    have bordes : ∀ t ∈ pasos, t.1 < 8 ∧ t.2 < 8 := by decide +kernel
    by_cases e : c i = t.2
    · obtain ⟨j,hj,hc⟩ := h.2 t ht e
      exact ⟨(x j t.1,true),List.mem_cons_of_mem _ (List.mem_map.mpr ⟨j,hj,rfl⟩),
        (vx c (hu _ (List.mem_cons_of_mem _ hj)) (bordes _ ht).1).trans (by simp [hc])⟩
    · exact ⟨(x i t.2,false),List.mem_cons_self,
        (vx c (hu _ (List.mem_cons_self)) (bordes _ ht).2).trans (by simp [e])⟩

def puntos (n : Nat) := (List.range n).map (·+1)

theorem rango {i n : Nat} (h : i ∈ puntos n) : 1 ≤ i ∧ i ≤ n := by
  obtain ⟨j,hj,rfl⟩ := List.mem_map.mp h
  have := List.mem_range.mp hj
  omega

def unidades (p : Patron) : Formula := p.map (fun t => [(x t.1 t.2,true)])

def relaciones (n : Nat) : Formula :=
  (puntos n).flatMap (fun j => (puntos (j-1)).flatMap (fun i => relacion i j))

def progresiones (n : Nat) : Formula :=
  (puntos n).flatMap (fun a => (puntos ((n-a)/3)).flatMap (fun d => fila a d))

def formula (n : Nat) (p : Patron) (xs : List Nat) : CNF Nat :=
  empaquetar (unidades p ++ (puntos n).flatMap paleta ++ precedencia xs ++
    relaciones n ++ progresiones n)

theorem modelo {n : Nat} (hn : n < 80) {p : Patron} (hp : Datos n p)
    {xs : List Nat} (hu : ∀ i ∈ xs, 1 ≤ i ∧ i ≤ n)
    {c : Nat → Nat} (hc : Cumple n 8 p c) (ho : Orden c xs) :
    CNF.Sat (valor c) (formula n p xs) := by
  apply empaquetada
  intro r hr
  simp only [List.mem_append] at hr
  rcases hr with (((hr | hr) | hr) | hr) | hr
  · obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hr
    obtain ⟨_,hb,hc'⟩ := hp _ ht
    exact ⟨(x t.1 t.2,true), List.mem_cons_self, (vx c (i:=t.1) (a:=t.2)
      (by omega) (by omega)).trans (by simp [hc.2 _ ht])⟩
  · obtain ⟨i,hi,hr⟩ := List.mem_flatMap.mp hr
    obtain ⟨a,b⟩ := rango hi
    exact paleta_ok (by omega) (hc.1.1 _ a b) _ hr
  · exact precedencia_ok ho (fun i hi => Nat.lt_of_le_of_lt (hu i hi).2 hn) _ hr
  · obtain ⟨j,hj,hr⟩ := List.mem_flatMap.mp hr
    obtain ⟨i,hi,hr⟩ := List.mem_flatMap.mp hr
    have := rango hj
    have := rango hi
    exact relacion_ok c (i:=i) (j:=j) (by omega) (by omega) _ hr
  · obtain ⟨a,ha,hr⟩ := List.mem_flatMap.mp hr
    obtain ⟨d,hd,hr⟩ := List.mem_flatMap.mp hr
    obtain ⟨aa,ab⟩ := rango ha
    obtain ⟨da,db⟩ := rango hd
    exact fila_ok hn hc.1 aa da (by omega) _ hr

/-- El cálculo concreto de LRAT.check se realiza con el ejecutable de Lean. -/
theorem exclusion {n : Nat} (hn : n < 80) {p : Patron} (hp : Datos n p)
    {xs : List Nat} (hu : ∀ i ∈ xs, 1 ≤ i ∧ i ≤ n) (acciones : Array LRAT.IntAction)
    (h : LRAT.check acciones (formula n p xs) = true) : ¬Admite n 8 p := by
  intro ha
  obtain ⟨c,hc,ho⟩ := normalizar hp ha xs hu
  exact CNF.unsat_iff_not_sat.mp (LRAT.check_sound acciones _ h) _ (modelo hn hp hu hc ho)

#print axioms tres
#print axioms modelo
#print axioms exclusion

end Erdos160.Prescripcion
