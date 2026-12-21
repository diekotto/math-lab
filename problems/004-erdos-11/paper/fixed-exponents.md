# Global density optima for 25 and 26 powers of two

**A finite-exponent variant of Erdős problem 11** · Math Lab · 21 December 2026

[Standalone certificate](../experiments/global_check.py) · [Earlier review](https://erdosproblemaday.com/submission/7fa8wy) · [Problem](https://erdosproblemaday.com/problem/11)

For a finite set $E$ of distinct positive exponents let $D(E)$ denote the natural density, relative to odd positive integers $n$, for which $n-2^a$ is positive and squarefree for some $a\in E$. Put $\mu(E)=1-D(E)$.

**Theorem.** The following sets minimize $\mu$ over **all** sets of their respective sizes. There is no upper bound on competing exponents.

~~~text
A = {3,5,6,15,17,19,20,21,22,24,25,28,29,30,31,32,33,34,36,44,47,56,58,60,67}
B = {1,3,5,8,10,12,16,19,20,24,27,32,34,35,38,41,42,43,44,46,48,49,51,53,57,60}
~~~

At both sizes, equality holds precisely for sets with the same three-prime histogram as the corresponding witness and no further collisions at primes $p\ge11$. The original conjecture about every sufficiently large odd integer remains open. Any one finite set misses an arithmetic progression, by prescribing a different odd prime square to divide each difference.

[Maxim Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb) proved optimality of the initial segment through 24 and showed it fails at 25. His reviewer supplied $R=\{1,2,4,\ldots,24,46,63\}$. The [review of our 25-set](https://erdosproblemaday.com/submission/7fa8wy) confirmed the improvement over $R$ but left global optimality unchecked. Here we give a different, computational proof for both sizes. It starts before the case split and does not assume either final family. The [25](../proofs/optimo.md) and [26](../proofs/optimo26.md) case arguments provide separate checks.

## 1. Sieve and direction of comparison

Label the $k$ exponents. At an odd prime $p$, each occupied residue of $2^a$ modulo $p^2$ gives one block of labels. A uniformly chosen residue for $n$ deletes its block, possibly empty. Each nonempty block has probability $1/p^2$. For a finite prime cut these experiments are independent by the Chinese remainder theorem, including conditioning on odd $n$. Nonpositive differences affect finitely many inputs. For each exponent and $n\le N$, positive differences with a square divisor $p^2$, $p>Y$, occur at most $N/Y+\sqrt N$ times. Divide by the number of odd inputs, let $N$ tend to infinity and then $Y$ tend to infinity. This gives existence of the stated density and the infinite experiment.

Splitting a block using an empty outcome can only decrease the probability of deleting everything. With all other outcomes fixed, if any labels remain, the last prime finishes them with probability $1/p^2$ exactly when they lie in one block. Refinement can only destroy this condition. Apply this first to finite cuts and pass to the limit. This is Rakhmanov's relaxation.

Split all blocks into singletons for $p\ge11$. The orders modulo $9,25,49$ are $6,20,21$. Put the classes modulo 6 into two rows by parity and three columns modulo 3. The blocks $P$ modulo 20 lie within rows, with capacity ten per row. The blocks $Q$ modulo 21 lie within columns, with capacity seven per column. Split until each line with $n$ labels uses $\min(n,\mathrm{capacity})$ nonempty blocks. These operations favor the competitor. Both witnesses already meet all these conditions. The checker verifies the orders, the occupied classes and that no $p\ge11$ satisfies $p^2\mid 2^d-1$ for $1\le d\le64$. After removing 3, 5 and 7, trial division through the changing cube root leaves at most two prime factors with multiplicity, so a square test suffices.

Let $h_j$ count the $11025=9\cdot25\cdot49$ outcome triples deleting exactly $j$ labels. The actual witness histograms, beginning at zero and omitting trailing zeros, are

~~~text
A    420 1554 1224 435 1226 2986 2282  792 106
B    420 1452 1233 504 1051 2346 2691 1106 216 6
~~~

If $F_m$ is the probability that the singleton primes delete $m$ specified labels, the scaled relaxed failure is $L(h)=\sum_j h_j F_{k-j}$. Every $F_m$ is positive by assigning distinct primes. The sequence is nonincreasing.

## 2. A positive linear comparison

We need $140F_m<F_{m-1}$ for $17\le m\le26$. Bounds $u_m$ for the ratios will hold also after any finite number of singleton primes have been omitted. For a remaining prime $p$, write $G_i$ for the probabilities omitting $p$ as well. In this paragraph $F_i$ refers to the current prime set. For $m\ge2$,

$$
p^2 F_{m-1}=(p^2-m+1)G_{m-1}+(m-1)G_{m-2},
\qquad F_m\le\sum_p G_{m-1}/p^2.
$$

The first identity conditions on $p$. The second takes a union over primes deleting the last label. Substituting $G_{m-1}\le u_{m-1}G_{m-2}$ gives the following upper bound, using all primes from 11 in the sum. Start with $u_0=1$, so the first step is the union bound. Round each summand upwards to a multiple of $10^{-9}$ and set

$$
u_m=\frac1{4000}+\sum_{11\le p\le4000}
\left\lceil\frac{u_{m-1}}{p^2u_{m-1}+(m-1)(1-u_{m-1})}\right\rceil_* .
$$

The summand increases with $u_{m-1}$ and is at most $1/p^2$ for $0<u_{m-1}\le1$. The tail is bounded by the sum over all integers beyond 4000. The checker confirms these conditions, $10^9u_{17}=7119126$ and $140u_m<1$ through 26 starting at 17.

Let $c=k-16$. Cap deletion counts at $c$, merging larger outcomes into bin $c$. This only lowers $L$. For this capped histogram define

$$
T_i(h)=\sum_{j=i}^{c}140^{j-i}h_j,\qquad 0\le i\le c.
$$

Since $h_i=T_i-140T_{i+1}$ with $T_{c+1}=0$,

$$
L(h)=F_kT_0+\sum_{i=1}^{c}(F_{k-i}-140F_{k-i+1})T_i.
$$

**Every coefficient is strictly positive.** It suffices to minimize each integer $T_i$ separately. This avoids any assumption that histogram order is lexicographic.

## 3. The only preliminary exclusion

Neither witness reaches bin $c$. Its $L/F_{17}$ is at most $T_0/140^{k-17}$, which the checker bounds strictly below 113 for A and 8 for B. Hence one outcome deleting at least $c$ loses, since $F_{16}>140F_{17}$. For B even eight outcomes deleting nine lose.

For a cell $C$ and a single block $H$ of either family we may therefore require

$$
|C\cup H|\le7.
$$

Indeed, if the union has at least eight labels, we can reach at least nine by choosing a block of the other family, adding a new label if needed. For 25 this suffices. For 26 a union of nine can be extended to ten. If it has exactly eight, either two of the other 18 labels lie together, giving ten, or their 18 different blocks each give nine. In all cases the rival loses. A cell of size seven or more also fails this test, by choosing a block containing an outside label whenever needed. Thus it suffices to use cell sizes from zero through six. This reasoning applies to the already refined model.

## 4. Exhaustive certificate

Run the [single Python file](../experiments/global_check.py) with Python 3.10 or later, standard library only. From the repository root use

~~~bash
python3 -B problems/004-erdos-11/experiments/global_check.py
~~~

**Layouts.** Order the three columns as pairs of sizes. Also sort the swapped row pairs and keep the smaller of the two ordered lists. This covers all matrices up to row and column permutations because only row and column membership matters after relaxation. Empty cells count as separate empty outcomes modulo 9. There are also three additional empty outcomes.

**Profiles.** In each line encode a block by the six counts of its labels, zero outside that line. A line with $n$ labels and capacity $b$ has excess $n-\min(n,b)$. A block of size $s$ consumes $s-1$ units. The function `profiles` takes all nonsingleton vectors satisfying Section 3 in nondecreasing index order, allowing repeats, subtracting counts and excess. At zero excess all remaining labels are singletons. This is exhaustive by sorting the blocks of any partition. Zero vectors pad the two rows to 15 and 10 outcomes, the three columns to 35, 7 and 7. These arbitrary allocations include all unused outcomes exactly once in the totals 25 and 49.

**Intersections.** Fix the five profiles. Inside each cell there are equally many row and column slots. Matching these by a bijection assigns the labels. Every pair of partitions gives such bijections and any six choices of bijections give a pair of partitions. Repeated copies of a block vector have distinct indices.

A row block $a$ and a column block $b$ can meet only in their common cell. Write $t$ for the number of matches between them. For the modulo-9 outcome deleting cell $j$ of size $d_j$, the union size is

$$
d_j+|a|+|b|-a_j-b_j-t+\mathbf 1_{a_j b_j>0}\,t.
$$

Here $|a|$ is the sum of its entries. If $t>0$, the indicator is one exactly when the intersection has already been deleted. Each extra empty outcome gives $|a|+|b|-t$. Apply the cap, then compute the score vector for these nine outcomes. The code first adds the contributions with $t=0$ for every block pair. For each permutation of the column slots in the common cell it adds the changes for pairs with $t>0$. It takes the minimum **in each coordinate** over the permutations. At most $6!$ orders are needed per cell.

**Shared choices.** For a fixed score index and a fixed triple of column profiles, minimize the sum of the three cell contributions in one row over a *single* row profile. The two rows can then be minimized independently. Add the row minima with the same triple of column profiles, minimize over triples, then over layouts. This order is exact because each block pair depends only on one cell once the profiles are fixed. Different score indices may choose different partitions. The two witnesses attain all their corresponding minima simultaneously.

| Size | Layouts | With profiles on all five lines | Minimum $T_0$ | Last three scores |
|---|---:|---:|---:|---|
| 25 | 322 | 28 | 16495582412876408380 | 15632, 106, 0 |
| 26 | 248 | 16 | 157029586227885906500 | 1056, 6, 0 |

The checker asserts equality of **the entire vector** of minima with the vector from the witness, computed by scanning $n$ modulo 11025. The pruning in Section 3 discarded only losers. Positivity in Section 2 proves the theorem.

**Ties.** Any genuine split strictly improves a finite list. Pick two labels newly separated at a prime $p$. There are only finitely many primes with collisions, since they divide one of finitely many nonzero power differences. At distinct singleton primes other than $p$ prescribe deletion of each other label, and require no deletions at the remaining primes except $p$. This has positive probability, since each prime has an unused outcome and $\sum_q k/q^2$ converges. Conditional failure drops from $1/p^2$ to zero on this event. Subsequent splits cannot reverse the gain. Thus an optimal list needs no split. Nor can a tied list reach the cap. The positive coefficients now force equality of every score and hence of every histogram entry. Conversely the stated histogram and an individual tail give exactly the same failure.

## 5. Scope and cross-checks

[Independent density calculations for 25](../review/2026-12-21-a3.md) put the relative reduction in missed density against $R$ at about 58.613829%. For [26 against the initial segment](../review/2026-12-21-a4.md) it is about 52.774132%. These are relative changes in very small failure probabilities. Neither percentage enters the proof.

For arbitrary $k$ a separate [finite-pattern argument](../proofs/digitos.md) reduces the supremum to a maximum over abstract patterns. For each prime $q<k$, split labels recursively by their base-$q$ digits from the units upward, subdividing groups into unused digits until a node of size $s$ has $\min(q,s)$ children. Shared new prefixes imply shared old prefixes. Each nonsingleton child has at most $s-(q-1)$ labels, so $\lceil(k-1)/(q-1)\rceil$ levels suffice. For $q\ge k$ use distinct label indices. Combining prime powers refines every modulus simultaneously. Conversely, for any finite cut the Chinese remainder theorem realizes the pattern at all periods in that cut. The tail error tends uniformly to zero. A single realizing list for every winning size and termination of all exact comparisons remain open.

[Full local checks](../review/verifica-a4.sh) include the two case arguments' final families and [Lean](../lean/Erdos11.lean) checks of selected steps. The new exhaustive program uses the Python interpreter. Its enumeration, the coverage argument above and the density limit are outside the Lean formalization. No priority claim is made.
