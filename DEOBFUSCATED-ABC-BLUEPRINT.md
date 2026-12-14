# De-obfuscated Proof Spine Blueprint: Alpoge-Anonymous-Claude `AbcInequalityRationals` (`project-11`)

- **Date (UTC):** 2026-12-14
- **Target:** `Statements.AbcInequalityRationalsProved` inside `Arithmetic/project-11` (Lean `v4.34.1`, Mathlib `d13f23b7`)
- **Upstream Source (`CITED`):** https://math.mit.edu/~drew/alpoge-anon-claude/ (Andrew Sutherland, MIT; 14 tarballs, 225 MB total; `project-11` is in `Arithmetic_part10of14.tar.gz` + `Arithmetic_part11of14.tar.gz`)
- **Local Unpacked Source (`COMPUTED`):** `./work/project-11-src/Arithmetic/project-11/src`

## 1. Executive Summary (`COMPUTED`)

1. **The obfuscation is skin-deep (identifier-renaming only):** The released files are clean, tactic-level Lean 4 source code where custom module names (`P.M51623`, `Q.M54411`), namespaces (`w439130`, `w357961`), and custom declarations (`w873140.w053171`, `v285448`) were hash-renamed and comments stripped. Every Mathlib import/type/theorem (`WittVector`, `HenselianRing`, `RegularLocalRing`, `CStarAlgebra`, `AffineMonoid`, `Measure.infinitePi`, `Real.binEntropy`, `AlgebraicClosure (ZMod p)`) and short local variable name (`lifts`, `above`, `trace`, `cells`, `shift`, `box`, `word`, `block`, `kernel`, `goodReduction`, `IsRat`) survived intact.
2. **Exact footprint of the *abc* proof:** Out of 100,327 modules / 14,577,554 lines across all 15 projects, the complete transitive dependency cone of `Statements.AbcInequalityRationalsProved` is **2,511 modules** (`2,449` in `P.*` + `62` in `Q.*` + `2` statement files), totaling **324,565 lines** and **34,414 indexed declarations**.
3. **The mathematical surprise:** The proof is **not** Mochizuki's IUT and **not** a classical modular-forms / elliptic-curve proof. Instead, it is a completely different **7-stage pipeline** whose deepest foundation stone (`P/M32970.lean`, `w026558`) is a **4-cycle signed tensor-network / communication-complexity lower bound** on the cross-equality indicator $\mathbf{1}_{x_0 = x_2 \land x_1 = x_3}$ on $(\operatorname{Fin} 2^N)^4$! From that finite combinatorial non-approximability theorem, the proof constructs a **continuous-rank modular dimension lattice over $\mathbb{Q}$** (`v746865`) equipped with mod-$\ell$ reductions for all primes $\ell$, an **amenable-group-invariant Arakelov/entropy degree functional** (`v622112`), a **global-to-local lifting theorem** (`w734085` / `w370106`) over primes $p \in [J^{10}, 2 J^{10}]$, and a **Witt-vector / Frobenius jet-ring vanishing theorem** (`v285448`) applied to a homogeneous auxiliary polynomial on $\mathbb{P}^1$ over $\overline{\mathbb{F}}_p$.
4. **Why the constant is `tower(3, 12*n + 90)` (`COMPUTED`):** The intermediate theorem `w252312 j B` proves $(1 - 1/j)\log c < \log \operatorname{rad}(abc)$ whenever $\log c \ge B$, where the jet depth is exponential in $j$ (`depth j = 2 ^ w100910 j`) and the parameter budget `size j` is double-exponential in $j$ (`B <= tower 2 (12 * j + 65)`). Exponentiating $\log c \le \operatorname{tower}(2, 12(n+2)+65)$ once more to bound $c$ directly produces the exact height-3 power tower `tower 3 (12 * n + 90)`.

---

## 2. The 7-Stage Proof Spine (Bottom to Top, `COMPUTED`)

```mermaid
flowchart TD
  S1["Stage 1: 4-Cycle Signed Tensor-Network Lower Bound<br/>P/M32970.lean (w026558) via P/M91195.lean & P/M22157.lean"]
  S2["Stage 2: Continuous-Rank Adelic Lattice over Q<br/>P/M14770 -> P/M17294 (v827334) -> P/M27266 -> P/M32461 (v746865)"]
  S3["Stage 3: Amenable-Invariant Arakelov / Entropy Degree<br/>P/M65603 (w079990) -> P/M55384 (v622112) & P/M61322 (goodReduction)"]
  S4["Stage 4: Global-to-Local Lifting Across Primes p in [J^10, 2J^10]<br/>P/M54950 (w734085 lifts) & P/M40786 (w370106) & P/M98521 (w323943)"]
  S5["Stage 5: 24-Piece Mod-p^n Local Lattice-Length Machine<br/>P/M02305 & P/M57609 (w810608) -> P/M67108 (w779380, w903476)"]
  S6["Stage 6: Master Witt-Jet Vanishing Theorem + P^1 Aux Polynomial<br/>P/M56484 (v285448) + P/M36453/M01690/M41697 (w838412) + P/M38351"]
  S7["Stage 7: Log-Height Threshold to Tower-3 Effective abc<br/>P/M12451 (w980052, w070138, w489035) -> P/M95433 -> P/M51623 -> AbcInequalityRationals"]

  S1 --> S2 --> S3 --> S4 --> S6
  S5 --> S6 --> S7
```

### Stage 1: The Foundation Stone, a 4-Cycle Signed Tensor-Network Lower Bound (`P/M32970.lean`, `P/M91195.lean`, `P/M22157.lean`, `P/M95262.lean`)
- **Exact statement (`w026558`, `P/M32970.lean:28`):** Define the 4-argument cross-equality indicator on $(\operatorname{Fin} 2^N)^4$:
  $$\text{w747749}(N, x) = \begin{cases} 1 & \text{if } x_0 = x_2 \land x_1 = x_3, \\ 0 & \text{otherwise.} \end{cases}$$
  A rank-1 4-cycle signed tensor `w737099 N` has split $p \le N$, shift $h \in \mathbb{N}$, and four sign tables $\operatorname{table}_v : \operatorname{Fin}(2^N) \to \operatorname{Fin}(2^p) \to \operatorname{Fin}(2^{N-p}) \to \{-1, 0, +1\}$ contracted around a 4-cycle (`0-1-2-3-0`) and divided by $2^h$.
  The predicate `w746401 N J theta acc` says there exist $J$ such 4-cycle tensors and an integer correction $Z(x) \in \mathbb{Z}$ approximating $\theta \cdot \mathbf{1}_{x_0 = x_2 \land x_1 = x_3} \pmod{\mathbb{Z}}$ within error `acc`.
  **Theorem `w423685 : w026558` (`P/M91195.lean:10`):** There exist $\delta > 0$ and $C \in \mathbb{N}$ such that for infinitely many $N$, NO $J \le 2^{\delta N}$ 4-cycle signed tensors can approximate $2^{-CN}\mathbf{1}_{x_0=x_2 \land x_1=x_3} \pmod{\mathbb{Z}}$ to accuracy $2^{-2CN}$.
- **Proof mechanism:** `Classical.byContradiction` in `P/M91195.lean` derives two consequences from `¬ w026558`:
  1. `w499401` (`P/M95262.lean:27`): low-rank mod-1 4-cycle approximations for all $n$ above a threshold;
  2. `w159696` (`P/M95262.lean:32`): low-bond-dimension Cayley-graph / $\mathbb{F}_2^k$-expander tensor contractions for arbitrary permutations $\pi \in \operatorname{Sym}(\mathbb{F}_2^k)$;
  and refutes `w499401 ∧ w159696` in `v211985` (`P/M22157.lean:19`) via a combinatorial/counting contradiction (note the explicit finite state space of size `6561 = 3^8`).

### Stage 2: Continuous-Rank Adelic Dimension Lattice over $\mathbb{Q}$ (`P/M14770.lean`, `P/M17294.lean`, `P/M03434.lean`, `P/M35644.lean`, `P/M32461.lean`)
- **Dimension lattice (`w322504 R`, `P/M03434.lean:31`):** A rank-metric complete modular lattice of subobjects `M.Sub ι` over a commutative ring $R$ with a relative rank function `rel A B : ℝ≥0∞` satisfying:
  - `A ≤ B → rel A B = 0`,
  - `rel A (A ⊓ B) = rel A B` (parallelogram law),
  - `C ≤ B ≤ A → rel A C = rel A B + rel B C` (chain additivity),
  - `rel (A.map t ⊔ B) B = rel A (B.pullback t)` for any matrix `t : Matrix κ ι R` (exact rank-nullity),
  - `rel ⊤ ⊥ = 1` (finite normalized mass).
  The space `M.F` consists of decreasing $\mathbb{R}$-filtrations (`step a : M.Sub Unit`) with convolution sum `⊞₂` and nonnegative scaling `c • x`.
- **Adelic object (`v746865 extends w058570 ℚ`, `P/M32461.lean:26`):** Constructed from Stage 1 via `G.w148654` (`P/M14770.lean`) -> `v827334` (`P/M17294.lean`) -> `w811547` (`P/M27266.lean`). It carries:
  - A continuous-rank $\mathbb{Q}$-lattice `M : w322504 ℚ` (`mass = 1`),
  - A measure-preserving action `act` of the locally finite permutation group `w354531 v642603` (`P/M85227.lean`) acting on the infinite product probability space `w131897` (`Measure.infinitePi`, `P/M27058.lean`),
  - **Mod-$\ell$ reductions `pl ℓ` and lattice homomorphisms `w199037 ℓ`** for every prime $\ell$, where scalar multiplication by $q \in \mathbb{Z}\setminus\{0\}$ shifts by `padicValInt ℓ q`,
  - **A global product-formula / height bound (`w626813`)** summing $\log \ell \cdot \operatorname{rel}_\ell(\dots)$ over all primes $\ell$.

### Stage 3: Amenable-Invariant Arakelov / Entropy Degree (`P/M65603.lean`, `P/M55384.lean`, `P/M69642.lean`, `P/M61322.lean`)
- Because `w354531 v642603` is locally finite (`w354531.w621416`, hence amenable), `w079990` (`P/M65603.lean:131`) produces an invariant separating linear functional, which `w378748` (`P/M55384.lean:14`) packages into **`d : v622112 A`**:
  - `deg : A.M.Sub ι → ℝ`, with `deg S ≤ 0`, additive on direct sums, invariant under `act`,
  - **Entropy floor (`step`):** `-Real.binEntropy (mass U) ≤ deg U`,
  - **Matrix pushforward & `cut` inequalities** (`w373349`, `cut`),
  - **Good reduction & structural axioms (`d.w339979 2000`, `P/M61322.lean:24`):** includes `box`, `goodReduction`, `node`, and ultralimit machinery (`w157387 (𝒰 : Ultrafilter ℕ)` in `P/M69642.lean`).

### Stage 4: Global-to-Local Lifting Across Primes $p \in [J^{10}, 2 J^{10}]$ (`P/M54950.lean`, `P/M40786.lean`, `P/M98521.lean`, `P/M13756.lean`)
- **Theorem `E.w969710.w323943 : w734085` (`lifts`, `P/M98521.lean:65`):** Proves `w370106` (`P/M40786.lean:45`).
- Over each prime $p \in [J^{10}, 2 J^{10}]$, it builds a family `𝒥 p` of filtrations in `A.res p` (over `w702044 p := AlgebraicClosure (ZMod p)`, using $\mathbb{P}^1(\mathbb{F}_p)$ pencils `v812354` and the Haar measure `w099946` = $d\mu/\mu$ on $[1, p)$ from `P/M13756.lean`).
- For any height-bounded integer function `L : w131897 → ℤ` of scale $z \le 2J$, there exists a **single global filtration `y : A.M.F`** with controlled Arakelov degree `d.D y` whose mod-$p$ reduction `A.w420401 p y` lies within distance $2 t^{-5}$ of `(𝒥 p).comb E` for **all primes $p \in [J^{10}, 2 J^{10}]$ outside an exceptional set `w757149` of relative density $\le t^{-5}$**.

### Stage 5: The 24-Piece Mod-$p^n$ Local Lattice-Length Machine (`P/M02305.lean`, `P/M57609.lean`, `P/M67108.lean`)
- `w810608` (`P/M57609.lean:118`) combines 24 named components (`trace`, `cells`, `shift`, `res`, `len`, `scale`, `box`, `word`, `block`, `kernel`, `point`, `upper`, `lower`, `unit`, `bound`, `glue`, plus 8 numbered helpers) to prove `w779380 w885786` (`P/M67108.lean:54`).
- For any prime $p$ and evaluation `X : ... → ZMod (p^n)`, the relative rank `w919496.rel` inside `W : w058570 (AlgebraicClosure (ZMod p))` yields a subadditive length functional `len` on Boolean/lattice formulas `w689164 (w667447 ι V)` of vanishing conditions (`.t z T θ`) and weighted degree cutoffs (`.c ω γ`) that satisfies BOTH:
  - **`upper`**: `len ≤ 1/k` when forced vanishing occurs,
  - **`lower`**: `1 ≤ len` when an element $F$ has $F(z) \ne 0$.
- Combining Stage 4 (`lifts`) + Stage 5 (`w779380`) in `w269760` (`P/M12451.lean:25`) proves the **Rule Inequality `w903476`** and therefore the **Master Vanishing Theorem `v285448`** (`P/M56484.lean:90`).

### Stage 6: Witt-Vector / Frobenius Jet-Ring Auxiliary Polynomial on $\mathbb{P}^1$ (`P/M36453.lean`, `P/M01690.lean`, `P/M41697.lean`, `Q/M54411.lean`, `P/M38351.lean`)
- **The ambient ring (`v129527 K dep`, `P/M36453.lean:26`):** `MvPolynomial (v973332 dep) K` with weighted degree `v957260` where coordinate $(l, k)$ carries weight $\omega_l \cdot p^{k+1} / p^{\operatorname{dep}(l)}$. Integer points $z : \iota \to \mathbb{Z}$ embed as Witt vectors `w664217 p K z : ι → WittVector p K`, acted on by `WittVector.frobenius`, `WittVector.verschiebung`, `WittVector.teichmuller`, and `HenselianRing.is_henselian` (`Q/M54411.lean`, `P/M02900.lean`, `P/M27402.lean`).
- **Master Vanishing Theorem (`v285448`, `P/M56484.lean:90`):** Given $z : \iota \to \mathbb{Z}$ with $\log |z_l| \le \tau_l J$, vanishing polynomial relations $\rho_i(z) = 0$, and $s$ stages of coprime positive polynomial values $u_{j,f}(z)$ with multiplicities $g_{j,f}$ satisfying $\gamma_j + 1/k \le \sum_f g_{j,f} \log u_{j,f}(z) / J$, plus any $M \ne 0$ ($\log |M| \le kJ$), there exists a prime $p > k$, $p \nmid M$, such that EVERY element $F$ of the recursive subspace `null ... s` over $\overline{\mathbb{F}}_p$ vanishes at $z$.
- **Application to *abc* (`w838412` in `P/M41697.lean:48` + `w014220` in `P/M38351.lean:6`):** `w838412` constructs a nonzero homogeneous polynomial $h \in \overline{\mathbb{F}}_p[X_0, X_1]$ of degree $\delta \le \kappa$ on $\mathbb{P}^1$ whose Witt-jet image lands in the vanishing ideal along the 3 points `Fin 3` ($a, b, c$ with $a+b=c$). Feeding this `Fin 3` (`3` equations), `s = 2` system into `v285448` forces $h$ to vanish at the coprime triple mod $p$, contradicting $p \nmid M$ whenever $\log c \ge B$ and $\log \operatorname{rad}(abc) \le (1 - 1/j)\log c$.

### Stage 7: Exact Derivation of `tower(3, 12*n + 90)` (`P/M12451.lean`, `P/M09223.lean`, `P/M23522.lean`, `P/M95433.lean`, `P/M51623.lean`)
- `w252312 j B` (`P/M41697.lean:104`): for all coprime positive $a + b = c$ with $\log c \ge B$, $(1 - 1/j)\log c < \log \operatorname{rad}(abc)$.
- `w980052` (`P/M12451.lean:18`) proves $B(j) \le \operatorname{tower}(2, 12j + 65)$ for all $j \ge 2$ (coming from `depth j = 2 ^ w100910 j` and `size j ≤ 2 ^ (48 * j * (depth j + 1))`).
- `w070138` (`P/M12451.lean:34`) sets $j = n + 2$, getting $\log c \le \operatorname{tower}(2, 12(n+2)+65) = \operatorname{tower}(2, 12n + 89)$ for any exception; exponentiating once gives $c \le 2^{\operatorname{tower}(2, 12n+89)} = \operatorname{tower}(3, 12n + 90)$, which is literally `AbcInequalityRationals.Statement` (`w351061.w773498`).
- In the exact same master call `w873140.v942309` (`P/M51623.lean:25`), `w489035` simultaneously proves the explicit logarithmic *abc* bound `w351061.w704086`: for all coprime $a + b = c \ge 4$ with $\log_2 \log_2 \log_2 c > 78$,
  $$\log c - \log \operatorname{rad}(abc) \le \frac{12 \log c}{\log_2 \log_2 \log_2 c - 78}.$$

---

## 3. Core Symbol Glossary (`COMPUTED`)

| Obfuscated ID | Module & Line | Plain Mathematical Meaning |
|---|---|---|
| `w351061.w773498` | `P/M23522.lean:7` | `AbcInequality`: explicit `tower 3 (12*n + 90)` *abc* inequality over $\mathbb{Q}$ |
| `w351061.w704086` | `P/M23522.lean:9` | Explicit logarithmic *abc* inequality for $\log_2 \log_2 \log_2 c > 78$ |
| `w351061.w523620` | `P/M23522.lean:13` | Companion Diophantine bound (`tower 2 (2500 * 2^d * (t+2))`) |
| `w873140.w053171` | `P/M95433.lean:21` | Master theorem assembling `lifts` + 24-piece local engine -> *abc* |
| `w439130.v285448` | `P/M56484.lean:90` | Master Witt-jet vanishing theorem mod a good prime $p > k$, $p \nmid M$ |
| `w564828.w252312` | `P/M41697.lean:104` | Log-threshold *abc*: $\log c \ge B \implies (1-1/j)\log c < \log\operatorname{rad}(abc)$ |
| `w564828.w838412` | `P/M41697.lean:48` | Existence of nonzero homogeneous $\mathbb{P}^1$ auxiliary polynomial $h \in \overline{\mathbb{F}}_p[X_0, X_1]$ |
| `w846893.v129527` | `P/M36453.lean:26` | Weighted polynomial ring of Witt/Greenberg jets over field $K$ |
| `w080701.w702044` | `P/M13756.lean:20` | `AlgebraicClosure (ZMod p)` ($\overline{\mathbb{F}}_p$) |
| `w080701.w099946` | `P/M13756.lean:22` | Haar measure $d\mu/\mu$ on $[1, p)$ |
| `w080701.v812354` | `P/M13756.lean:23` | $\mathbb{P}^1(\mathbb{F}_p)$ pencil / averaging operator on filtrations |
| `w357961.w322504` | `P/M03434.lean:31` | Complete continuous-rank modular dimension lattice over a ring $R$ |
| `w357961.w058570` | `P/M35644.lean:23` | Group-equivariant continuous-rank lattice + filtration space over field $K$ |
| `w357961.v746865` | `P/M32461.lean:26` | Global adelic continuous-rank space over $\mathbb{Q}$ with mod-$\ell$ reductions & product formula |
| `w357961.v622112` | `P/M54950` / `P/M55384.lean:14` | Amenable-invariant Arakelov / entropy degree functional `deg` on `v746865` |
| `w357961.w354531` | `P/M85227.lean:42` | Locally finite permutation group acting on infinite product space `w131897` |
| `E.w969710.w734085` | `P/M54950.lean:17` | `lifts`: global-to-local lifting theorem across primes $p \in [J^{10}, 2 J^{10}]$ |
| `w873140.w779380` | `P/M67108.lean:54` | 24-piece local mod-$p^n$ lattice-length engine (`w810608`, `P/M57609.lean`) |
| `w357961.w026558` | `P/M32970.lean:28` | Foundation stone: exponential lower bound on mod-1 4-cycle signed tensor approximations of $\mathbf{1}_{x_0=x_2 \land x_1=x_3}$ |
| `v810778.v211985` | `P/M22157.lean:19` | Core contradiction (`w499401 → w159696 → False`) proving `w026558` |

## 4. Independent Verification & Open Audit Directions (`OPEN`)
- **Why this matters for GCY / Grok's #3 question:** We have now directly verified the exact mechanism behind `tower(3, 12*n + 90)` directly in the Lean source (`P/M12451.lean`, `P/M74499.lean`, `P/M06157.lean`).
- **Next possible deep-dives (if desired):**
  1. **De-obfuscate Stage 1 (`P/M32970.lean` -> `P/M22157.lean`, the 4-cycle tensor-network lower bound)** into a standalone 10-page human-readable paper! That theorem (`w026558`) is pure finite combinatorics/complexity theory (`Mathlib`-only, self-contained!), and understanding how it builds `v827334` -> `v746865` is the single most striking mathematical move in the entire proof!
  2. **Audit `Q.*` (62 modules)** and `P/M01690.lean` (the Witt-vector / Greenberg jet auxiliary polynomial) to verify whether a tighter constant than `tower(3, 12*n + 90)` drops out.
  3. **Write a clean automated Python renamer** to produce a human-readable mirror of the top 50 spine modules of `project-11`.
