module

public import Erdos160.Escalones
public import Erdos160.Planos

@[expose] public section
namespace Erdos160.Prescripciones
open Planos
set_option autoImplicit false

/-- El bit inicial de cada palabra ha de ser uno. -/
def todos (k b : Nat) := b &&& unos k == unos k

theorem todos_bit {i k b : Nat} (hi : i < k) (h : todos k b) : b.testBit (80*i) = true := by
  have t := congrArg (fun z : Nat => z.testBit (80*i)) (beq_iff_eq.mp h)
  simpa only [Nat.testBit_and,bit_unos hi,Bool.and_true] using t

def distintos (a b c : Bloque) := dif a b ||| dif a c

def ternas (m : Nat) : List (Nat × Nat) :=
  (List.range ((m-1)/2)).flatMap fun t =>
    (List.range (m-2*(t+1))).map fun i => (i,t+1)

theorem en_ternas {m j h : Nat} : (j,h) ∈ ternas m ↔ 0<h ∧ j+2*h<m := by
  constructor
  · intro ht
    obtain ⟨t,_,e⟩ := List.mem_flatMap.mp ht
    obtain ⟨i,hi,eq⟩ := List.mem_map.mp e
    have := List.mem_range.mp hi
    simp only [Prod.mk.injEq] at eq
    omega
  · rintro ⟨hh,hj⟩
    exact List.mem_flatMap.mpr ⟨h-1,List.mem_range.mpr (by omega),
      List.mem_map.mpr ⟨j,List.mem_range.mpr (by omega),by rw [Nat.sub_add_cancel hh]⟩⟩

def iguales (p : Bloque) (k j h : Nat) :=
  unos k ^^^ (unos k &&& distintos (mueve p j) (mueve p (j+h)) (mueve p (j+2*h)))

theorem tres_iguales {k i : Nat} (p : Bloque) (j h : Nat) (hi : i < k) :
    (iguales p k j h).testBit (80*i) = true ↔
      patron p i j = patron p i (j+h) ∧ patron p i j = patron p i (j+2*h) := by
  simp only [iguales,Nat.testBit_xor,bit_unos hi,Nat.testBit_and,Bool.true_and,distintos,
    Nat.testBit_or, Bool.true_xor, Bool.not_eq_true', ← Bool.not_eq_true,
    Bool.or_eq_true, distinto, lectura, patron]
  grind

def alguna (p : Bloque) (k : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (j,h)::r => iguales p k j h ||| alguna p k r

theorem existe {p : Bloque} {k i : Nat} (hi : i < k) {ts : List (Nat × Nat)}
    (hb : (alguna p k ts).testBit (80*i) = true) :
    ∃ j h, (j,h) ∈ ts ∧ patron p i j = patron p i (j+h) ∧ patron p i j = patron p i (j+2*h) := by
  induction ts with
  | nil => simp [alguna] at hb
  | cons u ts ih =>
    obtain ⟨j,h⟩ := u
    rw [alguna,Nat.testBit_or,Bool.or_eq_true] at hb
    rcases hb with e | e
    · exact ⟨j,h,List.mem_cons_self,(tres_iguales p j h hi).mp e⟩
    · obtain ⟨a,b,t,eq⟩ := ih e
      exact ⟨a,b,List.mem_cons_of_mem _ t,eq⟩

def verificaLimites (m k : Nat) (p : Bloque) (s : Perfil) : Bool :=
  let ts := ternas m
  (ts.all fun (j,h) => decide (s.x+j < h ∧ m+s.y ≤ j+3*h) || iguales p k j h == 0) &&
  (s.x == 79 || todos k (alguna p k (ts.filter fun (j,h) => s.x+j+1 == h))) &&
  (s.y == 79 || todos k (alguna p k (ts.filter fun (j,h) => m+s.y == j+3*h)))

theorem limites {k i m : Nat} {p : Bloque} {s : Perfil} (hi : i < k)
    (hv : verificaLimites m k p s) (u v : Nat) (hu : u ≤ 79) (hw : v ≤ 79) :
    Bordes (patron p i) m u v ↔ u ≤ s.x ∧ v ≤ s.y := by
  simp only [verificaLimites,Bool.and_eq_true,Bool.or_eq_true,beq_iff_eq] at hv
  obtain ⟨⟨a,b⟩,c⟩ := hv
  constructor
  · intro hb
    constructor
    · rcases b with e | e
      · omega
      obtain ⟨j,h,t,e1,e2⟩ := existe hi (todos_bit hi e)
      obtain ⟨t,e⟩ := List.mem_filter.mp t
      obtain ⟨hh,hj⟩ := en_ternas.mp t
      have := hb j h hh hj e1 e2
      have he : s.x+j+1=h := beq_iff_eq.mp e
      omega
    · rcases c with e | e
      · omega
      obtain ⟨j,h,t,e1,e2⟩ := existe hi (todos_bit hi e)
      obtain ⟨t,e⟩ := List.mem_filter.mp t
      obtain ⟨hh,hj⟩ := en_ternas.mp t
      have := hb j h hh hj e1 e2
      have he : m+s.y=j+3*h := beq_iff_eq.mp e
      omega
  · rintro ⟨hu',hv'⟩ j h hh hj e1 e2
    have z := List.all_eq_true.mp a (j,h) (en_ternas.mpr ⟨hh,hj⟩)
    simp only [Bool.or_eq_true,decide_eq_true_eq,beq_iff_eq] at z
    rcases z with z | z
    · omega
    · have eq := (tres_iguales p j h hi).mpr ⟨e1,e2⟩
      simp [z] at eq

/-- f(t) da la cifra a distancia t del sitio libre. -/
def verificaCifra (m k g : Nat) (f : Nat → Bloque) (z : Bloque) : Bool :=
  g == 0 || (z.c == 0 &&
    ((List.range (m/3)).all fun j =>
      let t := j+1
      todos k (fila (f (3*t)) (f (2*t)) (f t) z)) &&
    (List.range (min (m/2) (g-1))).all fun j =>
      todos k (distintos z (f (2*(j+1))) (f (j+1))))

theorem apto {m k i g : Nat} {p : Nat → Nat} {f : Nat → Bloque} {z : Bloque}
    (hi : i < k) (hv : verificaCifra m k g f z)
    (hf : ∀ t, 0 < t → t ≤ m → lee (f t) (80*i) = p (m-t)) : Apto p m g := by
  simp only [verificaCifra,Bool.or_eq_true,Bool.and_eq_true,beq_iff_eq] at hv
  rcases hv with a | ⟨⟨a,b⟩,c⟩
  · exact .inl a
  refine .inr ⟨lee z (80*i),?_,?_,?_⟩
  · unfold lee
    rw [a,Nat.zero_testBit]
    cases z.a.testBit (80*i) <;> cases z.b.testBit (80*i) <;> decide
  · intro t ht hj
    have e := List.all_eq_true.mp b (t-1) (List.mem_range.mpr (by omega))
    rw [Nat.sub_add_cancel ht] at e
    have u := sirve _ _ _ _ _ (todos_bit hi e)
    rwa [hf _ (by omega) (by omega),hf _ (by omega) (by omega),hf _ ht (by omega)] at u
  · intro t ht hj hl e1 e2
    have e := List.all_eq_true.mp c (t-1) (List.mem_range.mpr (by omega))
    rw [Nat.sub_add_cancel ht] at e
    have u := todos_bit hi e
    simp only [distintos,Nat.testBit_or,Bool.or_eq_true,distinto] at u
    rw [hf _ (by omega) (by omega),hf _ ht (by omega),e1,e2] at u
    simp at u

structure Grupo where
  s : Perfil
  k : Nat
  p : Bloque
  izq : Bloque
  der : Bloque

def verificaGrupo (m : Nat) (b : Grupo) : Bool :=
  verificaLimites m b.k b.p b.s &&
  verificaCifra m b.k b.s.h (fun t => mueve b.p (t-1)) b.izq &&
  verificaCifra m b.k b.s.g (fun t => mueve b.p (m-t)) b.der

theorem admite {m i : Nat} {b : Grupo} (hi : i < b.k) (hv : verificaGrupo m b) :
    Admite (patron b.p i) m b.s := by
  simp only [verificaGrupo,Bool.and_eq_true] at hv
  refine ⟨limites hi hv.1.1,apto hi hv.1.2 ?_,apto hi hv.2 ?_⟩
  · intro t ht hj
    simp only [lectura,espejo,patron,show m-1-(m-t)=t-1 by omega]
  · intro t _ _; exact lectura _ _ _

def permite (q : Nat) (w : Bloque) : Bool :=
  if q = 8 then true else if q = 7 then w.a &&& w.b &&& w.c == 0
  else if q = 6 then w.b &&& w.c == 0 else if q = 5 then (w.a ||| w.b) &&& w.c == 0
  else q == 4 && w.c == 0

theorem paleta {q : Nat} {w : Bloque} (h : permite q w) (i : Nat) : lee w i < q := by
  by_cases h8 : q = 8
  · subst q; exact Planos.ocho _ _
  have paso (a : Nat) (he : a=0) : a.testBit i = false := by simp [he]
  have z : (q=7 ∧ w.a &&& w.b &&& w.c = 0) ∨ (q=6 ∧ w.b &&& w.c=0) ∨
      (q=5 ∧ (w.a ||| w.b) &&& w.c=0) ∨ (q=4 ∧ w.c=0) := by
    unfold permite at h
    split at h
    · contradiction
    split at h
    · exact .inl ⟨by assumption,beq_iff_eq.mp h⟩
    split at h
    · exact .inr (.inl ⟨by assumption,beq_iff_eq.mp h⟩)
    split at h
    · exact .inr (.inr (.inl ⟨by assumption,beq_iff_eq.mp h⟩))
    simp only [Bool.and_eq_true,beq_iff_eq] at h
    exact .inr (.inr (.inr h))
  unfold lee
  rcases z with ⟨rfl,z⟩ | ⟨rfl,z⟩ | ⟨rfl,z⟩ | ⟨rfl,z⟩ <;>
    have hbit := paso _ z <;> (try simp only [Nat.testBit_and,Nat.testBit_or] at hbit) <;>
    cases ha : w.a.testBit i <;> cases hb : w.b.testBit i <;> cases hc : w.c.testBit i <;>
    first | decide | simp [ha,hb,hc] at hbit

abbrev Muestra := Nat × Lugar

def muestras (m : Nat) (s : Perfil) : List Muestra :=
  niveles.flatMap fun t => (lugares t.1 m s).map fun z => (t.2,z)

def revisar (m : Nat) (b : Grupo) (z : Muestra) (w : Bloque) : Bool :=
  let (q,d,l,r) := z
  let n := largo m d l r
  decide (n ≤ 79) && permite q w && valida w n b.k && coincide w b.p m b.k l d

structure Parte (m : Nat) (b : Grupo) where
  sitios : List Muestra
  bien : ∀ z ∈ sitios, ∃ w, revisar m b z w = true

def parte (m : Nat) (b : Grupo) (ts : List Muestra) (ws : List Bloque)
    (hl : ts.length = ws.length) (hv : (ts.zip ws).all (fun t => revisar m b t.1 t.2) = true) :
    Parte m b := by
  refine ⟨ts,?_⟩
  intro z hz
  have he : z ∈ (ts.zip ws).map Prod.fst := by
    rwa [List.map_fst_zip (Nat.le_of_eq hl)]
  obtain ⟨⟨a,w⟩,hw,eq⟩ := List.mem_map.mp he
  change a=z at eq
  subst a
  exact ⟨w,List.all_eq_true.mp hv _ hw⟩

def Correcto (m : Nat) (b : Grupo) : Prop :=
  verificaGrupo m b = true ∧ ∀ z ∈ muestras m b.s, ∃ w, revisar m b z w = true

theorem reunir {m : Nat} {b : Grupo} (ps : List (Parte m b))
    (hv : verificaGrupo m b) (he : muestras m b.s = ps.flatMap Parte.sitios) : Correcto m b := by
  refine ⟨hv,?_⟩
  rw [he]
  intro z hz
  obtain ⟨p,_,hp⟩ := List.mem_flatMap.mp hz
  exact p.bien _ hp

theorem cubrir {m i : Nat} {b : Grupo} (hi : i < b.k) (hc : Correcto m b)
    {t : Nat × Nat} (ht : t ∈ niveles) : Cubierta t.1 t.2 (patron b.p i) m := by
  refine ⟨b.s,admite hi hc.1,?_⟩
  rintro ⟨d,l,r⟩ hz
  have he : (t.2,d,l,r) ∈ muestras m b.s :=
    List.mem_flatMap.mpr ⟨t,ht,List.mem_map.mpr ⟨_,hz,rfl⟩⟩
  obtain ⟨w,h⟩ := hc.2 _ he
  simp only [revisar, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨hn,hp⟩,hval⟩,hm⟩ := h
  refine ⟨palabra w i,⟨fun _ _ _ => paleta hp _,(colorea hn hi hval).2⟩,
    fun j hj => conserva hi hm hj⟩

theorem trasladar {m n k : Nat} {p q : Nat → Nat} (he : ∀ j, j<m → p j = q j)
    (hc : Cubierta n k p m) : Cubierta n k q m := by
  obtain ⟨s,a,ho⟩ := hc
  have apt {w v : Nat → Nat} {g : Nat} (hp : Apto w m g)
      (hq : ∀ j, j<m → w j=v j) : Apto v m g := by
    rcases hp with h | ⟨z,hz,hf,hb⟩
    · exact .inl h
    refine .inr ⟨z,hz,?_,?_⟩
    · intro t h ht
      rw [← hq (m-3*t) (by omega),← hq (m-2*t) (by omega),← hq (m-t) (by omega)]
      exact hf t h ht
    · intro t h ht hg
      rw [← hq (m-2*t) (by omega),← hq (m-t) (by omega)]
      exact hb t h ht hg
  refine ⟨s,⟨?_,apt a.izq (fun j hj => he _ (by omega)),apt a.der he⟩,?_⟩
  · intro u v hu hv
    rw [← a.limites u v hu hv]
    unfold Bordes
    constructor <;> intro h j t ht hj
    · rw [he _ (by omega),he _ (by omega),he _ (by omega)]
      exact h j t ht hj
    · rw [← he _ (by omega),← he _ (by omega),← he _ (by omega)]
      exact h j t ht hj
  · intro z hz
    obtain ⟨w,hw,eq⟩ := ho z hz
    exact ⟨w,hw,fun j hj => (eq j hj).trans (he j hj)⟩

end Erdos160.Prescripciones
