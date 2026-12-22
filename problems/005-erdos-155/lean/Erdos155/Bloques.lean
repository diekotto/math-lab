module
public import Erdos155.Rangos

@[expose] public section
namespace Erdos155.Rangos

private def bloque (a j : Nat) := (List.range' a a).map fun d => (d,j)

private def bloques (T : Nat) : Nat → List (Nat × Nat)
  | 0 => []
  | i+1 => bloques T i ++ bloque (2^i) (T / 2^i)

private theorem suma (a n : Nat) :
    2*(List.range' a n).sum + n = 2*a*n + n*n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range'_1_concat,List.sum_append,List.sum_singleton]
    grind only

private theorem indices (T n : Nat) :
    (bloques T n).map Prod.fst = List.range' 1 (2^n-1) := by
  induction n with
  | zero => simp [bloques]
  | succ n ih =>
    rw [bloques,List.map_append,ih]
    simp only [bloque,List.map_map,Function.comp_def,List.map_id_fun']
    have p := Nat.two_pow_pos n
    have e := List.range'_append (s:=1) (m:=2^n-1) (n:=2^n) (step:=1)
    rw [show 1+1*(2^n-1)=2^n by omega, show 2^n-1+2^n=2^(n+1)-1 by
      rw [Nat.pow_succ]; omega] at e
    exact e

private theorem producto {i u : Nat} (hi : i ≤ u) :
    4^u / 2^i * 2^i = 4^u ∧ 2^i ≤ 4^u / 2^i := by
  have eq : 4^u = 2^(2*u) := (Nat.pow_mul 2 2 u).symm
  have m : 4^u / 2^i * 2^i = 4^u :=
    Nat.div_mul_cancel (by rw [eq]; exact Nat.pow_dvd_pow _ (by omega))
  refine ⟨m, Nat.le_of_mul_le_mul_right ?_ (Nat.two_pow_pos i)⟩
  rw [m,eq,← Nat.pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

private theorem datosBloque (a j : Nat) (h : Nat → Nat) (p : a ≤ j) :
    cantidad (bloque a j) + (List.range' a a).sum = a * (2*j) ∧
    coste h (bloque a j) = (List.range' a a).sum * h j := by
  have e : ∀ x ∈ List.range' a a, x < 2*j := by
    intro x hx
    have := List.mem_range'_1.mp hx
    omega
  unfold cantidad coste bloque
  simp only [List.map_map,Function.comp_def]
  have len := List.length_range' (s:=a) (n:=a) (step:=1)
  generalize List.range' a a = l at *
  rw [← len]
  clear len
  induction l with
  | nil => simp
  | cons d l ih =>
    have := e d (by simp)
    obtain ⟨eq,c⟩ := ih (fun x hx => e x (by simp [hx]))
    simp only [List.map_cons,List.sum_cons,List.length_cons,Nat.add_mul,c]
    rw [Nat.one_mul]
    exact ⟨by omega,True.intro⟩

private theorem validas {u n : Nat} (p : n ≤ u) : Validas (4^u) (bloques (4^u) n) := by
  refine ⟨by rw [indices]; exact List.nodup_range', ?_⟩
  induction n with
  | zero => simp [bloques]
  | succ n ih =>
    intro w hw
    rw [bloques] at hw
    rcases List.mem_append.mp hw with hx|hx
    · exact ih (by omega) w hx
    · obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hx
      have := List.mem_range'_1.mp hd
      have := Nat.two_pow_pos n
      have := (producto (show n ≤ u by omega)).2
      exact ⟨by dsimp; omega, by dsimp; omega, Nat.div_le_self _ _⟩

def gasto (T : Nat) (h : Nat → Nat) : Nat → Nat
  | 0 => 0
  | i+1 => gasto T h i + 2^i * 2^i * h (T / 2^i)

private theorem totales {u n : Nat} (p : n ≤ u) (h : Nat → Nat) :
    2*cantidad (bloques (4^u) n) + 2^n*2^n = 4*n*4^u + 2^n ∧
    2*coste h (bloques (4^u) n) ≤ 3*gasto (4^u) h n := by
  induction n with
  | zero => simp [bloques,cantidad,coste,gasto]
  | succ n ih =>
    obtain ⟨len,le⟩ := ih (by omega)
    obtain ⟨mul,hi⟩ := producto (show n ≤ u by omega)
    obtain ⟨eq,c⟩ := datosBloque _ _ h hi
    have d := suma (2^n) (2^n)
    have ca (l r : List Fila) : cantidad (l++r) = cantidad l + cantidad r := by simp [cantidad]
    have co (l r : List Fila) : coste h (l++r) = coste h l + coste h r := by simp [coste]
    rw [bloques,ca,co,gasto,c,Nat.pow_succ]
    constructor
    · grind only
    · have dd : 2*(List.range' (2^n) (2^n)).sum ≤ 3*(2^n*2^n) := by
        grind only
      have more := Nat.mul_le_mul_right (h (4^u / 2^n)) dd
      rw [Nat.mul_assoc,Nat.mul_assoc 3] at more
      rw [Nat.mul_add,Nat.mul_add 3]
      exact Nat.add_le_add le more

theorem sumaBloques {u : Nat} (pu : 1 ≤ u) {h : Nat → Nat}
    (cota : ∀ filas, Validas (4^u) filas →
      (2*cantidad filas) * (2*cantidad filas+1) ≤ 4*coste h filas) :
    ((4*u-1)*4^u)^2 < 6*gasto (4^u) h u := by
  obtain ⟨len,le⟩ := totales (Nat.le_refl u) h
  have base : 2^u*2^u = 4^u := (Nat.mul_pow 2 2 u).symm
  rw [base] at len
  have pos := Nat.two_pow_pos u
  have lo : (4*u-1)*4^u < 2*cantidad (bloques (4^u) u) := by
    have ge : 4^u ≤ 4*u*4^u := Nat.le_mul_of_pos_left _ (by omega)
    rw [Nat.sub_mul,Nat.one_mul]; omega
  have c := cota _ (validas (Nat.le_refl u))
  have a := Nat.mul_self_le_mul_self (show (4*u-1)*4^u+1 ≤ _ from lo)
  rw [Nat.succ_mul, Nat.mul_succ] at a
  rw [Nat.pow_two]
  rw [Nat.mul_succ] at c
  omega

theorem existeBloque {u : Nat} (pu : 1 ≤ u) {h : Nat → Nat}
    (suma : ((4*u-1)*4^u)^2 < 6*gasto (4^u) h u) :
    ∃ i < u, let j := 4^u / 2^i
             (4*u-1)^2*j^2 < 6*u*h j := by
  apply Classical.byContradiction
  intro no
  have pref (n : Nat) (pn : n ≤ u) :
      6*u*gasto (4^u) h n ≤ n*((4*u-1)*4^u)^2 := by
    induction n with
    | zero => simp [gasto]
    | succ n ih =>
      have c : 6*u*h (4^u / 2^n) ≤ (4*u-1)^2*(4^u / 2^n)^2 :=
        Nat.le_of_not_gt (fun e => no ⟨n,pn,e⟩)
      have next := Nat.mul_le_mul_right (2^n * 2^n) c
      have mul := (producto (show n ≤ u by omega)).1
      rw [gasto,Nat.mul_add,Nat.succ_mul n]
      apply Nat.add_le_add (ih (by omega))
      rw [← Nat.pow_two, Nat.mul_assoc ((4*u-1)^2), ← Nat.mul_pow, mul,
        ← Nat.mul_pow] at next
      rw [Nat.mul_assoc (6*u), Nat.mul_comm (h _), Nat.pow_two (2^n)] at next
      exact next
  have a := pref u (Nat.le_refl u)
  rw [Nat.mul_comm 6 u,Nat.mul_assoc] at a
  exact Nat.not_lt_of_ge (Nat.le_of_mul_le_mul_left a pu) suma


def hiperbola (T S D : Nat) :=
  (List.range' 1 D).map fun d => (d, min T (S / d))

theorem validaHiperbola {T S D : Nat} (tope : D ≤ T) (base : D*D ≤ S) :
    Validas T (hiperbola T S D) := by
  refine ⟨?_,?_⟩
  · simp only [hiperbola,List.map_map,Function.comp_def,List.map_id_fun']
    exact List.nodup_range'
  · intro w hw
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hw
    have := List.mem_range'_1.mp hd
    have p : d ≤ min T (S/d) := by
      exact Nat.le_min.mpr ⟨by omega, (Nat.le_div_iff_mul_le (by omega)).mpr
        (Nat.le_trans (Nat.mul_self_le_mul_self (by omega)) base)⟩
    exact ⟨by dsimp; omega, by dsimp; omega, Nat.min_le_left _ _⟩

private theorem compara {h : Nat → Nat} {u v : Nat} {l : List Fila}
    (c : ∀ w ∈ l, v * h w.2 ≤ u * w.2^2) :
    v * coste h l ≤ u * coste (fun j => j^2) l := by
  induction l with
  | nil => simp [coste]
  | cons w l ih =>
    have e := Nat.mul_le_mul_left w.1 (c w (by simp))
    have r := ih (fun x hx => c x (by simp [hx]))
    rw [Nat.mul_left_comm, Nat.mul_left_comm w.1 u] at e
    simp only [coste,List.map_cons,List.sum_cons,Nat.mul_add] at r ⊢
    exact Nat.add_le_add e r

theorem existeRango {h : Nat → Nat} {filas : List Fila}
    (pos : 0 < cantidad filas) (p : 0 < coste (fun j => j^2) filas)
    (c : (2*cantidad filas) * (2*cantidad filas+1) ≤ 4*coste h filas) :
    ∃ w ∈ filas, (cantidad filas)^2*w.2^2 < coste (fun j => j^2) filas * h w.2 := by
  apply Classical.byContradiction
  intro no
  have a : ∀ w ∈ filas, coste (fun j => j^2) filas * h w.2 ≤ cantidad filas ^ 2 * w.2^2 :=
    fun w hw => Nat.le_of_not_gt (fun e => no ⟨w,hw,e⟩)
  have m := compara a
  rw [Nat.mul_comm (cantidad filas ^ 2)] at m
  have b := Nat.le_of_mul_le_mul_left m (by omega)
  rw [Nat.pow_two] at b
  rw [Nat.mul_succ,Nat.mul_mul_mul_comm] at c
  omega

end Erdos155.Rangos
