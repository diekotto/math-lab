module
public import Erdos155.Pesos

@[expose] public section
namespace Erdos155.Rangos

/-- La fila (d,j) toma las parejas de salto d entre las primeras 2j marcas. -/
def cantidad (filas : List (Nat × Nat)) :=
  (filas.map fun w => 2*w.2 - w.1).sum

def coste (h : Nat → Nat) (filas : List (Nat × Nat)) :=
  (filas.map fun w => w.1 * h w.2).sum

def Validas (T : Nat) (filas : List (Nat × Nat)) :=
  (filas.map Prod.fst).Nodup ∧ ∀ w ∈ filas, 0 < w.1 ∧ w.1 < 2*w.2 ∧ w.2 ≤ T

private def fila (p : Nat → Nat) (w : Nat × Nat) :=
  (List.range (2*w.2-w.1)).map fun i => p (w.1+i) - p i

private theorem telescopio (p : Nat → Nat) (d l H : Nat)
    (crece : ∀ i < l, p i ≤ p (d+i)) (cota : ∀ i < d, p (l+i) ≤ H) :
    ((List.range l).map fun i => p (d+i) - p i).sum ≤ d*H := by
  have suma : ((List.range l).map fun i => p (d+i) - p i).sum +
      ((List.range l).map p).sum = ((List.range l).map fun i => p (d+i)).sum := by
    clear cota
    induction l with
    | zero => simp
    | succ l ih =>
      have := ih (fun i hi => crece i (by omega))
      have := crece l (by omega)
      simp only [List.range_succ,List.map_append,List.map_singleton,
        List.sum_append,List.sum_singleton]
      omega
  have tope : ((List.range d).map fun i => p (l+i)).sum ≤ d*H := by
    clear suma crece
    induction d with
    | zero => simp
    | succ d ih =>
      have := ih (fun i hi => cota i (by omega))
      have := cota d (by omega)
      simp only [List.range_succ,List.map_append,List.map_singleton,
        List.sum_append,List.sum_singleton,Nat.succ_mul]
      omega
  have eq := congrArg (fun (is : List Nat) => (is.map p).sum)
    (congrArg List.range (Nat.add_comm d l))
  simp only [List.range_add,List.map_append,List.map_map,Function.comp_def,List.sum_append] at eq
  omega

private theorem datos {r T : Nat} {p h : Nat → Nat} (reg : Regla (r+1) p)
    (largo : 2*T ≤ r+1) (cota : ∀ j, 1 ≤ j → j ≤ T → p (2*j-1) ≤ h j)
    {filas : List (Nat × Nat)} (ok : Validas T filas) :
    (filas.flatMap (fila p)).Nodup ∧
    (∀ x ∈ filas.flatMap (fila p), 0 < x) ∧
    (filas.flatMap (fila p)).length = cantidad filas ∧
    (filas.flatMap (fila p)).sum ≤ coste h filas := by
  refine ⟨List.pairwise_flatMap.mpr ⟨?_,?_⟩, ?_, ?_⟩
  · intro w hw
    apply List.pairwise_map.mpr
    refine List.Pairwise.imp_of_mem ?_ List.nodup_range
    intro i j hi hj ne eq
    obtain ⟨a,b,c⟩ := ok.2 w hw
    have := List.mem_range.mp hi
    have := List.mem_range.mp hj
    exact ne (reg.unica i (w.1+i) j (w.1+j) (by omega) (by omega)
      (by omega) (by omega) eq).1
  · refine List.Pairwise.imp_of_mem ?_ (List.pairwise_map.mp ok.1)
    intro w v hw hv ne x hx y hy eq
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
    obtain ⟨k,hk,rfl⟩ := List.mem_map.mp hy
    obtain ⟨a,b,c⟩ := ok.2 w hw
    obtain ⟨e,f,g⟩ := ok.2 v hv
    have := List.mem_range.mp hi
    have := List.mem_range.mp hk
    obtain ⟨u,z⟩ := reg.unica i (w.1+i) k (v.1+k) (by omega) (by omega)
      (by omega) (by omega) eq
    exact ne (by omega)
  · intro x hx
    obtain ⟨w,hw,hx⟩ := List.mem_flatMap.mp hx
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
    obtain ⟨a,b,c⟩ := ok.2 w hw
    have := List.mem_range.mp hi
    have := reg.crece i (w.1+i) (by omega) (by omega)
    omega
  · induction filas with
    | nil => simp [cantidad,coste]
    | cons w ws ih =>
      obtain ⟨a,b,c⟩ := ok.2 w (by simp)
      obtain ⟨len,le⟩ := ih ⟨(List.nodup_cons.mp ok.1).2,
        fun v hv => ok.2 v (by simp [hv])⟩
      have suma : (fila p w).sum ≤ w.1 * h w.2 := by
        apply telescopio
        · intro i hi
          exact Nat.le_of_lt (reg.crece _ _ (by omega) (by omega))
        · intro i hi
          have limite := cota w.2 (by omega) c
          by_cases eq : 2*w.2 - w.1 + i = 2*w.2 - 1
          · rw [eq]; exact limite
          · exact Nat.le_trans (Nat.le_of_lt (reg.crece _ _ (by omega) (by omega))) limite
      simp only [List.flatMap_cons,List.length_append,List.sum_append,len]
      exact ⟨by simp [cantidad,fila],Nat.add_le_add suma le⟩

theorem cotas {r T : Nat} {a b h : Nat → Nat} (par : Perfil r a b)
    (largo : 2*T ≤ r+1) (izq : ∀ j, 1 ≤ j → j ≤ T → a (2*j-1) ≤ h j)
    (der : ∀ j, 1 ≤ j → j ≤ T → b (2*j-1) ≤ h j)
    {filas : List (Nat × Nat)} (ok : Validas T filas) :
    (2*cantidad filas) * (2*cantidad filas+1) ≤ 4*coste h filas := by
  obtain ⟨na,pa,la,sa⟩ := datos par.izq largo izq ok
  obtain ⟨nb,pb,lb,sb⟩ := datos par.der largo der ok
  let l := filas.flatMap (fila a) ++ filas.flatMap (fila b)
  have nd : l.Nodup := by
    refine List.nodup_append.mpr ⟨na,nb,?_⟩
    intro x hx y hy
    obtain ⟨w,hw,hx⟩ := List.mem_flatMap.mp hx
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
    obtain ⟨v,hv,hy⟩ := List.mem_flatMap.mp hy
    obtain ⟨k,hk,rfl⟩ := List.mem_map.mp hy
    obtain ⟨u,z,t⟩ := ok.2 w hw
    obtain ⟨u',z',t'⟩ := ok.2 v hv
    have := List.mem_range.mp hi
    have := List.mem_range.mp hk
    exact par.disj i (w.1+i) k (v.1+k) (by omega) (by omega) (by omega) (by omega)
  have lo := triangular l nd (by
    intro x hx
    exact (List.mem_append.mp hx).elim (pa x) (pb x))
  have len : l.length = 2*cantidad filas := by
    simp only [l,List.length_append,la,lb]
    omega
  rw [len] at lo
  simp only [l,List.sum_append] at lo
  omega

end Erdos155.Rangos
