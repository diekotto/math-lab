module

public import Erdos160.Condiciones

@[expose] public section
namespace Erdos160.Causas

/-- La última terna de paso h se lee en la fila siguiente, si existe. -/
def parte (a h : Nat) : List Regla :=
  let b := a+h
  let c := a+2*h
  let d := a+3*h
  (a,b,b,c) :: (a,b,b,d) :: (a,c,c,d) :: (a,b,c,d) :: (a,c,b,d) :: (a,d,b,c) ::
    if a+4*h ≤ 79 then [] else [(b,c,c,d)]

def universo := (List.range 26).flatMap fun t =>
  (List.range (79-3*(t+1))).flatMap fun i => parte (i+1) (t+1)

private theorem miembro (r : Regla) (a h : Nat) :
    r ∈ parte a h ↔
      r = (a,a+h,a+h,a+2*h) ∨ r = (a,a+h,a+h,a+3*h) ∨ r = (a,a+2*h,a+2*h,a+3*h) ∨
      r = (a,a+h,a+2*h,a+3*h) ∨ r = (a,a+2*h,a+h,a+3*h) ∨ r = (a,a+3*h,a+h,a+2*h) ∨
      r = (a+h,a+2*h,a+2*h,a+3*h) ∧ 79 < a+4*h := by
  by_cases e : a+4*h ≤ 79
  · simp [parte, e, Nat.not_lt_of_ge e]
  · simp [parte, e, Nat.lt_of_not_ge e]

private theorem unica {r : Regla} {a h i d : Nat} (hh : 1 ≤ h) (hd : 1 ≤ d)
    (fa : a+3*h ≤ 79) (fi : i+3*d ≤ 79) (u : r ∈ parte a h) (v : r ∈ parte i d) :
    a = i ∧ h = d := by
  rw [miembro] at u v
  grind

private theorem sinDuplicados (a h : Nat) (hh : 1 ≤ h) : (parte a h).Nodup := by
  unfold parte
  dsimp
  split <;> simp [List.nodup_cons] <;> omega

theorem recuento : universo.length = 6266 ∧
    (universo.filter fun r => r.2.1 == r.2.2.1).length = 3263 := by decide +kernel

theorem sinRepetir : universo.Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro t _
    apply List.pairwise_flatMap.mpr
    refine ⟨fun i _ => sinDuplicados _ _ (by omega), ?_⟩
    refine List.Pairwise.imp_of_mem ?_ List.nodup_range
    rintro i j hi hj d r hr _ hs rfl
    simp only [List.mem_range] at hi hj
    have := unica (by omega) (by omega) (by omega) (by omega) hr hs
    omega
  · refine List.Pairwise.imp_of_mem ?_ List.nodup_range
    rintro i j _ _ d r hr _ hs rfl
    obtain ⟨a,ha,hr⟩ := List.mem_flatMap.mp hr
    obtain ⟨b,hb,hs⟩ := List.mem_flatMap.mp hs
    simp only [List.mem_range] at ha hb
    have := unica (by omega) (by omega) (by omega) (by omega) hr hs
    omega

private theorem incluida {r : Regla} {a h : Nat} (ha : 1 ≤ a) (hh : 1 ≤ h)
    (hf : a+3*h ≤ 79) (u : r ∈ parte a h) : r ∈ universo := by
  refine List.mem_flatMap.mpr ⟨h-1,List.mem_range.mpr (by omega),?_⟩
  rw [Nat.sub_add_cancel hh]
  exact List.mem_flatMap.mpr ⟨a-1,List.mem_range.mpr (by omega),by rwa [Nat.sub_add_cancel ha]⟩

theorem exacto (r : Regla) : r ∈ universo ↔ Pertenece r := by
  constructor
  · intro h
    obtain ⟨d,_,hd⟩ := List.mem_flatMap.mp h
    obtain ⟨a,ha,u⟩ := List.mem_flatMap.mp hd
    rw [List.mem_range] at ha
    refine ⟨a+1,d+1,by omega,by omega,by omega,?_⟩
    rw [miembro] at u
    simp only [fila,List.mem_cons,List.not_mem_nil]
    grind
  · rintro ⟨a,h,ha,hh,hf,u⟩
    by_cases v : r ∈ parte a h
    · exact incluida ha hh hf v
    rw [miembro] at v
    simp only [fila,List.mem_cons,List.not_mem_nil] at u
    have he : r = (a+h,a+2*h,a+2*h,a+3*h) := by grind
    have e : a+4*h ≤ 79 := by grind
    apply incluida (a := a+h) (by omega) hh (by omega)
    rw [miembro]
    left
    rw [he]
    simp
    omega

open Pesos

theorem verificadas :
    (obligatorias.filter fun r => r.2.1 == r.2.2.1).length = 48 ∧
    ∀ e ∈ ejemplos, e.1 ∈ universo ∧ ¬ Cumple (valor ⟨0,e.2,[],[]⟩) e.1 := by
  decide +kernel

/-- La terna (a,a+d,a+2d) obliga a usar una de las filas (a-d,d) y (a,d). -/
def compartidas : List Fila :=
  [(16,7),(50,7),(25,9),(37,9),(30,9),(32,9),(33,5),(34,5),(36,5),(37,5),(31,8),(33,8),(26,13),(28,13),(20,17),(21,17),(25,17),(26,17)]

def opciones (r : Fila) : List Fila := [(r.1-r.2,r.2),r]

def individuales : List Fila :=
  [(2,25),(3,25),(53,2),(21,2),(61,1),(16,1),(32,1),(45,1),(46,1),(31,1),
   (14,18),(12,18),(14,17),(15,17),(40,7),(19,7),(12,4),(56,4),(8,11),(39,11),
   (10,10),(40,10),(14,15),(21,15),(17,7),(42,7),(3,13),(38,13),(5,6),(57,6),(14,20),(6,20),(28,12),(16,12)]

def familias := individuales.map (fun r => [r]) ++ compartidas.map opciones

private def muestra (rs : List Fila) : Muestra :=
  let e := ejemplos.find? (fun v => rs.all fun r => (fila r.1 r.2).contains v.1)
  ⟨1, (e.map Prod.snd).getD 0, rs.map numero⟩

theorem separadas :
    individuales.length = 34 ∧ compartidas.length = 18 ∧ familias.flatten.Nodup ∧
    ∀ r ∈ familias.flatten, 1 ≤ r.1 ∧ 1 ≤ r.2 ∧ r.1+3*r.2 ≤ 79 := by decide +kernel

private theorem cubiertas : ∀ rs ∈ familias, Grupos.Comprobada (muestra rs) := by
  simp only [familias, individuales, compartidas, List.map_cons, List.map_nil, List.cons_append,
    List.nil_append, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

theorem corte {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    ∀ rs ∈ familias, ∃ r ∈ rs, P r.1 r.2 := by
  intro rs hrs
  have hm := Grupos.correcta (cubiertas rs hrs)
  apply Classical.byContradiction
  intro hn
  apply h
  refine ⟨color (muestra rs), ?_, ?_⟩
  · intro i hi hj
    have hu := hm.1 (i-1) (List.mem_range.mpr (by omega))
    rwa [Nat.sub_add_cancel hi] at hu
  intro a d ha hd hf hp
  rcases directa hm ha hd hf with ok | ex
  · exact ok
  change numero (a,d) ∈ rs.map numero at ex
  obtain ⟨r, hr, hu⟩ := List.mem_map.mp ex
  have hh := separadas.2.2.2 r (List.mem_flatten.mpr ⟨rs, hrs, hr⟩)
  simp only [numero] at hu
  have h₁ : a = r.1 := by omega
  have h₂ : d = r.2 := by omega
  exact False.elim (hn ⟨r,hr,h₁ ▸ h₂ ▸ hp⟩)

theorem alternativas {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    (∀ r ∈ individuales, P r.1 r.2) ∧
    (∀ r ∈ compartidas, P (r.1-r.2) r.2 ∨ P r.1 r.2) := by
  constructor
  · intro r hr
    simpa using corte h [r] (List.mem_append_left _ (List.mem_map.mpr ⟨r,hr,rfl⟩))
  · intro r hr
    simpa [opciones] using corte h (opciones r) (List.mem_append_right _ (List.mem_map.mpr ⟨r,hr,rfl⟩))

/-- Una fila monocroma invalida sus siete condiciones simultáneamente. -/
def tinta19 : Nat → Nat :=
  valor ⟨0, 121344564030626322051503564423241645253130115600313446046265422015431362516503, [], []⟩

set_option maxRecDepth 24000 in
set_option synthInstance.maxSize 512 in
set_option maxHeartbeats 6000000 in
theorem testigo19 :
    (∀ i ∈ List.range 79, tinta19 (i+1) < 7) ∧
    (∀ r ∈ universo, (Cumple tinta19 r ∨ r ∈ fila 12 19) ∧
      (Cumple (fun i => tinta19 (80-i)) r ∨ r ∈ fila 11 19)) ∧
    (obligatorias ++ fila 12 19 ++ fila 11 19).Nodup ∧
    ((12,19) :: (11,19) :: familias.flatten).Nodup := by decide +kernel

theorem dosFilas19 {rs : List Regla} (hr : ∀ r ∈ rs, Pertenece r) (no : ¬ Posible rs) :
    (∃ r ∈ rs, r ∈ fila 12 19) ∧ (∃ r ∈ rs, r ∈ fila 11 19) := by
  have hc : ∀ i, 1 ≤ i → i ≤ 79 → tinta19 i < 7 := by
    intro i hi hj
    have hu := testigo19.1 (i-1) (List.mem_range.mpr (by omega))
    rwa [Nat.sub_add_cancel hi] at hu
  constructor
  · apply Classical.byContradiction
    intro hn
    refine no ⟨tinta19, hc, ?_⟩
    intro r h
    exact (testigo19.2.1 r ((exacto r).mpr (hr r h))).1.resolve_right fun he => hn ⟨r,h,he⟩
  · apply Classical.byContradiction
    intro hn
    refine no ⟨fun i => tinta19 (80-i), fun i hi hj => hc _ (by omega) (by omega), ?_⟩
    intro r h
    exact (testigo19.2.1 r ((exacto r).mpr (hr r h))).2.resolve_right fun he => hn ⟨r,h,he⟩

#print axioms testigo19
#print axioms dosFilas19
#print axioms verificadas
#print axioms separadas
#print axioms corte
#print axioms alternativas

#print axioms recuento
#print axioms sinRepetir
#print axioms exacto
end Erdos160.Causas
