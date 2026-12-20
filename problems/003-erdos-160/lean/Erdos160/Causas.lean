module

public import Erdos160.Grupos

@[expose] public section
namespace Erdos160.Causas

abbrev Regla := Nat × Nat × Nat × Nat

/-- Prohibido que a y b coincidan a la vez que c y d. Para una terna se toma b = c. -/
abbrev Cumple (c : Nat → Nat) (r : Regla) : Prop :=
  c r.1 ≠ c r.2.1 ∨ c r.2.2.1 ≠ c r.2.2.2

def fila (a h : Nat) : List Regla :=
  let b := a+h
  let c := a+2*h
  let d := a+3*h
  [(a,b,b,c),(a,b,b,d),(a,c,c,d),(b,c,c,d),(a,b,c,d),(a,c,b,d),(a,d,b,c)]

def Pertenece (r : Regla) : Prop :=
  ∃ a h, 1 ≤ a ∧ 1 ≤ h ∧ a+3*h ≤ 79 ∧ r ∈ fila a h

def Posible (rs : List Regla) : Prop :=
  ∃ c : Nat → Nat, (∀ i, 1 ≤ i → i ≤ 79 → c i < 7) ∧ ∀ r ∈ rs, Cumple c r

set_option maxHeartbeats 4000000 in
theorem equivalencia (c : Nat → Nat) (hc : ∀ i, 1 ≤ i → i ≤ 79 → c i < 7) :
    Colorea 79 7 c ↔ ∀ r, Pertenece r → Cumple c r := by
  have localmente : ∀ i ∈ List.range 7, ∀ j ∈ List.range 7, ∀ k ∈ List.range 7,
      ∀ l ∈ List.range 7, (3 ≤ [i,j,k,l].eraseDups.length ↔
        (i ≠ j ∨ j ≠ k) ∧ (i ≠ j ∨ j ≠ l) ∧ (i ≠ k ∨ k ≠ l) ∧ (j ≠ k ∨ k ≠ l) ∧
        (i ≠ j ∨ k ≠ l) ∧ (i ≠ k ∨ j ≠ l) ∧ (i ≠ l ∨ j ≠ k)) := by decide +kernel
  have test (a h : Nat) (ha : 1 ≤ a) (hh : 1 ≤ h) (hs : a+3*h ≤ 79) :
      3 ≤ [c a,c (a+h),c (a+2*h),c (a+3*h)].eraseDups.length ↔
      ∀ r ∈ fila a h, Cumple c r := by
    have mem (i : Nat) (hi : 1 ≤ i) (ht : i ≤ 79) : c i ∈ List.range 7 :=
      List.mem_range.mpr (hc i hi ht)
    simpa [fila,Cumple] using localmente _ (mem _ ha (by omega)) _
      (mem (a+h) (by omega) (by omega)) _ (mem (a+2*h) (by omega) (by omega)) _
      (mem _ (by omega) hs)
  constructor
  · rintro ok r ⟨a,h,ha,hh,hs,hr⟩
    exact (test a h ha hh hs).mp (ok.2 a h ha hh hs) r hr
  · exact fun ok => ⟨hc,fun a h ha hh hs => (test a h ha hh hs).mpr
      (fun r hr => ok r ⟨a,h,ha,hh,hs,hr⟩)⟩

def clave (r : Regla) := 80*(80*(80*r.1+r.2.1)+r.2.2.1)+r.2.2.2

structure Par where
  peso : Nat
  palabra : Nat
  ida : List Nat
  vuelta : List Nat

def valor (p : Par) (i : Nat) := p.palabra / 10^(79-i) % 10
def inversa (p : Par) (i : Nat) := valor p (80-i)

abbrev Cubierta (c : Nat → Nat) (xs : List Nat) (a h : Nat) : Prop :=
  ∀ r ∈ fila a h, Cumple c r ∨ clave r ∈ xs

abbrev Verificado (p : Par) : Prop :=
  (∀ i ∈ List.range 79, valor p (i+1) < 7) ∧
  ∀ h ∈ List.range 27, h > 0 → ∀ i ∈ List.range (79-3*h),
    let a := i+1
    Grupos.tres (valor p a) (valor p (a+h)) (valor p (a+2*h)) (valor p (a+3*h)) = true ∨
      (Cubierta (valor p) p.ida a h ∧ Cubierta (inversa p) p.vuelta (80-a-3*h) h)

private theorem paso (c : Nat → Nat) (a h : Nat) (xs : List Nat)
    (ok : Grupos.tres (c a) (c (a+h)) (c (a+2*h)) (c (a+3*h)) = true) :
    Cubierta c xs a h := by
  intro r hr
  left
  simp [Grupos.tres] at ok
  simp [fila] at hr
  rcases hr with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> simp only [Cumple] <;> grind

abbrev Fija (t : Regla × Nat) : Prop :=
  let v := valor ⟨0,t.2,[],[]⟩
  (∀ i ∈ List.range 79, v (i+1) < 7) ∧
  ∀ h ∈ List.range 27, h > 0 → ∀ i ∈ List.range (79-3*h),
    let a := i+1
    Grupos.tres (v a) (v (a+h)) (v (a+2*h)) (v (a+3*h)) = true ∨
      ∀ r ∈ fila a h, Cumple v r ∨ r = t.1

theorem fija {t : Regla × Nat} (ht : Fija t)
    {rs : List Regla} (hr : ∀ r ∈ rs, Pertenece r) (no : ¬ Posible rs) : t.1 ∈ rs := by
  let v := valor ⟨0,t.2,[],[]⟩
  apply Classical.byContradiction
  intro neg
  apply no
  refine ⟨v,?_,?_⟩
  · intro i hi hj
    have b := ht.1 (i-1) (List.mem_range.mpr (by omega))
    rwa [show i-1+1 = i by omega] at b
  intro r h
  obtain ⟨a,d,ha,hd,hb,hm⟩ := hr r h
  have b := ht.2 d (List.mem_range.mpr (by omega)) hd (a-1) (List.mem_range.mpr (by omega))
  rw [show a-1+1 = a by omega] at b
  rcases b with b | b
  · exact (paso v a d [] b r hm).resolve_right (List.not_mem_nil)
  · exact (b r hm).resolve_right fun e => neg (e ▸ h)

private theorem ambos {p : Par} (hp : Verificado p) (a h : Nat)
    (ha : 1 ≤ a) (hh : 1 ≤ h) (hs : a+3*h ≤ 79) :
    Cubierta (valor p) p.ida a h ∧ Cubierta (inversa p) p.vuelta (80-a-3*h) h := by
  have t := hp.2 h (List.mem_range.mpr (by omega)) hh (a-1) (List.mem_range.mpr (by omega))
  rw [show a-1+1 = a by omega] at t
  rcases t with ok | b
  · refine ⟨paso _ _ _ _ ok, paso _ _ _ _ ?_⟩
    unfold inversa
    rw [show 80-(80-a-3*h) = a+3*h by omega,
      show 80-(80-a-3*h+h) = a+2*h by omega,
      show 80-(80-a-3*h+2*h) = a+h by omega,
      show 80-(80-a-3*h+3*h) = a by omega]
    simp [Grupos.tres] at ok ⊢
    grind
  · exact b

private theorem lee {p : Par} (hp : Verificado p) {i : Nat} (hi : 1 ≤ i)
    (hf : i ≤ 79) : valor p i < 7 := by
  have e := hp.1 (i-1) (List.mem_range.mpr (by omega))
  rwa [show i-1+1 = i by omega] at e

abbrev Entrada := Nat × Nat

def cargo (p : Nat) (ks : List Nat) : List Entrada := ks.map fun x => (x,p)
def carga (xs : List Entrada) (k : Nat) := (xs.map (fun x => if x.1 = k then x.2 else 0)).sum
def gasto (xs : List Entrada) (rs : List Regla) := (rs.map fun r => carga xs (clave r)).sum

private theorem unir (xs ys : List Entrada) (rs : List Regla) :
    gasto (xs ++ ys) rs = gasto xs rs + gasto ys rs := by
  induction rs with
  | nil => simp [gasto]
  | cons r rs ih =>
    simp only [gasto,List.map_cons,List.sum_cons] at ih ⊢
    have e : carga (xs ++ ys) (clave r) = carga xs (clave r) + carga ys (clave r) :=
      by simp [carga]
    omega

private theorem descarta {rs : List Regla} (hr : ∀ r ∈ rs, Pertenece r) (no : ¬ Posible rs)
    (c : Nat → Nat) (hc : ∀ i, 1 ≤ i → i ≤ 79 → c i < 7) (p : Nat) (ks : List Nat)
    (test : ∀ a h, 1 ≤ a → 1 ≤ h → a+3*h ≤ 79 → Cubierta c ks a h) :
    p ≤ gasto (cargo p ks) rs := by
  have mal : ∃ r ∈ rs, clave r ∈ ks := by
    apply Classical.byContradiction
    intro neg
    apply no
    refine ⟨c,hc,?_⟩
    intro r h
    obtain ⟨a,d,ha,hd,hb,hm⟩ := hr r h
    exact (test a d ha hd hb r hm).resolve_right (fun k => neg ⟨r,h,k⟩)
  obtain ⟨r,h,e⟩ := mal
  refine Nat.le_trans ?_ (Pesos.cabe _ _ (List.mem_map_of_mem (f :=
    fun r => carga (cargo p ks) (clave r)) h))
  apply Pesos.cabe
  exact List.mem_map.mpr ⟨(clave r,p),List.mem_map.mpr ⟨_,e,rfl⟩,by simp⟩

def registro (ps : List Par) : List Entrada :=
  ps.flatMap fun p => cargo p.peso p.ida ++ cargo p.peso p.vuelta

theorem inferior (ps : List Par) (hv : ∀ p ∈ ps, Verificado p)
    (rs : List Regla) (hr : ∀ r ∈ rs, Pertenece r) (no : ¬ Posible rs) :
    2*(ps.map Par.peso).sum ≤ gasto (registro ps) rs := by
  induction ps with
  | nil => simp [registro,gasto,carga]
  | cons p ps ih =>
    rw [List.forall_mem_cons] at hv
    have iz := descarta hr no (valor p) (fun _ i j => lee hv.1 i j) p.peso p.ida
      (fun a h ha hh hs => (ambos hv.1 a h ha hh hs).1)
    have de := descarta hr no (inversa p) (fun _ i j => lee hv.1 (by omega) (by omega))
      p.peso p.vuelta (by
        intro a h ha hh hs
        have r := (ambos hv.1 (80-a-3*h) h (by omega) hh (by omega)).2
        rwa [show 80-(80-a-3*h)-3*h = a by omega] at r)
    have e := ih hv.2
    rw [show registro (p::ps) = (cargo p.peso p.ida ++ cargo p.peso p.vuelta) ++ registro ps
      by simp [registro], unir, unir, List.map_cons, List.sum_cons]
    omega

/-- Separar las claves por bits. Si quedaran dos claves en un bloque, la cota
    sobre la suma del bloque seguiría valiendo para cada una de ellas. -/
def separa (xs : List Entrada) (k : Nat) (b : Bool) :=
  xs.filter fun x => (x.1.testBit k) == b

def acotada (b : Nat) : Nat → List Entrada → Bool
  | 0, xs => decide ((xs.map Prod.snd).sum ≤ b)
  | _+1, [] => true
  | k+1, xs => acotada b k (separa xs k true) && acotada b k (separa xs k false)

private theorem mantiene (xs : List Entrada) (i k : Nat) :
    carga (separa xs k (i.testBit k)) i = carga xs i := by
  induction xs with
  | nil => simp [separa]
  | cons x xs ih =>
    by_cases h : x.1 = i
    · simp [carga,separa,h] at ih ⊢
      exact ih
    · have h₀ : carga (x::xs) i = carga xs i := by simp [carga,h]
      unfold separa
      rw [List.filter_cons,h₀]
      split
      · simpa [separa,carga,h] using ih
      · exact ih

theorem cabe {b k : Nat} {xs : List Entrada} (h : acotada b k xs = true) (i : Nat) :
    carga xs i ≤ b := by
  induction k generalizing xs with
  | zero =>
    simp [acotada] at h
    apply Nat.le_trans _ h
    clear h
    induction xs with
    | nil => simp [carga]
    | cons x xs ih =>
      simp only [carga,List.map_cons,List.sum_cons] at ih ⊢
      split <;> omega
  | succ k ih =>
    cases xs with
    | nil => simp [carga]
    | cons x xs =>
      simp only [acotada,Bool.and_eq_true] at h
      rw [← mantiene _ i k]
      cases i.testBit k
      · exact ih h.2
      · exact ih h.1

theorem garantia {ps : List Par} {q b k : Nat} (hv : ∀ p ∈ ps, Verificado p)
    (hb : acotada b k (registro ps) = true) (hs : q*b < 2*(ps.map Par.peso).sum)
    (rs : List Regla) (hl : rs.length ≤ q) (hr : ∀ r ∈ rs, Pertenece r) :
    Posible rs := by
  apply Classical.byContradiction
  intro no
  have h₁ := inferior ps hv rs hr no
  have h₂ : gasto (registro ps) rs ≤ rs.length*b := by
    clear h₁ hl no hr
    induction rs with
    | nil => simp [gasto]
    | cons r rs ih =>
      simp only [gasto,List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul] at ih ⊢
      have := cabe hb (clave r)
      omega
  have := Nat.mul_le_mul_right b hl
  omega

#print axioms equivalencia
#print axioms fija
#print axioms garantia
end Erdos160.Causas
