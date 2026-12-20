module

public import Erdos160.Pieza

@[expose] public section
namespace Erdos160.Geometria

abbrev Punto := Nat → Int

def Peso : Nat → Punto → Nat
  | 0, _ => 0
  | n+1, p => Peso n p + (p n).natAbs

def Toca (s : List Punto) (i : Nat) : List Punto := s.filter (fun p => decide (p i ≠ 0))

def Medio (a b c : Punto) := ∀ j, a j + c j = b j + b j

private def aumentar (f : Punto → Int) (i w : Nat) (p : Punto) := f p + w * p i

private def Choca (f : Punto → Int) (i : Nat) (a b c : Punto) (w : Nat) :=
  aumentar f i w a + aumentar f i w c = aumentar f i w b + aumentar f i w b

private noncomputable def evitar (f : Punto → Int) (i : Nat) (a b c : Punto) : Nat := by
  classical
  exact if h : ∃ w, Choca f i a b c w then Classical.choose h else 0

variable {i n w m L : Nat} {s : List Punto} {a b c : Punto} {f : Punto → Int}

private theorem correcto (t : Choca f i a b c w) (h : w ≠ evitar f i a b c) :
    a i + c i = b i + b i := by
  have e : ∃ v, Choca f i a b c v := ⟨_,t⟩
  have g : Choca f i a b c (evitar f i a b c) := by
    unfold evitar
    rw [dite_eq_left e]
    exact Classical.choose_spec e
  have z : ((w : Int) - (evitar f i a b c : Int)) * (a i + c i - (b i + b i)) = 0 := by
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_add]
    unfold Choca aumentar at g t
    omega
  rcases Int.mul_eq_zero.mp z with r | r <;> omega

private noncomputable def prohibidos (s : List Punto) (f : Punto → Int) (i : Nat) :=
  (Toca s i).flatMap fun a => s.flatMap fun b => s.flatMap fun c =>
    [evitar f i a b c, evitar f i b a c, evitar f i b c a]

private theorem cuenta (s : List Punto) (f : Punto → Int) (i : Nat) :
    (prohibidos s f i).length = (Toca s i).length * (s.length * (s.length*3)) := by
  simp [prohibidos,List.length_flatMap,List.map_const']

private theorem fuera (d : List Nat) : ∃ w : Nat, w ≤ d.length ∧ w ∉ d := by
  apply Classical.byContradiction
  intro no
  have s : List.range (d.length+1) ⊆ d := by
    intro w h
    have := List.mem_range.mp h
    exact Classical.byContradiction fun z => no ⟨w,by omega,z⟩
  have := List.nodup_range.length_le_of_subset s
  simp at this
  omega

private theorem paso (x : a ∈ s) (y : b ∈ s) (z : c ∈ s)
    (j : w ∉ prohibidos s f i) (t : Choca f i a b c w) :
    a i + c i = b i + b i := by
  by_cases k : a i + c i = b i + b i
  · exact k
  apply correcto t
  intro r
  apply j
  rw [r]
  have casos : a i ≠ 0 ∨ b i ≠ 0 ∨ c i ≠ 0 := by omega
  rcases casos with g|g|g
  · exact List.mem_flatMap.mpr ⟨a,List.mem_filter.mpr ⟨x,decide_eq_true g⟩,
      List.mem_flatMap.mpr ⟨b,y,List.mem_flatMap.mpr ⟨c,z,by simp⟩⟩⟩
  · exact List.mem_flatMap.mpr ⟨b,List.mem_filter.mpr ⟨y,decide_eq_true g⟩,
      List.mem_flatMap.mpr ⟨a,x,List.mem_flatMap.mpr ⟨c,z,by simp⟩⟩⟩
  · exact List.mem_flatMap.mpr ⟨c,List.mem_filter.mpr ⟨z,decide_eq_true g⟩,
      List.mem_flatMap.mpr ⟨a,x,List.mem_flatMap.mpr ⟨b,y,by simp⟩⟩⟩

def Maximo (s : List Punto) (L : Nat) := L * (s.length * (s.length*3))

private theorem prefijo (s : List Punto) (n L : Nat) (h : ∀ i, (Toca s i).length ≤ L) :
    ∃ f : Punto → Int, (∀ a, (f a).natAbs ≤ Maximo s L * Peso n a) ∧
      ∀ a ∈ s, ∀ b ∈ s, ∀ c ∈ s, f a + f c = f b + f b ↔
        ∀ j < n, a j + c j = b j + b j := by
  induction n with
  | zero => exact ⟨fun _ => 0, by simp⟩
  | succ n ih =>
    obtain ⟨f,fin,anterior⟩ := ih
    obtain ⟨w,lim,libre⟩ := fuera (prohibidos s f n)
    rw [cuenta] at lim
    have le : w ≤ Maximo s L := Nat.le_trans lim (Nat.mul_le_mul_right _ (h n))
    refine ⟨aumentar f n w,?_,?_⟩
    · intro a
      rw [aumentar,Peso,Nat.mul_add]
      apply Nat.le_trans (Int.natAbs_add_le _ _)
      rw [Int.natAbs_mul,Int.natAbs_natCast]
      exact Nat.add_le_add (fin a) (Nat.mul_le_mul_right _ le)
    · intro a x b y c z
      have u := anterior a x b y c z
      have aux (e : a n + c n = b n + b n) :
          aumentar f n w a + aumentar f n w c = aumentar f n w b + aumentar f n w b ↔
            f a + f c = f b + f b := by
        have := congrArg (fun t => (w : Int) * t) e
        simp only [Int.mul_add] at this
        unfold aumentar
        omega
      constructor
      · intro t j hj
        have e := paso x y z libre t
        by_cases k : j = n
        · exact k.symm ▸ e
        · exact u.mp ((aux e).mp t) j (by omega)
      · intro t
        exact (aux (t n (by omega))).mpr (u.mpr fun j hj => t j (by omega))

structure Proyeccion (s : List Punto) (f : Punto → Nat) : Prop where
  separa : ∀ {a b}, a ∈ s → b ∈ s → f a = f b → a = b
  conserva : ∀ {a b c}, a ∈ s → b ∈ s → c ∈ s → (f a + f c = f b + f b ↔ Medio a b c)

/-- Enteros positivos con una cota cuadrática si L y m son constantes. -/
theorem proyectar (s : List Punto) (n L m : Nat) (h : ∀ i, (Toca s i).length ≤ L)
    (peso : ∀ a ∈ s, Peso n a ≤ m) (fin : ∀ a ∈ s, ∀ i, n ≤ i → a i = 0) :
    ∃ f : Punto → Nat, Proyeccion s f ∧ ∀ a ∈ s, 1 ≤ f a ∧ f a ≤ 2*(Maximo s L * m)+1 := by
  obtain ⟨f,lim,eq⟩ := prefijo s n L h
  let M := Maximo s L * m
  let g (a : Punto) := (f a + M + 1).toNat
  have bound (a : Punto) (x : a ∈ s) : (f a).natAbs ≤ M :=
    Nat.le_trans (lim a) (Nat.mul_le_mul_left _ (peso _ x))
  have p (a : Punto) (x : a ∈ s) : (g a : Int) = f a + M + 1 :=
    Int.toNat_of_nonneg (by have := bound a x; omega)
  have conserva {a b c : Punto} (x : a ∈ s) (y : b ∈ s) (z : c ∈ s) :
      g a + g c = g b + g b ↔ Medio a b c := by
    have := p a x
    have := p b y
    have := p c z
    constructor
    · intro t j
      by_cases hj : j < n
      · exact (eq a x b y c z).mp (by omega) _ hj
      · rw [fin _ x j (by omega),fin _ y j (by omega),fin _ z j (by omega)]
    · intro t
      have e := (eq a x b y c z).mpr fun j _ => t j
      omega
  refine ⟨g,⟨?_,conserva⟩,?_⟩
  · intro a b x y t
    have u := (conserva x y x).mp (by omega)
    exact funext fun j => by have := u j; omega
  · intro a x
    have := p a x
    have := bound a x
    change 1 ≤ g a ∧ g a ≤ 2*M+1
    omega

#print axioms proyectar

end Erdos160.Geometria
