module

public import Erdos160.Perfiles

@[expose] public section
namespace Erdos160.Prescripciones
open Escalas
set_option autoImplicit false

/-- El tercer campo da una cota para las marcas en un intervalo de tamaño 79. -/
structure Certificado (m : Nat) where
  grupo : Grupo
  ok : Correcto m grupo
  cuatro : grupo.p.c = 0
  limite : m ≤ 20 ∨ 3*(m+1+grupo.s.x+grupo.s.y) ≤ 79

abbrev Indice (m : Nat) := Certificado m × Nat

def numero {m : Nat} (e : Indice m) : Option Nat :=
  let b := e.1.grupo
  if e.2 < b.k then some (codigo (Planos.patron b.p e.2) m).1 else none

def Maximo (p : Nat → Nat) (m : Nat) : Prop :=
  ∀ d l r, 0 < d → largo m d l r = 79 → Bordes p m (l/d) (r/d) → m ≤ 20

def Resultado (p : Nat → Nat) (m : Nat) : Prop :=
  (∀ t ∈ niveles, Cubierta t.1 t.2 p m) ∧ Maximo p m

theorem confirmar {m : Nat} {p : Nat → Nat} {e : Indice m}
    (hp : Colores p m) (h : numero e = some (codigo p m).1) : Resultado p m := by
  obtain ⟨⟨b,hb,h4,lim⟩,i⟩ := e
  change (if i < b.k then some (codigo (Planos.patron b.p i) m).1 else none) = some _ at h
  split at h
  case isFalse => contradiction
  rename_i hi
  have he := Option.some.inj h
  have hd : Colores (Planos.patron b.p i) m := by
    intro j _
    unfold Planos.patron Planos.lee
    rw [h4,Nat.zero_testBit]
    cases b.p.a.testBit (80*i+j) <;> cases b.p.b.testBit (80*i+j) <;> decide
  have eq (j : Nat) (hj : j<m) : Planos.patron b.p i j = p j := by
    rw [← cifra hd (Nat.le_refl _) hj,he,cifra hp (Nat.le_refl _) hj]
  refine ⟨fun _ ht => trasladar eq (cubrir hi hb ht),?_⟩
  intro d l r hd hn ht
  by_cases hm : m ≤ 20
  · exact hm
  have hw : (m-1)*d ≤ 78 := by unfold largo at hn; omega
  have hd3 := Nat.mul_le_mul_right d (by omega : 20 ≤ m-1)
  have he3 : d ≤ 3 := by omega
  have ht' : Bordes (Planos.patron b.p i) m (l/d) (r/d) := by
    intro a t ha hh
    rw [eq _ (by omega),eq _ (by omega),eq _ (by omega)]
    exact ht a t ha hh
  have hq := ((admite hi hb.1).limites (l/d) (r/d)
    (Nat.le_trans (Nat.div_le_self _ _) (by unfold largo at hn; omega))
    (Nat.le_trans (Nat.div_le_self _ _) (by unfold largo at hn; omega))).mp ht'
  have hl := (acotado hd).mp hq.1
  have hr := (acotado hd).mp hq.2
  unfold Tope at hl hr
  have hx := Nat.mul_le_mul_left (b.s.x+1) he3
  have hy := Nat.mul_le_mul_left (b.s.y+1) he3
  have hh := Nat.mul_le_mul_left (m-1) he3
  unfold largo at hn
  omega

def Etapa (m : Nat) (zs : List Nodo) : Prop :=
  ∀ p t, m ≤ t → Colores p t → Interior p t → Ordenado p t →
    codigo p m ∈ zs → Resultado p t

def siguiente (m : Nat) (zs : List Nodo) :=
  zs.flatMap fun z => generar m z 1

theorem avanzarLista {m : Nat} {zs ys : List Nodo} (us : List (Indice m))
    (he : zs.map (fun x => some x.1) = us.map numero)
    (hs : siguiente m zs = ys) (ht : Etapa (m+1) ys) : Etapa m zs := by
  intro p t hm hp hc ho hz
  by_cases h : m=t
  · subst t
    have e : some (codigo p m).1 ∈ us.map numero := by
      rw [← he]; exact List.mem_map.mpr ⟨_,hz,rfl⟩
    obtain ⟨u,_,hu⟩ := List.mem_map.mp e
    exact confirmar hp hu
  · apply ht p t (by omega) hp hc ho
    rw [← hs]
    exact List.mem_flatMap.mpr ⟨_,hz,prefijo hp ho hc m 1 (by omega)⟩

theorem vacia (m : Nat) : Etapa m [] := by
  intro _ _ _ _ _ _ h
  contradiction

structure Lote (m : Nat) where
  nodos : List Nodo
  prueba : Etapa m nodos

theorem juntar {m : Nat} {zs : List Nodo} (grupos : List (Lote m))
    (h : zs = grupos.flatMap Lote.nodos) : Etapa m zs := by
  intro p t hm hp hc ho hz
  rw [h] at hz
  obtain ⟨g,_,hg⟩ := List.mem_flatMap.mp hz
  exact g.prueba p t hm hp hc ho hg

abbrev Inicio := Etapa 1 [(0,1)]

theorem desdeInicio (v : Inicio) {p : Nat → Nat} {m : Nat} (hm : 0 < m)
    (hp : Colores p m) (hi : Interior p m) (ho : Ordenado p m) : Resultado p m := by
  have h := prefijo hp ho hi 0 1 hm
  exact v p m hm hp hi ho h

theorem completo (v : Inicio) : Completo := by
  intro t ht p m hm hp hi ho
  exact (desdeInicio v hm hp hi ho).1 t ht

theorem veinte (v : Inicio) {p : Nat → Nat} {m d l r k : Nat} (hp : Colores p m)
    (hm : 0 < m) (hd : 0 < d) (hn : largo m d l r = 79)
    (he : Extiende p m d l r k) : m ≤ 20 := by
  obtain ⟨hi,ht⟩ := necesaria hd he
  obtain ⟨f,g,hg,_,cu,_,ho⟩ := normalizar p hp m (Nat.le_refl _)
  have hi' : Interior (f ∘ p) m := by
    intro i h hs hb
    have e := Seis.renombrar f hg.injective [p i, p (i+h), p (i+2*h), p (i+3*h)]
    exact Nat.le_trans (hi i h hs hb) (Nat.le_of_eq e.symm)
  exact (desdeInicio v hm cu hi' ho).2 d l r hd hn
    (fun i h hs hb e1 e2 => ht i h hs hb (hg.injective e1) (hg.injective e2))

def ejemplo20 := leer 20 123211033120032312

theorem alcanza : Colores ejemplo20 20 ∧ Extiende ejemplo20 20 3 1 20 8 := by
  let c := fun j => leer 79
    5035003114250372261172145046365334177255046067357261372113236546740603452410723 j
  have h : Prueba 79 8 ((List.range 79).map c) := by unfold c; decide +kernel
  have he : ∀ i ∈ List.range 20, ejemplo20 i < 4 ∧
      pintar ((List.range 79).map c) (1+1+i*3) = ejemplo20 i := by unfold c; decide +kernel
  exact ⟨fun i hi => (he i (List.mem_range.mpr hi)).1,
    ⟨_,desdeLista h,fun i hi => (he i (List.mem_range.mpr hi)).2⟩⟩

#print axioms completo
#print axioms veinte
#print axioms alcanza
end Erdos160.Prescripciones
