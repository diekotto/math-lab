module

public import Erdos160.EscalasDatos
public import Erdos160.Seis

@[expose] public section
namespace Erdos160.Escalas
open Mascaras

theorem ok {w : Nat} (h : Valida w) : Colorea 79 8 (leer w) := by
  have control : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, ∀ c ∈ List.range 8, ∀ d ∈ List.range 8,
      Grupos.tres a b c d = true → 3 ≤ [a,b,c,d].eraseDups.length := by decide +kernel
  have hc (i : Nat) : leer w i ∈ List.range 8 :=
    List.mem_range.mpr (Nat.mod_lt _ (by decide : 0 < 8))
  refine ⟨fun i _ _ => List.mem_range.mp (hc i), ?_⟩
  intro i d hi hd hb
  have v := todas (leer w) (i:=i-1) (h:=d) (by omega) (h d (List.mem_range.mpr (by omega)) hd)
  rw [show i - 1 + 1 = i by omega] at v
  exact control _ (hc _) _ (hc _) _ (hc _) _ (hc _) v

/-- El primer número guarda las cifras del prefijo en base cuatro.
    El segundo, la menor cota estricta de los colores leídos. -/
def codigo (p : Nat → Nat) : Nat → Nodo
  | 0 => (0,0)
  | n+1 => (4*(codigo p n).1+p n, max (codigo p n).2 (p n+1))

def Ordenado (p : Nat → Nat) (n : Nat) : Prop :=
  ∀ j, j < n → p j ≤ (codigo p j).2

def Colores (p : Nat → Nat) (m : Nat) : Prop := ∀ j, j < m → p j < 4

def Interior (p : Nat → Nat) (m : Nat) : Prop :=
  ∀ i h, 0 < h → i+3*h < m →
    3 ≤ [p i, p (i+h), p (i+2*h), p (i+3*h)].eraseDups.length

abbrev Cuatro (p : Nat → Nat) := Colores p 19
abbrev Interna (p : Nat → Nat) := Interior p 19

def Bordes (p : Nat → Nat) (a d : Nat) : Prop :=
  ∀ i h, 0 < h → i+2*h < 19 → p i = p (i+h) → p i = p (i+2*h) →
    a+i*d ≤ h*d ∧ 79 < a+(i+3*h)*d

theorem cifra {p : Nat → Nat} {l : Nat} (hp : Colores p l) {n j : Nat} (hn : n ≤ l) (hj : j < n) :
    ver (codigo p n).1 (n-1-j) = p j := by
  induction n with
  | zero => omega
  | succ n ih =>
    have h := hp n (by omega)
    rw [codigo]
    simp only [ver, Nat.add_sub_cancel]
    by_cases hjn : j = n
    · subst j
      simp only [Nat.sub_self, Nat.mul_zero, Nat.shiftRight_zero, Nat.mul_add_mod,
        Nat.mod_eq_of_lt h]
    · have ht : (4*(codigo p n).1+p n) >>> 2 = (codigo p n).1 := by
        rw [Nat.shiftRight_eq_div_pow]
        change (4*(codigo p n).1+p n) / 4 = _
        omega
      rw [show 2*(n-j) = 2 + 2*(n-1-j) by omega, Nat.shiftRight_add, ht]
      exact ih (by omega) (by omega)

theorem prefijo {p : Nat → Nat} {l : Nat} (hp : Colores p l) (ho : Ordenado p l) (hc : Interior p l)
    (r n : Nat) (h : r+n ≤ l) : codigo p (r+n) ∈ generar r (codigo p r) n := by
  induction n with
  | zero => simp [generar]
  | succ n ih =>
    let m := r+n
    have hm : m < l := by unfold m; omega
    rw [generar]
    apply List.mem_flatMap.mpr
    refine ⟨codigo p m, ih (by omega), List.mem_filter.mpr ⟨?_, ?_⟩⟩
    · exact List.mem_map.mpr ⟨p m, List.mem_range.mpr (by
        have := hp m hm
        have := ho m hm
        omega), rfl⟩
    · apply List.all_eq_true.mpr
      intro i hi
      have hh := List.mem_range.mp hi
      let d := i+1
      let j := m-3*d
      have hd : 0 < d ∧ j+3*d=m := by unfold j d m; omega
      have eq (a : Nat) (ha : a ≤ m) : ver (codigo p (m+1)).1 a = p (m-a) := by
        simpa [Nat.sub_sub_self ha] using cifra hp (n:=m+1) (j:=m-a) (by omega) (by omega)
      change Grupos.tres (ver (codigo p (m+1)).1 (3*d)) (ver (codigo p (m+1)).1 (2*d))
        (ver (codigo p (m+1)).1 d) (ver (codigo p (m+1)).1 0) = true
      rw [eq _ (by omega),eq _ (by omega),eq _ (by omega),eq _ (by omega),
        show m-3*d = j from rfl, show m-2*d = j+d by omega, show m-d = j+2*d by omega,
        show m-0 = j+3*d by omega]
      have control : ∀ a ∈ List.range 4, ∀ b ∈ List.range 4, ∀ c ∈ List.range 4, ∀ e ∈ List.range 4,
          3 ≤ [a,b,c,e].eraseDups.length → Grupos.tres a b c e = true := by decide +kernel
      exact control _ (List.mem_range.mpr (hp _ (by omega))) _ (List.mem_range.mpr (hp _ (by omega)))
        _ (List.mem_range.mpr (hp _ (by omega))) _ (List.mem_range.mpr (hp _ (by omega)))
        (hc j d hd.1 (by omega))


/-- Los índices de p van de cero a dieciocho. El comienzo a se cuenta desde uno. -/
def Cabe (a d : Nat) : Prop := 1 ≤ a ∧ 1 ≤ d ∧ a+18*d ≤ 79

def Extiende (p : Nat → Nat) (a d k : Nat) : Prop :=
  ∃ c, Colorea 79 k c ∧ ∀ j, j < 19 → c (a+j*d) = p j

theorem lugar {p : Nat → Nat} (hp : Cuatro p) {a d : Nat} (hc : Cabe a d)
    (ht : Bordes p a d) : (a,d) ∈ lugares (codigo p 19).1 := by
  obtain ⟨ha, hd, hn⟩ := hc
  apply List.mem_filter.mpr
  constructor
  · have h : d ∈ [1,2,3,4] := by simp; omega
    exact List.mem_flatMap.mpr ⟨d,h,List.mem_map.mpr ⟨a-1, List.mem_range.mpr (by omega),
      by rw [show a-1+1 = a by omega]⟩⟩
  apply List.all_eq_true.mpr
  rintro ⟨i,h⟩ he
  obtain ⟨hs,he⟩ := List.mem_filter.mp he
  obtain ⟨q,hq,eq⟩ := List.mem_flatMap.mp hs
  obtain ⟨j,hj,e⟩ := List.mem_map.mp eq
  simp only [Prod.mk.injEq] at e
  obtain ⟨rfl,rfl⟩ := e
  have lt := List.mem_range.mp hj
  have hv (s : Nat) (l : s < 19) : patron (codigo p 19).1 s = p s :=
    cifra hp (Nat.le_refl _) l
  simp only [Bool.and_eq_true, beq_iff_eq] at he
  rw [hv _ (by omega), hv _ (by omega), hv _ (by omega)] at he
  exact decide_eq_true (ht _ _ (by omega) (by omega) he.1 he.2)

theorem ordenada (gs : List (Nodo × List Ficha))
    (inicio : generar 0 (0,0) 7 = gs.map Prod.fst) (todo : ∀ g ∈ gs, GrupoCompleto g)
    {p : Nat → Nat} (hp : Cuatro p) (ho : Ordenado p 19) (hc : Interna p)
    {a d : Nat} (h : Cabe a d) (ht : Bordes p a d) : Extiende p a d 8 := by
  have pre := prefijo hp ho hc 0 7 (by decide)
  change codigo p 7 ∈ generar 0 (0,0) 7 at pre
  rw [inicio] at pre
  obtain ⟨g, hg, eg⟩ := List.mem_map.mp pre
  obtain ⟨cubre, valido⟩ := todo g hg
  have fin := prefijo hp ho hc 7 12 (by decide)
  have he : (codigo p 19).1 ∈ g.2.map Prod.fst := by
    rw [← cubre, eg]
    exact List.mem_map.mpr ⟨_, fin, rfl⟩
  obtain ⟨e, he, ep⟩ := List.mem_map.mp he
  obtain ⟨largo, ve⟩ := valido e he
  have hl : (a, d) ∈ ((lugares e.1).zip e.2).map Prod.fst := by
    rw [List.map_fst_zip (Nat.le_of_eq largo), ep]
    exact lugar hp h ht
  obtain ⟨⟨⟨b,t⟩,w⟩, hw, eq⟩ := List.mem_map.mp hl
  obtain ⟨vv,vp⟩ := ve _ hw
  change (b,t) = (a,d) at eq
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj eq
  refine ⟨leer w, ok vv, fun j hj => ?_⟩
  have hj' := vp j (List.mem_range.mpr hj)
  rw [ep] at hj'
  exact hj'.trans (cifra hp (Nat.le_refl 19) hj)

private def permuta (a b x : Nat) := if x=a then b else if x=b then a else x

private theorem coincide {p q : Nat → Nat} (i : Nat) (he : ∀ j, j < i → p j = q j) :
    codigo p i = codigo q i := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [codigo, codigo, he i (by omega), ih (fun j hj => he j (by omega))]

private theorem anterior (p : Nat → Nat) {i j : Nat} (hj : j < i) : p j < (codigo p i).2 := by
  induction i with
  | zero => omega
  | succ i ih =>
    simp only [codigo]
    by_cases h : j=i
    · subst j; omega
    · have := ih (by omega)
      omega

theorem normalizar (p : Nat → Nat) {l : Nat} (hp : Colores p l) (m : Nat) (hm : m ≤ l) :
    ∃ f g : Nat → Nat, Function.LeftInverse g f ∧ Function.LeftInverse f g ∧
      Colores (f ∘ p) l ∧ (∀ k, 4 ≤ k → ∀ y, y < k → g y < k) ∧ Ordenado (f ∘ p) m := by
  induction m with
  | zero => exact ⟨id, id, fun _ => rfl, fun _ => rfl, hp, fun _ _ _ h => h, by intro j h; omega⟩
  | succ m ih =>
    obtain ⟨f,g,hg,hf,cu,och,ord⟩ := ih (by omega)
    let q := f ∘ p
    let a := (codigo q m).2
    let b := q m
    by_cases h : b ≤ a
    · refine ⟨f,g,hg,hf,cu,och,?_⟩
      intro i hi
      by_cases e : i=m
      · subst i; exact h
      · exact ord i (by omega)
    have hb : b < 4 := cu m hm
    let t := permuta a b
    have inv : Function.LeftInverse t t := by
      intro x
      simp only [t, permuta]
      repeat' first | omega | split
    have fijo (i : Nat) (hi : i < m) : ((t ∘ f) ∘ p) i = q i := by
      have hl : q i < a := anterior q hi
      change permuta a b (q i) = q i
      unfold permuta; repeat' first | omega | split
    refine ⟨t ∘ f, g ∘ t, fun x => ?_, fun x => ?_, ?_, ?_, ?_⟩
    · simp [Function.comp, inv (f x), hg x]
    · simp [Function.comp, hf (t x), inv x]
    · intro i hi
      have hi' : q i < 4 := cu i hi
      change permuta a b (q i) < 4
      unfold permuta; repeat' first | omega | split
    · intro k hk i hi
      apply och k hk
      unfold t permuta; repeat' first | omega | split
    · intro i hi
      rw [coincide (q:=q) i (fun j hj => fijo _ (by omega))]
      by_cases e : i=m
      · subst i
        change permuta a b b ≤ a
        unfold permuta; repeat' first | omega | split
      · rw [fijo _ (by omega)]
        exact ord _ (by omega)

theorem completa (gs : List (Nodo × List Ficha))
    (inicio : generar 0 (0,0) 7 = gs.map Prod.fst) (todo : ∀ g ∈ gs, GrupoCompleto g)
    {p : Nat → Nat} (hp : Cuatro p) {a d : Nat} (h : Cabe a d)
    (hc : Interna p) (ht : Bordes p a d) : Extiende p a d 8 := by
  obtain ⟨f,g,hg,hf,cu,och,ord⟩ := normalizar p hp 19 (by decide)
  have hc' : Interna (f ∘ p) := by
    intro i r hr hb
    have v := Seis.renombrar f hg.injective [p i, p (i+r), p (i+2*r), p (i+3*r)]
    exact Nat.le_trans (hc i r hr hb) (Nat.le_of_eq v.symm)
  have ht' : Bordes (f ∘ p) a d :=
    fun i r hr hb h1 h2 => ht i r hr hb (hg.injective h1) (hg.injective h2)
  obtain ⟨c, hv, eq⟩ := ordenada gs inicio todo cu ord hc' h ht'
  refine ⟨g ∘ c, ⟨fun i hi hj => och 8 (by decide) _ (hv.1 i hi hj), ?_⟩, ?_⟩
  · intro i r hi hr hb
    have v := Seis.renombrar g hf.injective [c i,c (i+r),c (i+2*r),c (i+3*r)]
    exact Nat.le_trans (hv.2 i r hi hr hb) (Nat.le_of_eq v.symm)
  · intro i hi
    change g (c (a+i*d)) = p i
    rw [eq i hi]; exact hg (p i)

private theorem tresIguales (x y : Nat) :
    [x,y,y,y].eraseDups.length < 3 ∧ [y,y,y,x].eraseDups.length < 3 := by
  by_cases e : x = y
  · subst x; simp [List.eraseDups_cons]
  · simp [List.eraseDups_cons, beq_eq_false_iff_ne.mpr e, beq_eq_false_iff_ne.mpr (Ne.symm e)]

theorem necesaria {p : Nat → Nat} {a d k : Nat} (ha : Cabe a d) (he : Extiende p a d k) :
    Interna p ∧ Bordes p a d := by
  obtain ⟨c,hc,eq⟩ := he
  obtain ⟨aa,dd,ad⟩ := ha
  have act (i h : Nat) : a+(i+h)*d = a+i*d+h*d := by rw [Nat.add_mul, Nat.add_assoc]
  have dos (i h : Nat) : a+(i+2*h)*d = a+i*d+2*(h*d) := by rw [act, Nat.mul_assoc]
  have tres (i h : Nat) : a+(i+3*h)*d = a+i*d+3*(h*d) := by rw [act, Nat.mul_assoc]
  have limite (i : Nat) (hi : i < 19) : a+i*d ≤ 79 :=
    Nat.le_trans (Nat.add_le_add_left (Nat.mul_le_mul_right d (by omega : i ≤ 18)) a) ad
  constructor
  · intro i h hh hj
    have r := hc.2 (a+i*d) (h*d) (by omega) (Nat.mul_pos hh dd) (by rw [← tres]; exact limite _ hj)
    rw [← act, ← dos, ← tres,eq i (by omega),eq _ (by omega),eq _ (by omega),eq _ (by omega)] at r
    exact r
  · intro i h hh hj e1 e2
    have iz := limite _ hj
    rw [dos] at iz
    have un := eq (i+h) (by omega)
    have dos' := eq (i+2*h) hj
    rw [act, ← e1] at un
    rw [dos, ← e2] at dos'
    constructor
    · apply Nat.le_of_not_gt
      intro ht
      have r := hc.2 (a+i*d-h*d) (h*d) (by omega) (Nat.mul_pos hh dd) (by omega)
      rw [show a+i*d-h*d+h*d=a+i*d by omega,
          show a+i*d-h*d+2*(h*d)=a+i*d+h*d by omega,
          show a+i*d-h*d+3*(h*d)=a+i*d+2*(h*d) by omega, eq i (by omega),un,dos'] at r
      exact Nat.not_lt_of_le r (tresIguales _ _).1
    · rw [tres]
      apply Nat.lt_of_not_ge
      intro ht
      have r := hc.2 (a+i*d) (h*d) (by omega) (Nat.mul_pos hh dd) ht
      rw [eq i (by omega), un, dos'] at r
      exact Nat.not_lt_of_le r (tresIguales _ _).2

def Restringida (n d : Nat) : Prop :=
  ∃ (a : Nat) (c : Nat → Nat) (s : List Nat), 1 ≤ a ∧ 1 ≤ d ∧ a+18*d ≤ n ∧
    Colorea n 7 c ∧ s.length ≤ 4 ∧ ∀ j, j < 19 → c (a+j*d) ∈ s

/-- Cuatro exclusiones obtenidas por enumeración externa. -/
def Cortes : Prop :=
  ¬Restringida 68 1 ∧ ¬Restringida 59 2 ∧ ¬Restringida 71 3 ∧ ¬Restringida 73 4

theorem recortar {n m d : Nat} (h : Restringida n d) (hm : 18*d < m) (hmn : m ≤ n) :
    Restringida m d := by
  obtain ⟨a,c,s,ha,hd,hn,hc,hs,hp⟩ := h
  let r := min (a-1) (n-m)
  have he : r < a ∧ a+18*d ≤ r+m ∧ r+m ≤ n := by unfold r; omega
  refine ⟨a-r,fun i => c (r+i),s, by omega,hd,by omega,⟨?_,?_⟩,hs,?_⟩
  · intro i hi hj
    exact hc.1 _ (by omega) (by omega)
  · intro i k hi hk hb
    simpa only [Nat.add_assoc] using hc.2 (r+i) k (by omega) hk (by omega)
  · intro j hj
    change c (r+(a-r+j*d)) ∈ s
    rw [show r+(a-r+j*d) = a+j*d by omega]
    exact hp j hj

theorem cotas (hc : Cortes) {n d : Nat} (hd : d ≤ 4) (h : Restringida n d) :
    (d=1 ∧ n≤67) ∨ (d=2 ∧ n≤58) ∨ (d=3 ∧ n≤70) := by
  have pos : 1 ≤ d := by obtain ⟨_,_,_,_,e,_⟩ := h; exact e
  obtain ⟨h1,h2,h3,h4⟩ := hc
  rcases (by omega : d=1 ∨ d=2 ∨ d=3 ∨ d=4) with rfl | rfl | rfl | rfl
  · exact .inl ⟨rfl,Nat.le_of_not_gt fun x => h1 (recortar h (by decide) x)⟩
  · exact .inr (.inl ⟨rfl,Nat.le_of_not_gt fun x => h2 (recortar h (by decide) x)⟩)
  · exact .inr (.inr ⟨rfl,Nat.le_of_not_gt fun x => h3 (recortar h (by decide) x)⟩)
  · apply False.elim
    apply h4
    apply recortar h (by decide)
    obtain ⟨_,_,_,_,_,_,_⟩ := h
    omega

private def decimales (n w : Nat) : List Nat :=
  (List.range n).map fun i => (w / 10^(n-1-i)) % 10

private theorem ejemplo (n d a w : Nat) (s : List Nat)
    (h : 1 ≤ a ∧ 1 ≤ d ∧ a+18*d ≤ n ∧ Prueba n 7 (decimales n w) ∧ s.length ≤ 4 ∧
      ∀ j ∈ List.range 19, pintar (decimales n w) (a+j*d) ∈ s) : Restringida n d := by
  obtain ⟨ha,hd,hn,hc,hs,hj⟩ := h
  exact ⟨a,_,s,ha,hd,hn,desdeLista hc,hs,fun i hi => hj i (List.mem_range.mpr hi)⟩

theorem alcanzadas : Restringida 67 1 ∧ Restringida 58 2 ∧ Restringida 70 3 :=
  ⟨ejemplo 67 1 44 102234452165301303545611060241633244524525003161361310036610642524
      [0,1,3,6] (by decide +kernel),
   ejemplo 58 2 20 12133455136005450136224131640626025452311432016264564650
      [1,2,4,6] (by decide +kernel),
   ejemplo 70 3 8 12134526511436300624340551655401432362600343551656421405323613262060
      [3,4,5,6] (by decide +kernel)⟩

theorem inferior (cortes : Cortes) {p : Nat → Nat} {a d k : Nat} (hp : Cuatro p)
    (ha : Cabe a d) (he : Extiende p a d k) : 8 ≤ k := by
  apply Nat.le_of_not_gt
  intro hk
  obtain ⟨c,hc,eq⟩ := he
  obtain ⟨aa,dd,ad⟩ := ha
  have res : Restringida 79 d := by
    refine ⟨a,c,List.range 4,aa,dd,ad,⟨fun i hi hj => ?_,hc.2⟩,by decide,?_⟩
    · have := hc.1 i hi hj
      omega
    · intro j hj
      rw [eq j hj]
      exact List.mem_range.mpr (hp j hj)
  have := cotas cortes (by omega) res
  omega

/-- El mismo patrón funciona en todos los comienzos y pasos. -/
def universal (j : Nat) := (12321103312003231 / 10^(18-j)) % 10

theorem universalLocal (a d : Nat) : Cuatro universal ∧ Interna universal ∧ Bordes universal a d := by
  have hc : ∀ j ∈ List.range 19, universal j < 4 := by decide +kernel
  have hf : ∀ i ∈ List.range 19, ∀ h ∈ List.range 19, 0 < h → i+3*h < 19 →
      3 ≤ [universal i,universal (i+h),universal (i+2*h),universal (i+3*h)].eraseDups.length := by
    decide +kernel
  have ht : ∀ i ∈ List.range 19, ∀ h ∈ List.range 19, 0 < h → i+2*h < 19 →
      universal i = universal (i+h) → universal i = universal (i+2*h) → False := by decide +kernel
  exact ⟨fun i hi => hc i (List.mem_range.mpr hi), fun i h hh hj =>
    hf i (List.mem_range.mpr (by omega)) h (List.mem_range.mpr (by omega)) hh hj,
    fun i h hh hj e1 e2 => (ht i (List.mem_range.mpr (by omega))
      h (List.mem_range.mpr (by omega)) hh hj e1 e2).elim⟩

/-- La suficiencia con ocho colores no usa exclusiones externas. -/
theorem locales (p : Nat → Nat) (hp : Cuatro p) (a d : Nat) (h : Cabe a d) :
    Extiende p a d 8 ↔ Interna p ∧ Bordes p a d := by
  obtain ⟨gs,inicio,todo⟩ := catalogo
  exact ⟨necesaria h, fun h' => completa gs inicio todo hp h h'.1 h'.2⟩

theorem mismaPalabra (a d : Nat) (h : Cabe a d) : Extiende universal a d 8 :=
  (locales _ (universalLocal a d).1 a d h).mpr (universalLocal a d).2

/-- La necesidad de ocho colores depende de las cuatro exclusiones de Cortes. -/
theorem exacta (hc : Cortes) (p : Nat → Nat) (hp : Cuatro p) (a d k : Nat) (h : Cabe a d) :
    Extiende p a d k ↔ Interna p ∧ Bordes p a d ∧ 8 ≤ k := by
  constructor
  · intro he
    have := necesaria h he
    exact ⟨this.1, this.2, inferior hc hp h he⟩
  · rintro ⟨hi, ht, hk⟩
    obtain ⟨c, hv, eq⟩ := (locales p hp a d h).mpr ⟨hi, ht⟩
    exact ⟨c,⟨fun i hs hu => Nat.lt_of_lt_of_le (hv.1 i hs hu) hk,hv.2⟩,eq⟩

#print axioms alcanzadas
#print axioms cotas
#print axioms locales
#print axioms mismaPalabra
#print axioms exacta
end Erdos160.Escalas
