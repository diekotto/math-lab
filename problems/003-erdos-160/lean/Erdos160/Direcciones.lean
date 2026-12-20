module

public import Erdos160.Proyeccion

@[expose] public section
namespace Erdos160.Direcciones

open Erdos160.Geometria

def norma : Nat → Punto → Int
  | 0, _ => 0
  | d+1, p => norma d p + p d * p d

def codigo (B h : Int) (p : Punto) : Nat → Int
  | 0 => h
  | d+1 => codigo B h p d * B + p d

def acotado (d : Nat) (B : Int) (a : Punto) : Prop :=
  ∀ i, i < d → -B < 4 * a i ∧ 4 * a i < B

def tramo (d : Nat) (a b c : Punto) : Prop :=
  ∀ i, i < d → a i + c i = b i + b i

variable {d : Nat} {B h k l : Int} {a b c : Punto}

private theorem separa (u v : Int) (pos : 0 < B) (lo : -B < v) (hi : v < B)
    (e : u*B + v = 0) : u=0 ∧ v=0 := by
  have t : u=0 := by
    by_cases h : u > 0
    · have h' := Int.mul_le_mul_of_nonneg_right (show (1:Int) ≤ u by omega)
        (show 0 ≤ B by omega)
      simp at h'
      omega
    by_cases hn : u < 0
    · have h' := Int.mul_le_mul_of_nonneg_right (show u ≤ -1 by omega)
        (show 0 ≤ B by omega)
      simp at h'
      omega
    omega
  subst u
  simp at e
  exact ⟨rfl,e⟩

theorem sinLlevadas (pos : 0 < B)
    (ha : acotado d B a) (hb : acotado d B b) (hc : acotado d B c)
    (e : codigo B h a d + codigo B l c d = codigo B k b d + codigo B k b d) :
    h+l=k+k ∧ tramo d a b c := by
  induction d with
  | zero => exact ⟨e,by simp [tramo]⟩
  | succ d ih =>
    have := ha d (by omega)
    have bb := hb d (by omega)
    have cc := hc d (by omega)
    have q := separa (codigo B h a d + codigo B l c d - (codigo B k b d + codigo B k b d))
      (a d + c d - (b d + b d)) pos (by omega) (by omega) (by
        simp only [codigo,Int.sub_mul,Int.add_mul] at e ⊢
        omega)
    obtain ⟨z,t⟩ := ih (fun i hi => ha i (by omega)) (fun i hi => hb i (by omega))
      (fun i hi => hc i (by omega)) (by omega)
    refine ⟨z,fun i hi => ?_⟩
    by_cases w : i=d
    · subst i
      omega
    exact t i (by omega)

private theorem convexo (p : tramo d a b c) :
    2 * norma d b ≤ norma d a + norma d c ∧
    (2 * norma d b = norma d a + norma d c → ∀ i, i < d → a i = b i ∧ b i = c i) := by
  induction d with
  | zero => simp [norma]
  | succ d ih =>
    obtain ⟨s,t⟩ := ih (fun i hi => p i (by omega))
    have q := p d (by omega)
    have e : a d * a d + c d * c d - 2 * (b d * b d) =
        2 * ((a d - b d) * (a d - b d)) := by
      have f : c d = b d + b d - a d := by omega
      rw [f]
      grind
    have r : 0 ≤ (a d - b d) * (a d - b d) := by
      by_cases h : a d ≥ b d
      · exact Int.mul_nonneg (by omega) (by omega)
      have := Int.mul_nonneg (show 0 ≤ -(a d - b d) by omega)
        (show 0 ≤ -(a d - b d) by omega)
      grind
    simp only [norma]
    refine ⟨by omega, fun h i hi => ?_⟩
    by_cases u : i=d
    · have z : (a d - b d) * (a d - b d) = 0 := by omega
      subst i
      rcases Int.mul_eq_zero.mp z with h' | h' <;> omega
    exact t (by omega) i (by omega)

theorem esfera (p : tramo d a b c) (u : norma d a = norma d b)
    (v : norma d b = norma d c) : ∀ i, i < d → a i = b i ∧ b i = c i :=
  (convexo p).2 (by omega)

def resto (p u v : Punto) (t : Int) : Punto :=
  fun i => p i - (u i + t * v i)

variable {r s t : Int} {u v : Punto}

private theorem resta (m : tramo d a b c) (z : r+t=s+s) :
    tramo d (resto a u v r) (resto b u v s) (resto c u v t) := by
  intro i hi
  have e := m i hi
  have f := congrArg (fun w : Int => w * v i) z
  simp only [Int.add_mul] at f
  simp only [resto]
  omega

theorem mismaDireccion (pos : 0 < B)
    (ha : acotado d B a) (hb : acotado d B b) (hc : acotado d B c)
    (e : codigo B h a d + codigo B l c d = codigo B k b d + codigo B k b d)
    (parametro : h+l=k+k → r+t=s+s)
    (ra : norma d (resto a u v r) = norma d (resto b u v s))
    (rb : norma d (resto b u v s) = norma d (resto c u v t)) :
    ∀ i, i < d → resto a u v r i = resto b u v s i ∧
      resto b u v s i = resto c u v t i := by
  obtain ⟨altos,bajos⟩ := sinLlevadas pos ha hb hc e
  exact esfera (resta bajos (parametro altos)) ra rb

theorem codigoInyectivo (pos : 0 < B) (ha : acotado d B a) (hb : acotado d B b)
    (e : codigo B h a d = codigo B k b d) : h=k ∧ ∀ i, i < d → a i=b i := by
  obtain ⟨p,q⟩ := sinLlevadas pos ha hb hb (h:=h) (k:=k) (l:=k) (by omega)
  refine ⟨by omega,fun i hi => ?_⟩
  have := q i hi
  omega

variable {J : Nat → Bool} {p q : Punto} {x y U V : Int}

def mezcla (x y : Int) (p q : Punto) (t : Int) : Punto :=
  fun i => (y-t)*p i + (t-x)*q i

def escala (x y U V t : Int) : Int := (y-t)*U + (t-x)*V

private def fijo (J : Nat → Bool) (p : Punto) : Punto :=
  fun i => if J i then p i else 0

private def fuera (J : Nat → Bool) (p : Punto) (D : Int) : Punto :=
  fun i => if J i then 0 else D * p i

private def constante (J : Nat → Bool) (x y : Int) (p q : Punto) :=
  mezcla x y (fijo J p) (fijo J q) 0

private def pendiente (J : Nat → Bool) (p q : Punto) : Punto :=
  fun i => fijo J q i - fijo J p i

/-- Dos direcciones con las cifras fijadas por dos etiquetas adyacentes. -/
structure Enlace (d : Nat) (J : Nat → Bool) (p q : Punto) where
  izq : Punto
  der : Punto
  radio : norma d izq = norma d p
  visibles : ∀ i, J i = true → izq i = p i ∧ der i = q i
  comunes : ∀ i, J i = false → izq i = der i

abbrev Enlace.cifras (e : Enlace d J p q) (x y t : Int) := mezcla x y e.izq e.der t

private theorem exterior (e : Enlace d J p q) :
    resto (e.cifras x y t) (constante J x y p q) (pendiente J p q) t =
    fuera J e.izq (y-x) := by
  funext i
  cases h : J i with
  | false =>
    have he := e.comunes i h
    simp only [resto,Enlace.cifras,mezcla,constante,pendiente,fijo,fuera,h,he]
    grind
  | true =>
    obtain ⟨hl,hr⟩ := e.visibles i h
    simp only [resto,Enlace.cifras,mezcla,constante,pendiente,fijo,fuera,h,hl,hr]
    grind

private theorem normaFuera (J : Nat → Bool) (p : Punto) (D : Int) (d : Nat) :
    norma d (fuera J p D) = (D*D)*(norma d p - norma d (fijo J p)) := by
  induction d with
  | zero => simp [norma]
  | succ d ih =>
    rw [norma,ih,norma,norma]
    cases h : J d <;> simp only [fuera,fijo,h] <;> grind

theorem contactoIzq (ha : norma d a = norma d p) (h : ∀ i, J i = true → a i=p i) :
    ∃ e : Enlace d J p q, e.izq = a := by
  refine ⟨⟨a, fun i => if J i then q i else a i, ha, ?_, ?_⟩, rfl⟩
  · intro i hi
    exact ⟨h i hi,by simp [hi]⟩
  · intro i hi
    simp [hi]

theorem contactoDer (hb : norma d b = norma d q) (h : ∀ i, J i = true → b i=q i)
    (pq : ∀ i, J i = false → p i=q i) :
    ∃ e : Enlace d J p q, e.der = b := by
  let z : Punto := fun i => if J i then p i else b i
  have t : fijo J z = fijo J p := by
    funext i
    cases hi : J i <;> simp [fijo,z,hi]
  have u : fijo J b = fijo J q := by
    funext i
    cases hi : J i with
    | false => simp [fijo,hi]
    | true => simp [fijo,hi,h i hi]
  have v : fuera J z 1 = fuera J b 1 := by
    funext i
    cases hi : J i <;> simp [fuera,z,hi]
  have w : fuera J p 1 = fuera J q 1 := by
    funext i
    cases hi : J i with
    | true => simp [fuera,hi]
    | false => simp [fuera,hi,pq i hi]
  have r : norma d z = norma d p := by
    have j := congrArg (norma d) v
    have k := congrArg (norma d) w
    simp only [normaFuera,t,u,hb,Int.one_mul] at j k
    omega
  refine ⟨⟨z,b,r,?_,?_⟩,rfl⟩
  · intro i hi
    exact ⟨by simp [z,hi],h i hi⟩
  · intro i hi
    simp [z,hi]

theorem contactos (e : Enlace d J p q) (x y : Int) :
    e.cifras x y x = (fun i => (y-x)*e.izq i) ∧
    e.cifras x y y = (fun i => (y-x)*e.der i) := by
  constructor <;> funext i <;> simp [Enlace.cifras,mezcla]

private theorem radioExterior (e : Enlace d J p q) :
    norma d (fuera J e.izq (y-x)) = norma d (fuera J p (y-x)) := by
  have he : fijo J e.izq = fijo J p := by
    funext i
    cases h : J i with
    | false => simp [fijo,h]
    | true => simp [fijo,h,(e.visibles i h).1]
  rw [normaFuera,normaFuera,e.radio,he]

def mismos (e f : Enlace d J p q) :=
  ∀ i, i < d → e.izq i = f.izq i ∧ e.der i = f.der i

private theorem determina {e f : Enlace d J p q} (xy : x < y)
    (h : ∀ i, i < d → fuera J e.izq (y-x) i = fuera J f.izq (y-x) i) : mismos e f := by
  intro i hi
  cases j : J i with
  | true =>
    obtain ⟨a,b⟩ := e.visibles i j
    obtain ⟨u,v⟩ := f.visibles i j
    exact ⟨a.trans u.symm,b.trans v.symm⟩
  | false =>
    have hh := h i hi
    simp [fuera,j] at hh
    have hz : (y-x) * (e.izq i - f.izq i) = 0 := by
      rw [Int.mul_sub]
      omega
    have := e.comunes i j
    have := f.comunes i j
    rcases Int.mul_eq_zero.mp hz with t | t <;> omega

private theorem parametro (dif : U ≠ V)
    (e : escala x y U V r + escala x y U V t = escala x y U V s + escala x y U V s) :
    r+t=s+s := by
  have h : (U-V) * ((r+t)-(s+s)) = 0 := by
    unfold escala at e
    grind
  rcases Int.mul_eq_zero.mp h with k | k <;> omega

abbrev sitio (B x y U V : Int) (e : Enlace d J p q) (t : Int) :=
  codigo B (escala x y U V t) (e.cifras x y t) d

theorem mismaCopia (pos : 0 < B) (xy : x < y) (dif : U ≠ V)
    {e f g : Enlace d J p q} (he : acotado d B (e.cifras x y r))
    (hf : acotado d B (f.cifras x y s)) (hg : acotado d B (g.cifras x y t))
    (h : sitio B x y U V e r + sitio B x y U V g t =
      sitio B x y U V f s + sitio B x y U V f s) :
    r+t=s+s ∧ mismos e f ∧ mismos f g := by
  have a := (sinLlevadas pos he hf hg h).1
  have m := mismaDireccion (u:=constante J x y p q) (v:=pendiente J p q)
    (r:=r) (s:=s) (t:=t) pos he hf hg h (parametro dif)
    (by rw [exterior,exterior,radioExterior e,radioExterior f])
    (by rw [exterior,exterior,radioExterior f,radioExterior g])
  rw [exterior,exterior,exterior] at m
  exact ⟨parametro dif a,determina xy (fun i hi => (m i hi).1),
    determina xy (fun i hi => (m i hi).2)⟩

end Erdos160.Direcciones

#print axioms Erdos160.Direcciones.sinLlevadas
#print axioms Erdos160.Direcciones.esfera
#print axioms Erdos160.Direcciones.mismaDireccion
#print axioms Erdos160.Direcciones.codigoInyectivo
#print axioms Erdos160.Direcciones.mismaCopia
#print axioms Erdos160.Direcciones.contactoIzq
#print axioms Erdos160.Direcciones.contactoDer
#print axioms Erdos160.Direcciones.contactos
