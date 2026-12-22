module
public import Erdos155.Cobertura
public import Erdos155.Datos
public import Erdos155.Ausencia
public import Erdos155.Bloques

@[expose] public section
namespace Erdos155

def Fallo (n : Nat) := 1 ≤ n ∧ F n + 2 ≤ F (n+3)

structure Final (n m : Nat) : Prop where
  tam : 3 ≤ m
  ant : J (m-1) = n+1
  ult : J m = n+3

theorem fallo_iff (n : Nat) : Fallo n ↔ ∃ m, Final n m := by
  constructor
  · rintro ⟨pos,salto⟩
    have base : J 1 ≤ 1 := testigo (fun _ => 0) (by decide)
    have uno := umbral.mp (Nat.le_trans base pos)
    have a : ¬ J (F n+2-1) ≤ n := fun le => by have := umbral.mp le; omega
    have b := umbral.mpr salto
    have c := dos (F n+2) (by omega)
    exact ⟨F n+2,by constructor <;> omega⟩
  · rintro ⟨m,h⟩
    have lo := indice (m-1)
    have f : ¬ m-1 ≤ F n := fun le => by have := umbral.mpr le; have := h.ant; omega
    have g := umbral.mp (Nat.le_of_eq h.ult)
    have := h.tam
    have := h.ant
    exact ⟨by omega,by omega⟩

private theorem mono {i j : Nat} (h : i ≤ j) : J i ≤ J j := by
  rcases Nat.eq_or_lt_of_le h with e|lt
  · exact e ▸ Nat.le_refl _
  · exact Nat.le_of_lt (anterior lt)

private theorem ancho (m : Nat) (hm : 5 ≤ m) : J (m-2) + 5 ≤ J m := by
  obtain ⟨a,b,h,l,r⟩ := extremos m 2 hm
  have := h.origen
  have := h.huecos (by decide)
  have := h.izq.crece 1 2 (by decide) (by decide)
  have := h.der.crece 1 2 (by decide) (by decide)
  have := h.izq.unica 0 1 1 2 (by decide) (by decide) (by decide) (by decide)
  have := h.der.unica 0 1 1 2 (by decide) (by decide) (by decide) (by decide)
  have := h.disj 0 2 0 2 (by decide) (by decide) (by decide) (by decide)
  have := h.disj 0 1 1 2 (by decide) (by decide) (by decide) (by decide)
  have := h.disj 1 2 0 1 (by decide) (by decide) (by decide) (by decide)
  have := h.disj 0 1 0 2 (by decide) (by decide) (by decide) (by decide)
  have := h.disj 0 2 0 1 (by decide) (by decide) (by decide) (by decide)
  have := l 2 (by decide)
  have := r 2 (by decide)
  omega

private theorem indices {n m k j : Nat} (h : Final n m) (g : Final k j)
    (lt : n < k) : m+2 ≤ j := by
  have := h.ult
  have := g.ult
  have := h.ant
  have := g.ant
  have := h.tam
  have mj : m < j := Nat.lt_of_not_ge fun ge => by have := mono ge; omega
  by_cases e : j = m+1
  · have jj : 5 ≤ j := by
      by_cases hj : j ≤ 7
      · have := bajos j (by omega) hj; omega
      · omega
    have c := ancho j jj
    rw [show j-2 = m-1 by omega] at c
    rw [show j-1 = m by omega] at *
    omega
  · omega

private theorem aplica {n m k j r d : Nat} (h : Final n m) (g : Final k j)
    (hr : 1 ≤ r) (hj : 2*r+1 ≤ j) (sep : m+r ≤ j+1)
    (ok : excluye r d = true) : n + d ≤ k + 1 := by
  have := g.ant
  have := g.ult
  obtain ⟨a,b,hp,l,u,ha,hb⟩ := orienta j r hr hj (by omega)
  have := mono (show m-1 ≤ j-r by omega)
  have := h.ant
  have := l r (Nat.le_refl _)
  have := u r (Nat.le_refl _)
  apply Nat.le_of_not_gt
  intro gt
  exact contra hp hr ha hb (by omega) (by omega) ok

theorem dos_fallos {n k : Nat} (f : Fallo n) (g : Fallo k) (lt : n < k) :
    n + 12 ≤ k := by
  obtain ⟨m,h⟩ := (fallo_iff n).mp f
  obtain ⟨j,u⟩ := (fallo_iff k).mp g
  have := indices h u lt
  have := h.tam
  have hj : 7 ≤ j := by
    by_cases small : j ≤ 7
    · have := bajos j (by omega) small
      have := u.ant
      have := u.ult
      omega
    · omega
  have := aplica h u (by decide) (by omega) (by omega) cuatro
  omega

theorem tres_fallos {n k l : Nat} (f : Fallo n) (g : Fallo k) (t : Fallo l)
    (nk : n < k) (kl : k < l) : n + 35 ≤ l := by
  obtain ⟨m,h⟩ := (fallo_iff n).mp f
  obtain ⟨j,u⟩ := (fallo_iff k).mp g
  obtain ⟨i,w⟩ := (fallo_iff l).mp t
  have := indices h u nk
  have := indices u w kl
  have := h.tam
  by_cases hi : 11 ≤ i
  · have := aplica h w (by decide) hi (by omega) seis
    omega
  · have ocho : 8 ≤ j := by
      by_cases small : j ≤ 7
      · have := bajos j (by omega) small
        have := u.ant
        have := u.ult
        omega
      · omega
    have tres : m = 3 := by
      by_cases ge : 4 ≤ m
      · have := bajos m ge (by omega)
        have := h.ant
        have := h.ult
        omega
      · omega
    have := mono (show m ≤ 3 by omega)
    have c : J 3 ≤ 4 := testigo (fun z => [0,1,3][z]!) (by decide +kernel)
    have d : 46 ≤ J 10 := contar 10 (by decide)
    have := mono (show 10 ≤ i by omega)
    have := h.ult
    have := w.ult
    omega

theorem ventanas {n : Nat}
    (hn : (586 ≤ n ∧ n ≤ 674) ∨ (681 ≤ n ∧ n ≤ 723) ∨ (748 ≤ n ∧ n ≤ 773) ∨
      (785 ≤ n ∧ n ≤ 825) ∨ (860 ≤ n ∧ n ≤ 878) ∨ (988 ≤ n ∧ n ≤ 991) ∨
      (1006 ≤ n ∧ n ≤ 1050) ∨ (1100 ≤ n ∧ n ≤ 1111) ∨ (1147 ≤ n ∧ n ≤ 1173) ∨
      (1283 ≤ n ∧ n ≤ 1304) ∨ (1306 ≤ n ∧ n ≤ 1372) ∨ (1398 ≤ n ∧ n ≤ 1441) ∨
      (1508 ≤ n ∧ n ≤ 1513) ∨ (1704 ≤ n ∧ n ≤ 1738) ∨ (1805 ≤ n ∧ n ≤ 1817) ∨
      (1888 ≤ n ∧ n ≤ 1897) ∨ (1959 ≤ n ∧ n ≤ 1979) ∨ (2374 ≤ n ∧ n ≤ 2418)) :
    F (n+3) ≤ F n + 1 := by
  have paso (m : Nat) (u : J m ≤ n) (l : n+3 < J (m+2)) : F (n+3) ≤ F n + 1 := by
    have := umbral.mp u
    have : ¬ m+2 ≤ F (n+3) := fun le => Nat.not_le_of_lt l (umbral.mpr le)
    omega
  rcases hn with h|h|h|h|h|h|h|h|h|h|h|h|h|h|h|h|h|h
  · by_cases c : 624 ≤ n
    · exact paso 29 (Nat.le_trans sup29 c) (Nat.lt_of_lt_of_le (by omega) inf31)
    · exact paso 28 (Nat.le_trans sup28 h.1) (Nat.lt_of_lt_of_le (by omega) inf30)
  · exact paso 30 (Nat.le_trans sup30 h.1) (Nat.lt_of_lt_of_le (by omega) inf32)
  · exact paso 31 (Nat.le_trans sup31 h.1) (Nat.lt_of_lt_of_le (by omega) inf33)
  · exact paso 32 (Nat.le_trans sup32 h.1) (Nat.lt_of_lt_of_le (by omega) inf34)
  · exact paso 33 (Nat.le_trans sup33 h.1) (Nat.lt_of_lt_of_le (by omega) inf35)
  · exact paso 35 (Nat.le_trans sup35 h.1) (Nat.lt_of_lt_of_le (by omega) inf37)
  · exact paso 36 (Nat.le_trans sup36 h.1) (Nat.lt_of_lt_of_le (by omega) inf38)
  · exact paso 37 (Nat.le_trans sup37 h.1) (Nat.lt_of_lt_of_le (by omega) inf39)
  · exact paso 38 (Nat.le_trans sup38 h.1) (Nat.lt_of_lt_of_le (by omega) inf40)
  · exact paso 40 (Nat.le_trans sup40 h.1) (Nat.lt_of_lt_of_le (by omega) inf42)
  · exact paso 41 (Nat.le_trans sup41 h.1) (Nat.lt_of_lt_of_le (by omega) inf43)
  · exact paso 42 (Nat.le_trans sup42 h.1) (Nat.lt_of_lt_of_le (by omega) inf44)
  · exact paso 43 (Nat.le_trans sup43 h.1) (Nat.lt_of_lt_of_le (by omega) inf45)
  · exact paso 46 (Nat.le_trans sup46 h.1) (Nat.lt_of_lt_of_le (by omega) inf48)
  · exact paso 47 (Nat.le_trans sup47 h.1) (Nat.lt_of_lt_of_le (by omega) inf49)
  · exact paso 48 (Nat.le_trans sup48 h.1) (Nat.lt_of_lt_of_le (by omega) inf50)
  · exact paso 49 (Nat.le_trans sup49 h.1) (Nat.lt_of_lt_of_le (by omega) inf51)
  · exact paso 54 (Nat.le_trans sup54 h.1) (Nat.lt_of_lt_of_le (by omega) inf56)

theorem frontera : Fallo 585 ↔ J 28 = 586 ∧ J 29 = 588 := by
  rw [fallo_iff]
  constructor
  · rintro ⟨m,h⟩
    have := h.ant
    have := h.ult
    have e : m = 29 := by
      by_cases small : m ≤ 28
      · have := mono small
        have := sup28
        omega
      · by_cases big : 30 ≤ m
        · have := mono big
          have := inf30
          omega
        · omega
    subst m
    exact ⟨h.ant,h.ult⟩
  · exact fun h => ⟨29,by decide,h.1,h.2⟩

private theorem incremento {T : Nat} {N : Nat → Nat}
    (fallos : ∀ j, 1 ≤ j → j ≤ T → Fallo (N j))
    (orden : ∀ j, 1 ≤ j → j < T → N (j+1) < N j)
    (j : Nat) (lo : 1 ≤ j) (hi : j ≤ T) : F (N j)+2*j ≤ F (N 1+3) := by
  induction j with
  | zero => omega
  | succ j ih =>
    have u := fallos (j+1) (by omega) hi
    by_cases hj : j = 0
    · subst j
      exact u.2
    have sep := dos_fallos u (fallos j (by omega) (by omega)) (orden j (by omega) (by omega))
    have c : F (N (j+1)+3) ≤ F (N j) :=
      umbral.mp (Nat.le_trans (umbral.mpr (Nat.le_refl _)) (by omega))
    have := ih (by omega) (by omega)
    have := u.2
    omega

/-- N 1 es el último fallo, N j el j-ésimo empezando por el final. -/
theorem escalas {T : Nat} {N : Nat → Nat}
    (fallos : ∀ j, 1 ≤ j → j ≤ T → Fallo (N j))
    (orden : ∀ j, 1 ≤ j → j < T → N (j+1) < N j)
    (largo : 4*T ≤ F (N 1+3)+1)
    {filas : List (Nat × Nat)} (ok : Rangos.Validas T filas) :
    (2*Rangos.cantidad filas) * (2*Rangos.cantidad filas+1) ≤
      4*Rangos.coste (fun j => N 1+2 - N j) filas := by
  by_cases cero : T = 0
  · cases filas with
    | nil => simp [Rangos.cantidad]
    | cons w ws =>
      obtain ⟨_,_,_⟩ := ok.2 w (by simp)
      omega
  let m := F (N 1+3)
  obtain ⟨a,b,par,l,u⟩ := extremos m (2*T-1) (by unfold m; omega)
  have lim {x : Nat → Nat} (hx : Limite m (2*T-1) x)
      (j : Nat) (lo : 1 ≤ j) (hi : j ≤ T) : x (2*j-1) ≤ N 1+2 - N j := by
    have inc : F (N j)+2*j ≤ m := incremento fallos orden j lo hi
    have corte := hx (2*j-1) (by omega)
    have base : J m ≤ N 1+3 := umbral.mpr (Nat.le_refl _)
    have ant : ¬ J (m-(2*j-1)) ≤ N j := fun le => by have := umbral.mp le; omega
    omega
  exact Rangos.cotas par (by omega) (lim l) (lim u) ok

theorem escalasMitad {t : Nat} {N : Nat → Nat} (pos : 1 ≤ t)
    (fallos : ∀ j, 1 ≤ j → j ≤ t → Fallo (N j))
    (orden : ∀ j, 1 ≤ j → j < t → N (j+1) < N j)
    {filas : List (Nat × Nat)} (ok : Rangos.Validas ((t+1)/2) filas) :
    (2*Rangos.cantidad filas) * (2*Rangos.cantidad filas+1) ≤
      4*Rangos.coste (fun j => N 1+2 - N j) filas := by
  have := incremento fallos orden t pos (Nat.le_refl _)
  have uno : 1 ≤ F (N t) := umbral.mp (Nat.le_trans
    (testigo (m := 1) (n := 1) (fun _ => 0) (by decide)) (fallos t pos (Nat.le_refl _)).1)
  exact escalas (fun i a b => fallos i a (by omega))
    (fun i a b => orden i a (by omega)) (by omega) ok

theorem tramos25y100 {t : Nat} {N : Nat → Nat} (ht : 199 ≤ t)
    (fallos : ∀ j, 1 ≤ j → j ≤ t → Fallo (N j))
    (orden : ∀ j, 1 ≤ j → j < t → N (j+1) < N j) :
    1018586 ≤ 85*(N 1+2-N 25) + 6*(N 1+2-N 100) := by
  let filas : List (Nat × Nat) := [(1,100),(2,100),(3,100),(4,25),(5,25),(6,25),(7,25),
    (8,25),(9,25),(10,25),(11,25),(12,25),(13,25)]
  have f : Rangos.Validas 100 filas := by unfold Rangos.Validas filas; decide +kernel
  have g : Rangos.Validas ((t+1)/2) filas := by
    refine ⟨f.1,fun w hw => ?_⟩
    obtain ⟨i,j,k⟩ := f.2 w hw
    exact ⟨i,j,by omega⟩
  have c := escalasMitad (by omega) fallos orden g
  simp [Rangos.cantidad,Rangos.coste,filas] at c
  omega

/-- Una desigualdad para todas las colas de tamaños 4^u / 2^i, 0 ≤ i < u. -/
theorem sumaGeometrica {u t : Nat} {N : Nat → Nat} (pu : 1 ≤ u) (ht : 2*4^u ≤ t+1)
    (fallos : ∀ j, 1 ≤ j → j ≤ t → Fallo (N j))
    (orden : ∀ j, 1 ≤ j → j < t → N (j+1) < N j) :
    ((4*u-1)*4^u)^2 < 6*Rangos.gasto (4^u) (fun j => N 1 + 2 - N j) u := by
  apply Rangos.sumaBloques pu
  intro filas ok
  have pos : 0 < 4^u := Nat.pow_pos (by decide)
  apply escalasMitad (by omega) fallos orden
  refine ⟨ok.1,fun w hw => ?_⟩
  obtain ⟨i,j,k⟩ := ok.2 w hw
  exact ⟨i,j,by omega⟩

theorem separacionGeometrica {u t : Nat} {N : Nat → Nat} (pu : 1 ≤ u) (ht : 2*4^u ≤ t+1)
    (fallos : ∀ j, 1 ≤ j → j ≤ t → Fallo (N j))
    (orden : ∀ j, 1 ≤ j → j < t → N (j+1) < N j) :
    ∃ i < u, let j := 4^u / 2^i
             (4*u-1)^2*j^2 < 6*u*(N 1 + 2 - N j) := by
  exact Rangos.existeBloque pu (sumaGeometrica pu ht fallos orden)

/-- El parámetro S decide cuántos índices de cada salto d se usan. -/
theorem separacionHiperbola {T S D t : Nat} {N : Nat → Nat}
    (pos : 1 ≤ D) (tope : D ≤ T) (base : D*D ≤ S) (ht : 2*T ≤ t+1)
    (fallos : ∀ j, 1 ≤ j → j ≤ t → Fallo (N j))
    (orden : ∀ j, 1 ≤ j → j < t → N (j+1) < N j) :
    ∃ d ∈ List.range' 1 D,
      let j := min T (S/d)
      let filas := Rangos.hiperbola T S D
      (Rangos.cantidad filas)^2*j^2 <
        Rangos.coste (fun i => i^2) filas * (N 1 + 2 - N j) := by
  have ok := Rangos.validaHiperbola tope base
  have c := escalasMitad (by omega) fallos orden (filas := Rangos.hiperbola T S D)
    ⟨ok.1,fun w hw => by
      obtain ⟨i,j,k⟩ := ok.2 w hw
      exact ⟨i,j,by omega⟩⟩
  have e : 0 < min T (S/1) := by
    have := Nat.mul_pos pos pos
    rw [Nat.div_one]; omega
  have aux : 0 < Rangos.cantidad (Rangos.hiperbola T S D) ∧
      0 < Rangos.coste (fun i => i^2) (Rangos.hiperbola T S D) := by
    cases D with
    | zero => omega
    | succ D =>
      have := Nat.mul_pos e e
      simp only [Rangos.cantidad,Rangos.coste,Rangos.hiperbola,List.range'_succ,List.map_cons,
        List.sum_cons,Nat.one_mul,Nat.pow_two]
      omega
  obtain ⟨w,hw,mag⟩ := Rangos.existeRango aux.1 aux.2 c
  obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hw
  exact ⟨d,hd,mag⟩

theorem tramos127 {t : Nat} {N : Nat → Nat} (ht : 127 ≤ t)
    (fallos : ∀ j, 1 ≤ j → j ≤ t → Fallo (N j))
    (orden : ∀ j, 1 ≤ j → j < t → N (j+1) < N j) :
    ∃ j ∈ [12,14,16,18,21,25,32,42,64], 9*j^2 < N 1 + 2 - N j := by
  obtain ⟨d,hd,h⟩ := separacionHiperbola (T:=64) (S:=128) (D:=10)
    (by decide) (by decide) (by decide) (by omega) fallos orden
  have a : ∀ d ∈ List.range' 1 10, min 64 (128/d) ∈ [12,14,16,18,21,25,32,42,64] := by
    decide +kernel
  have b : Rangos.cantidad (Rangos.hiperbola 64 128 10) ^ 2 = 314721 := by decide +kernel
  have c : Rangos.coste (fun i => i^2) (Rangos.hiperbola 64 128 10) = 34967 := by decide +kernel
  refine ⟨_, a d hd, ?_⟩
  dsimp only at h
  rw [b,c] at h
  omega

#print axioms tramos127
#print axioms separacionHiperbola
#print axioms sumaGeometrica
#print axioms separacionGeometrica
#print axioms tramos25y100
#print axioms escalasMitad
#print axioms escalas
#print axioms maxSidon
#print axioms completo
#print axioms unoDos
#print axioms tres
#print axioms fallo_iff
#print axioms orienta
#print axioms cuatro
#print axioms seis
#print axioms contra
#print axioms dos_fallos
#print axioms tres_fallos

#print axioms cotaDual
#print axioms construye
#print axioms cota56
#print axioms inf56
#print axioms ventanas
#print axioms frontera
#print axioms noventaNueve

end Erdos155
