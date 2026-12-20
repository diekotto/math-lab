module

public import Erdos160.Ausencias

@[expose] public section
namespace Erdos160.Fronteras
open Hueco

/-- Longitudes izquierda y derecha, y cifras con un cero en el hueco. -/
abbrev Fila := Nat × Nat × Nat

def tabla : Nat → List Fila
  | 0 => [(0, 0, 0)]
  | 1 => [(3, 2, 0)]
  | 2 => [(3, 2, 0)]
  | 3 => [(6, 6, 12200110221),
          (9, 4, 1021022100221),
          (10, 1, 221012012100),
          (12, 0, 2210120121000)]
  | 4 => [(12, 12, 12230013120231300122300),
          (15, 10, 122312313001202230131002),
          (16, 9, 123203211020330232110302),
          (17, 7, 2010223132001303202132100),
          (18, 6, 3201021020332110330202110),
          (19, 4, 1223110203312130001032),
          (20, 2, 1023120331012230201010),
          (21, 1, 1312302133010223121000),
          (22, 0, 11302012133201213320100)]
  | 5 => [(20, 19, 3220301423140141032202040144323014432010),
          (22, 18, 123132401043241422030331041422314240210),
          (23, 17, 122342413321140024033034241012314001431),
          (24, 16, 120034142321334001402202210314033240213),
          (25, 13, 1210342231440103122314404430203312201),
          (26, 12, 1232010343201140423423210104024030431),
          (27, 11, 12311244034320042231143100003432124123),
          (28, 9, 34002431220103431440221013340441322100),
          (29, 8, 1022134023210132344211341003000214232),
          (30, 7, 1021134023243202110442334010300411232),
          (31, 5, 102324340013123244010231432423001021),
          (32, 3, 131023421040313402210144234312100100),
          (33, 2, 1232011433242040114323020132140004),
          (34, 1, 201224314403011243122040332431120100),
          (35, 0, 120240113411202443002321344132021000)]
  | 6 => [(30, 29, 12132344503011523254054245311001214325045323151030423450205),
          (32, 27, 12034113505224104131022533053440440521201253320054145340131),
          (33, 26, 12023455104155233423110201501525040340334201505211354412142),
          (35, 24, 12230204432524541150353102433200410015524345013224341301145),
          (37, 22, 12231300210445354254120133503025514104402300152335023415421),
          (38, 20, 123244352324451005113032432455241150011203220535443014034),
          (39, 19, 123143452235105451012003534412234325000015451234315320521),
          (40, 18, 1213345342151022353441500454110322132500035514401022413224),
          (41, 15, 1230042415135433500125004541513243320410200424151354332),
          (42, 14, 1213324011255024430551330112404502243235033250105125442),
          (44, 13, 112345123520305354402124355131031012440245505532033210201),
          (45, 9, 12134230405451142251233543040525113001324450304054511),
          (47, 8, 1021322040152145430351125205044233411033502511002524533),
          (48, 7, 121330425542300411351124255344032050113242135504503204),
          (49, 5, 102132454355202310411255345403321204113521523040032523),
          (50, 4, 12132435504452151241230325540301143050314223524005211),
          (51, 3, 102321341550445325234231013554010224105012433153400522),
          (53, 1, 121034540123120335413100452502213354301412205251031304)]
  | _ => []

def Cabe (k x y : Nat) : Prop :=
  ∃ q ∈ tabla k, x ≤ q.1 ∧ y ≤ q.2.1

def Posible (k x y : Nat) : Prop :=
  ∃ c, Admite (x+1+y) k (x+1) c

theorem recorte {k x y a b : Nat} (h : Posible k x y) (ha : a ≤ x) (hb : b ≤ y) :
    Posible k a b := by
  obtain ⟨c,hc⟩ := h
  exact ⟨_, Hueco.recortar (s := x-a) hc (by omega) (by omega)⟩

theorem orientar {k n t : Nat} (hk : k ≤ 6) (ht : 1 ≤ t) (hn : t ≤ n) :
    (∃ c, Admite n k t c) ↔ Posible k (max (t-1) (n-t)) (min (t-1) (n-t)) := by
  unfold Posible
  rw [show max (t-1) (n-t)+1+min (t-1) (n-t) = n by omega]
  by_cases e : n-t ≤ t-1
  · rw [show max (t-1) (n-t)+1 = t by omega]
  rw [show max (t-1) (n-t)+1 = n+1-t by omega]
  constructor
  · rintro ⟨c,h⟩
    exact ⟨_,invertirHasta hk h hn⟩
  · rintro ⟨c,h⟩
    have := invertirHasta hk h (by omega)
    rw [show n+1-(n+1-t) = t by omega] at this
    exact ⟨_,this⟩

abbrev Certificado (k : Nat) (q : Fila) : Prop :=
  let n := q.1+1+q.2.1
  let w := Ausencias.leer n q.2.2 false
  Test n (q.1+1) w ∧
    ∀ i ∈ List.range n, i ≠ q.1 → w (i+1) < k

set_option maxHeartbeats 1500000 in
theorem testigos : ∀ k ∈ [0,1,2,3,4,5,6], ∀ q ∈ tabla k, Certificado k q := by
  simp only [tabla, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

theorem construir {k x y : Nat} (hk : k ≤ 6) (h : Cabe k x y) : Posible k x y := by
  obtain ⟨q,hq,hx,hy⟩ := h
  have hm : k ∈ [0,1,2,3,4,5,6] := by simp; omega
  obtain ⟨ht,hc⟩ := testigos k hm q hq
  apply recorte _ hx hy
  refine ⟨_,?_,(testigo ht).2⟩
  intro i hi hin ne
  simpa only [Nat.sub_add_cancel hi] using hc (i-1) (List.mem_range.mpr (by omega)) (by omega)

/-- Primer par rechazado en cada escalón del dominio x ≥ y. -/
def borde : Nat → List Fila → List (Nat × Nat)
  | a, [] => [(a,0)]
  | a, (u,v,_)::qs =>
    let resto := borde (u+1) qs
    if u ≤ v then resto else (max a (v+1),v+1)::resto

theorem cubrir {x y : Nat} (h : y ≤ x) (lista : List Fila) (a : Nat) (ha : a ≤ x) :
    (∃ q ∈ lista, x ≤ q.1 ∧ y ≤ q.2.1) ∨ (∃ z ∈ borde a lista, z.1 ≤ x ∧ z.2 ≤ y) := by
  induction lista generalizing a with
  | nil => exact .inr ⟨(a,0),by simp [borde],ha,Nat.zero_le _⟩
  | cons q qs ih =>
    obtain ⟨u,v,w⟩ := q
    by_cases hx : x ≤ u
    · by_cases hy : y ≤ v
      · exact .inl ⟨_,List.mem_cons_self,hx,hy⟩
      · exact .inr ⟨(max a (v+1),v+1),by simp [borde, show ¬u ≤ v by omega],
          show max a (v+1) ≤ x by omega,show v+1 ≤ y by omega⟩
    rcases ih (u+1) (by omega) with ⟨q,hq,h1,h2⟩ | ⟨z,hz,h1,h2⟩
    · exact .inl ⟨q,List.mem_cons_of_mem _ hq,h1,h2⟩
    · refine .inr ⟨z,?_,h1,h2⟩
      simp only [borde]
      split
      · exact hz
      · exact List.mem_cons_of_mem _ hz

/-- Las 48 exclusiones que se comprueban fuera de Lean. -/
def Exclusiones : Prop :=
  ∀ k, 3 ≤ k → k ≤ 6 → ∀ z ∈ borde 0 (tabla k), ¬ Posible k z.1 z.2

theorem cantidad : (([3,4,5,6] : List Nat).map (fun k => (borde 0 (tabla k)).length)) =
    [4,9,16,19] := by decide +kernel

theorem dosColores : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2, ∀ c ∈ List.range 2, ∀ d ∈ List.range 2,
    ¬ 3 ≤ [a,b,c,d].eraseDups.length := by decide +kernel

theorem excluir {k : Nat} (h : Exclusiones) (hk : k ≤ 6) {z : Nat × Nat}
    (hz : z ∈ borde 0 (tabla k)) : ¬ Posible k z.1 z.2 := by
  by_cases h3 : 3 ≤ k
  · exact h k h3 hk z hz
  by_cases h0 : k = 0
  · subst k
    simp [tabla, borde] at hz
    subst z
    rintro ⟨c,hc⟩
    exact Nat.not_lt_zero (c 1) (hc.1 1 (by decide) (by decide) (by decide))
  have b : borde 0 (tabla k) = [(3,3),(4,0)] := by
    rcases (show k = 1 ∨ k = 2 by omega) with rfl | rfl <;> decide
  rw [b] at hz
  rintro ⟨c,hc⟩
  have pocas (j : Nat) (a : 1 ≤ j) (u : j ≤ z.1+1+z.2) (e : j ≠ z.1+1) :
      c j ∈ List.range 2 := List.mem_range.mpr (Nat.lt_of_lt_of_le (hc.1 j a u e) (by omega))
  have fila (d : Nat) (h1 : 1 ≤ d) (hu : 1+3*d ≤ z.1+1+z.2)
      (e : 1 ≠ z.1+1) (e1 : 1+d ≠ z.1+1) (e2 : 1+2*d ≠ z.1+1) (e3 : 1+3*d ≠ z.1+1) :
      False := dosColores _ (pocas _ (by decide) (by omega) e) _ (pocas _ (by omega) (by omega) e1)
      _ (pocas _ (by omega) (by omega) e2) _ (pocas _ (by omega) hu e3)
      (hc.2 1 d (by decide) h1 hu e e1 e2 e3)
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hz
  rcases hz with rfl | rfl
  · apply fila 2 <;> decide
  · apply fila 1 <;> decide

theorem criterio {k n t : Nat} (h : Exclusiones) (hk : k ≤ 6) (ht : 1 ≤ t) (hn : t ≤ n) :
    (∃ c, Admite n k t c) ↔ Cabe k (max (t-1) (n-t)) (min (t-1) (n-t)) := by
  rw [orientar hk ht hn]
  refine ⟨?_,construir hk⟩
  intro hp
  rcases cubrir (x := max (t-1) (n-t)) (y := min (t-1) (n-t)) (by omega)
      (tabla k) 0 (Nat.zero_le _) with ok | ⟨z,hz,hx,hy⟩
  · exact ok
  · exact False.elim (excluir h hk hz (recorte hp hx hy))

def Basta (n t k : Nat) : Prop :=
  7 ≤ k ∨ Cabe k (max (t-1) (n-t)) (min (t-1) (n-t))

theorem suficiente {k n t : Nat} (ht : 1 ≤ t) (hn : t ≤ n) (hb : n ≤ 79)
    (h : Basta n t k) : ∃ c, Admite n k t c := by
  by_cases hk : 7 ≤ k
  · obtain ⟨c,hcol,hc⟩ := sinUnPunto t ht (by omega)
    exact ⟨c,fun i a b _ => Nat.lt_of_lt_of_le (hcol _ a (by omega)) hk,
      fun i d a b e => hc i d a b (by omega)⟩
  exact (orientar (by omega) ht hn).mpr (construir (by omega) (h.resolve_left hk))

theorem clasificar {n t : Nat} (h : Exclusiones) (ht : 1 ≤ t) (hn : t ≤ n) (hb : n ≤ 79)
    (k : Nat) : (∃ c, Admite n k t c) ↔ Basta n t k := by
  refine ⟨fun hp => ?_,suficiente ht hn hb⟩
  by_cases hk : 7 ≤ k
  · exact .inl hk
  · exact .inr ((criterio h (by omega) ht hn).mp hp)

#print axioms criterio
#print axioms suficiente
#print axioms clasificar
#print axioms testigos
#print axioms construir
#print axioms cubrir
#print axioms cantidad

end Erdos160.Fronteras
