module

public import Erdos160.Margenes

@[expose] public section
namespace Erdos160.Prescripciones
open Escalas
set_option autoImplicit false

structure Perfil where
  x : Nat
  y : Nat
  h : Nat
  g : Nat

def Apto (p : Nat → Nat) (m g : Nat) : Prop :=
  g = 0 ∨ ∃ z, z < 4 ∧
    (∀ t, 0 < t → 3*t ≤ m → 3 ≤ [p (m-3*t),p (m-2*t),p (m-t),z].eraseDups.length) ∧
    ∀ t, 0 < t → 2*t ≤ m → t < g → p (m-2*t) = z → p (m-t) = z → False

structure Admite (p : Nat → Nat) (m : Nat) (s : Perfil) : Prop where
  limites : ∀ u v, u ≤ 79 → v ≤ 79 → (Bordes p m u v ↔ u ≤ s.x ∧ v ≤ s.y)
  izq : Apto (espejo p m) m s.h
  der : Apto p m s.g

abbrev puede (m u v g : Nat) := 0 < v ∧ v ≤ g ∧ m+u < 3*g

def marcar (p : Nat → Nat) (m z i : Nat) := if i=m then z else p i

variable {p : Nat → Nat} {m d l r g k n : Nat}

theorem anadir (s : Datos p m d l r) (ha : Apto p m g) (ht : puede m (l/d) (r/d) g) :
    ∃ q, Datos q (m+1) d l (r-d) ∧ largo (m+1) d l (r-d) = largo m d l r ∧
      (Extiende q (m+1) d l (r-d) k → Extiende p m d l r k) := by
  obtain ⟨hr,hg,hu⟩ := ht
  obtain h | ⟨z,hz,hf,hb⟩ := ha
  · omega
  have hd := s.paso
  have hm := s.largoPos
  have le : d ≤ r := by
    have := (Nat.le_div_iff_mul_le hd).mp (show 1 ≤ r/d from hr)
    simpa using this
  have dv : (r-d)/d+1 = r/d := by rw [← Nat.add_div_right _ hd, Nat.sub_add_cancel le]
  have en : largo (m+1) d l (r-d) = largo m d l r := by
    unfold largo
    rw [Nat.add_sub_cancel, Nat.sub_mul, Nat.one_mul]
    have := Nat.mul_le_mul_right d (show 1 ≤ m from hm)
    rw [Nat.one_mul] at this
    omega
  let q := marcar p m z
  have fijo (i : Nat) (hi : i < m) : q i = p i := ite_eq_right (by omega)
  have last : q m = z := ite_eq_left rfl
  refine ⟨q,⟨by omega,hd,by rw [en]; exact s.cabe,?_,?_,?_⟩,en,?_⟩
  · intro j hj
    by_cases h : j=m
    · rw [h,last]; exact hz
    · rw [fijo _ (by omega)]; exact s.cuatro _ (by omega)
  · intro i t ht hj
    rw [fijo _ (by omega),fijo _ (by omega),fijo _ (by omega)]
    by_cases h : i+3*t=m
    · rw [h,last]
      have f := hf t ht (by omega)
      rwa [show m-3*t=i by omega, show m-2*t=i+t by omega, show m-t=i+2*t by omega] at f
    · rw [fijo _ (by omega)]
      exact s.interior _ _ ht (by omega)
  · intro i t ht hj e1 e2
    rw [fijo _ (by omega),fijo _ (by omega)] at e1
    rw [fijo _ (by omega)] at e2
    by_cases h : i+2*t=m
    · rw [h,last] at e2
      have gt : g ≤ t := by
        apply Nat.le_of_not_gt
        intro lt
        apply hb t ht (by omega) lt
        · rwa [show m-2*t=i by omega]
        · rw [show m-t=i+t by omega]; exact e1.symm.trans e2
      omega
    · rw [fijo _ (by omega)] at e2
      have := s.bordes i t ht (by omega) e1 e2
      omega
  · rintro ⟨c,hc,eq⟩
    rw [en] at hc
    exact ⟨c,hc,fun i hi => (eq i (by omega)).trans (fijo i hi)⟩

abbrev Lugar := Nat × Nat × Nat

abbrev relevante (n m : Nat) (s : Perfil) (d l r : Nat) : Prop :=
  largo m d l r < n ∨
    (¬puede m (r/d) (l/d) s.h ∧ ¬puede m (l/d) (r/d) s.g)

def lugares (n m : Nat) (s : Perfil) : List Lugar :=
  (List.range (if m=1 then 1 else (n-1)/(m-1))).flatMap fun t =>
    let d := t+1
    let a := (s.x+1)*d-1
    let b := (s.y+1)*d-1
    let libre := min (n-1-(m-1)*d) (a+b)
    let ini := libre-b
    let fin := min a (libre/2)
    ((List.range (fin+1-ini)).map fun j => (d,ini+j,libre-(ini+j))).filter fun z =>
      decide (relevante n m s d z.2.1 z.2.2)

def Tope (a d : Nat) := (a+1)*d-1

theorem acotado {a x : Nat} (hd : 0 < d) : x/d ≤ a ↔ x ≤ Tope a d := by
  unfold Tope
  rw [Nat.div_le_iff_le_mul hd, Nat.add_mul, Nat.one_mul]

theorem ubicar {s : Perfil} (hm : 0 < m) (hd : 0 < d) (hd' : m = 1 → d = 1)
    (he : largo m d l r ≤ n) (hor : l ≤ r)
    (hl : l ≤ Tope s.x d) (hr : r ≤ Tope s.y d)
    (maxi : largo m d l r = n ∨ l = Tope s.x d ∧ r = Tope s.y d)
    (ht : relevante n m s d l r) : (d,l,r) ∈ lugares n m s := by
  have hpas : d-1 < (if m=1 then 1 else (n-1)/(m-1)) := by
    split
    · omega
    · have h : d ≤ (n-1)/(m-1) := by
        rw [Nat.le_div_iff_mul_le (by omega), Nat.mul_comm]
        unfold largo at he; omega
      omega
  apply List.mem_flatMap.mpr
  refine ⟨d-1,List.mem_range.mpr hpas,?_⟩
  rw [Nat.sub_add_cancel hd]
  apply List.mem_filter.mpr
  refine ⟨?_,decide_eq_true ht⟩
  let x := Tope s.x d
  let y := Tope s.y d
  let t := min (n-1-(m-1)*d) (x+y)
  have eq : t=l+r := by unfold t x y; unfold largo at maxi he; omega
  let i := t-y
  have hi : i ≤ l := by unfold i y; omega
  have hf : l ≤ min x (t/2) := by unfold x; omega
  exact List.mem_map.mpr ⟨l-i,List.mem_range.mpr (by change l-i < min x (t/2)+1-i; omega),
    by change (d,i+(l-i),t-(i+(l-i)))=(d,l,r); rw [Nat.add_sub_of_le hi,eq,Nat.add_sub_cancel_left]⟩

def Cubierta (n k : Nat) (p : Nat → Nat) (m : Nat) : Prop :=
  ∃ s, Admite p m s ∧ ∀ z ∈ lugares n m s, Extiende p m z.1 z.2.1 z.2.2 k

def Catalogo (n k : Nat) : Prop :=
  ∀ p m, 0 < m → Colores p m → Interior p m → Ordenado p m → Cubierta n k p m

theorem medida (s : Datos p m d l r) : m+largo m d l r ≤ 158 := by
  have hd := Nat.mul_le_mul_left (m-1) s.paso
  have hm := s.cabe
  rw [Nat.mul_one] at hd
  unfold largo at *
  omega

def Resta (n k t : Nat) : Prop :=
  ∀ (p : Nat → Nat) (m d l r : Nat), Datos p m d l r → largo m d l r ≤ n → (m=1 → d=1) →
    158-(m+largo m d l r)=t → Extiende p m d l r k

theorem avanzar {t : Nat} (rec : ∀ i, i<t → Resta n k i)
    (s : Datos p m d l r) (hcabe : largo m d l r ≤ n) (ht : 158-(m+largo m d l r) = t)
    (ha : Apto p m g) (hp : puede m (l/d) (r/d) g) : Extiende p m d l r k := by
  obtain ⟨q,hq,en,h⟩ := anadir (k:=k) s ha hp
  have hm := s.largoPos
  have := medida hq
  exact h (rec _ (by rw [en] at this; rw [en]; omega) _ _ _ _ _ hq (by omega) (by omega) rfl)

theorem resolver {t : Nat} (hn : n ≤ 79) (h4 : 4 ≤ k) (h8 : k ≤ 8) (hc : Catalogo n k) (rec : ∀ i, i<t → Resta n k i)
    (w : Datos p m d l r) (hcabe : largo m d l r ≤ n) (h1 : m=1 → d=1)
    (ht : 158-(m+largo m d l r) = t) (hor : l ≤ r) : Extiende p m d l r k := by
  apply ordenar h4 w
  intro q hq ho
  obtain ⟨s,a,hoja⟩ := hc q m hq.largoPos hq.cuatro hq.interior ho
  have hb := w.cabe
  have hd := w.paso
  have hu : l/d ≤ 79 := Nat.le_trans (Nat.div_le_self _ _) (by unfold largo at hb; omega)
  have hv : r/d ≤ 79 := Nat.le_trans (Nat.div_le_self _ _) (by unfold largo at hb; omega)
  obtain ⟨ux,vy⟩ := (a.limites _ _ hu hv).mp hq.bordes
  have lx := (acotado hd).mp ux
  have ry := (acotado hd).mp vy
  by_cases f : largo m d l r = n ∨ l = Tope s.x d ∧ r = Tope s.y d
  · by_cases hr : puede m (l/d) (r/d) s.g
    · exact avanzar rec hq hcabe ht a.der hr
    by_cases hl : puede m (r/d) (l/d) s.h
    · apply reflejar h8
      have e : largo m d r l=largo m d l r := by unfold largo; omega
      exact avanzar rec hq.invertir (by omega) (by omega)
        a.izq hl
    exact hoja _ (ubicar hq.largoPos hd h1 hcabe hor lx ry f (.inr ⟨hl,hr⟩))
  · have c : largo m d l r < n := by omega
    by_cases hl : l < Tope s.x d
    · have hlt : largo m d (l+1) r = largo m d l r + 1 := by unfold largo; omega
      have hl' : (l+1)/d ≤ 79 :=
        Nat.le_trans (Nat.div_le_self _ _) (by unfold largo at c; omega)
      have nuevo : Datos q m d (l+1) r :=
        ⟨hq.largoPos,hd,by omega,hq.cuatro,hq.interior,
          (a.limites _ _ hl' hv).mpr ⟨(acotado hd).mpr hl,vy⟩⟩
      have := medida nuevo
      obtain ⟨v,hv,eq⟩ := rec _ (by omega) _ _ _ _ _ nuevo (by omega) h1 rfl
      refine ⟨fun i => v (1+i),⟨fun i hi hj => hv.1 _ (by omega) (by omega),?_⟩,?_⟩
      · intro i e hi he hj
        simpa only [Nat.add_assoc] using hv.2 (1+i) e (by omega) he (by omega)
      · intro j hj
        dsimp only
        rw [show 1+(l+1+j*d)=l+1+1+j*d by omega]
        exact eq j hj
    · have hr : r < Tope s.y d := by omega
      have hrt : largo m d l (r+1) = largo m d l r + 1 := by unfold largo; omega
      have hr' : (r+1)/d ≤ 79 :=
        Nat.le_trans (Nat.div_le_self _ _) (by unfold largo at c; omega)
      have nuevo : Datos q m d l (r+1) :=
        ⟨hq.largoPos,hd,by omega,hq.cuatro,hq.interior,
          (a.limites _ _ hu hr').mpr ⟨ux,(acotado hd).mpr hr⟩⟩
      have := medida nuevo
      obtain ⟨v,hv,eq⟩ := rec _ (by omega) _ _ _ _ _ nuevo (by omega) h1 rfl
      exact ⟨v,⟨fun i hi hj => hv.1 _ hi (by omega),
        fun i e hi he hj => hv.2 _ _ hi he (by omega)⟩,eq⟩

theorem suficiencia (hn : n ≤ 79) (h4 : 4 ≤ k) (h8 : k ≤ 8) (hc : Catalogo n k)
    (s : Datos p m d l r) (hcabe : largo m d l r ≤ n) : Extiende p m d l r k := by
  have todo (t : Nat) : Resta n k t := by
    induction t using Nat.strongRecOn with
    | ind t rec =>
      intro q m d l r h u e ht
      by_cases hor : l ≤ r
      · exact resolver hn h4 h8 hc rec h u e ht hor
      · apply reflejar h8
        have eq : largo m d r l=largo m d l r := by unfold largo; omega
        exact resolver hn h4 h8 hc rec h.invertir (by omega) e (by omega) (by omega)
  by_cases he : m=1
  · subst m
    have simp1 (d : Nat) : largo 1 d l r = l+1+r := by simp [largo]
    have z : Datos p 1 1 l r :=
      ⟨s.largoPos,by decide,by rw [simp1,←simp1 d]; exact s.cabe,
        s.cuatro,s.interior,by intro i h hh hj; omega⟩
    obtain ⟨c,hc,eq⟩ := todo _ _ _ _ _ _ z (by rw [simp1,←simp1 d]; exact hcabe) (by omega) rfl
    refine ⟨c,by rw [simp1, ←simp1 1]; exact hc,?_⟩
    intro j hj
    simpa only [show j=0 by omega, Nat.zero_mul] using eq j hj
  · exact todo _ _ _ _ _ _ s hcabe (by omega) rfl

theorem criterio (hn : n ≤ 79) (h4 : 4 ≤ k) (h8 : k ≤ 8) (hc : Catalogo n k)
    (hm : 0 < m) (hd : 0 < d) (he : largo m d l r ≤ n)
    (hp : Colores p m) :
    Extiende p m d l r k ↔ Interior p m ∧ Bordes p m (l/d) (r/d) :=
  ⟨necesaria hd, fun h => suficiencia hn h4 h8 hc ⟨hm,hd,Nat.le_trans he hn,hp,h.1,h.2⟩ he⟩

end Erdos160.Prescripciones
