module

@[expose] public section
namespace Erdos155

/-- Índices de 0 a m−1. Las posiciones posteriores no cuentan. -/
structure Regla (m : Nat) (p : Nat → Nat) : Prop where
  crece : ∀ i j, i < j → j < m → p i < p j
  unica : ∀ i j a b, i < j → j < m → a < b → b < m →
    p j - p i = p b - p a → i = a ∧ j = b

/-- En coordenadas trasladadas, el intervalo de N enteros es [0,N). -/
def Cabe (m N : Nat) := ∃ p, Regla m p ∧ ∀ i < m, p i < N

theorem Regla.inferior {m : Nat} {p : Nat → Nat} (h : Regla m p) (i : Nat)
    (hi : i < m) : i ≤ p i := by
  induction i with
  | zero => omega
  | succ i ih =>
    have := h.crece i (i+1) (by omega) hi
    have := ih (by omega)
    omega

theorem Cabe.cota {m N : Nat} (h : Cabe m N) : m ≤ N := by
  obtain ⟨p,hp,hN⟩ := h
  by_cases hm : m = 0
  · omega
  · have := hp.inferior (m-1) (by omega)
    have := hN (m-1) (by omega)
    omega

theorem Cabe.mono {m N m' N' : Nat} (h : Cabe m N) (hm : m' ≤ m) (hN : N ≤ N') :
    Cabe m' N' := by
  obtain ⟨p,hp,hc⟩ := h
  exact ⟨p, ⟨fun i j a b => hp.crece i j a (by omega),
    fun i j a b hij hj hab hb => hp.unica i j a b hij (by omega) hab (by omega)⟩,
    fun i hi => Nat.lt_of_lt_of_le (hc i (by omega)) hN⟩

theorem potencias (m : Nat) : Cabe m (2^m) := by
  have crece (i j : Nat) (h : i < j) : 2^i < 2^j := Nat.pow_lt_pow_right (by decide) h
  refine ⟨fun i => 2^i, ⟨fun i j h _ => crece i j h, ?_⟩, fun i => crece i m⟩
  have cota (i j : Nat) (h : i < j) : 2^i * 2 ≤ 2^j := by
    rw [← Nat.pow_succ]
    exact Nat.pow_le_pow_right (by decide) h
  intro i j a b ij _ ab _ e
  have := cota i j ij
  have := cota a b ab
  have := Nat.two_pow_pos i
  have := Nat.two_pow_pos a
  change 2^j - 2^i = 2^b - 2^a at e
  have jb : j = b := by
    rcases Nat.lt_trichotomy j b with lt|eq|gt
    · have := cota j b lt; omega
    · exact eq
    · have := cota b j gt; omega
  subst b
  refine ⟨?_,rfl⟩
  rcases Nat.lt_trichotomy i a with lt|eq|gt
  · have := crece i a lt; omega
  · exact eq
  · have := crece a i gt; omega

theorem minimo (P : Nat → Prop) (n : Nat) (h : P n) :
    ∃ k, P k ∧ ∀ i, P i → k ≤ i := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h' : ∃ i, i < n ∧ P i
    · obtain ⟨i,hi,hp⟩ := h'
      exact ih i hi hp
    · exact ⟨n,h,fun i hp => Nat.le_of_not_gt fun lt => h' ⟨i,lt,hp⟩⟩

noncomputable def J (m : Nat) := Classical.choose (minimo (Cabe m) _ (potencias m))

theorem optimo (m : Nat) : Cabe m (J m) :=
  (Classical.choose_spec (minimo (Cabe m) _ (potencias m))).1

theorem cabe {m N : Nat} : Cabe m N ↔ J m ≤ N :=
  ⟨(Classical.choose_spec (minimo (Cabe m) _ (potencias m))).2 N,
    fun h => (optimo m).mono (Nat.le_refl _) h⟩

theorem indice (m : Nat) : m ≤ J m := (optimo m).cota

theorem anterior {i j : Nat} (lt : i < j) : J i < J j := by
  obtain ⟨p,hp,hN⟩ := optimo j
  have hi := hN i lt
  have h : Cabe i (p i) := by
    exact ⟨p, ⟨fun x y a b => hp.crece x y a (by omega),
      fun x y a b u v w z => hp.unica x y a b u (by omega) w (by omega)⟩,
      fun x hx => hp.crece x i hx lt⟩
  exact Nat.lt_of_le_of_lt (cabe.mp h) hi

theorem maximo (N : Nat) : ∃ m, ∀ j, J j ≤ N ↔ j ≤ m := by
  have ne : N < J (N+1) := by have := indice (N+1); omega
  obtain ⟨k,hk,h⟩ := minimo (fun i => N < J i) _ ne
  have cero : J 0 ≤ N := cabe.mp ⟨fun _ => 0, ⟨by intros; omega, by intros; omega⟩,
    by intros; omega⟩
  have pos : 0 < k := by
    by_cases e : k = 0
    · subst k; omega
    · omega
  refine ⟨k-1,fun j => ⟨fun hj => ?_,fun hj => ?_⟩⟩
  · rcases Nat.lt_trichotomy j k with lt|eq|gt
    · omega
    · subst j; omega
    · have := anterior gt; omega
  · exact Nat.le_of_not_gt fun gt => by have := h j gt; omega

noncomputable def F (N : Nat) := Classical.choose (maximo N)

theorem umbral {m N : Nat} : J m ≤ N ↔ m ≤ F N :=
  Classical.choose_spec (maximo N) m

theorem maxSidon {m N : Nat} : Cabe m N ↔ m ≤ F N := cabe.trans umbral

def Vale (k : Nat) := ∃ N₀, ∀ N ≥ N₀, F (N + k) ≤ F N + 1

theorem criterio (k : Nat) :
    Vale k ↔ ∃ M, ∀ m ≥ M, J m + k ≤ J (m+1) := by
  constructor
  · rintro ⟨N₀,h⟩
    refine ⟨N₀+1, fun m hm => ?_⟩
    have := indice m
    have c := h (J m - 1) (by omega)
    have f : ¬ m ≤ F (J m - 1) := fun le => by have := umbral.mpr le; omega
    have g : ¬ J (m+1) ≤ J m - 1 + k := fun le => by have := umbral.mp le; omega
    omega
  · rintro ⟨M,h⟩
    refine ⟨J M, fun N hN => ?_⟩
    have := umbral.mp hN
    have c := h (F N+1) (by omega)
    have f : ¬ J (F N+1) ≤ N := fun le => by have := umbral.mp le; omega
    have g : ¬ F N + 1 + 1 ≤ F (N+k) := fun le => by have := umbral.mpr le; omega
    omega

theorem completo : (∀ k, 1 ≤ k → Vale k) ↔
    ∀ b, ∃ M, ∀ m ≥ M, J m + b ≤ J (m+1) := by
  constructor
  · intro h b
    obtain ⟨M,c⟩ := (criterio (b+1)).mp (h _ (by omega))
    exact ⟨M, fun m hm => by have := c m hm; omega⟩
  · exact fun h k _ => (criterio k).mpr (h k)

end Erdos155
