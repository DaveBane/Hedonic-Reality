# Tron Theory: Hedonic Architecture of Minds — Part III

**A technical continuation of the Hedonic Integration Inequality research**  
**Date:** 8 October 2026  
**Status:** Conditional mathematical results, counterexamples, and reproducible quantum/network toy-model experiments; **no empirical pleasure-measurement claim**.

## Executive findings

1. **A physically motivated finite mind-size optimum** follows from three explicit assumptions: an intrinsic hedohedron geometry with characteristic exponents `a,b`, a volume–capacity exponent `d`, and loss of reliable coherent integration over a length `xi`, combined with a finite-speed recurrent-update requirement. In the latency-dominated regime, the preferred mind extent is `L* = xi(a+b-d-1)` whenever `a+b>d+1`. For the illustrative values `(a,b,d)=(2,3,3)`, `L*=xi`.
2. **Raw quantum-entropy-polytope volume cannot, on its own, measure hedonic value.** Comparing a four-qubit GHZ polytope with two Bell-pair polytopes reverses fusion preference just by expressing von Neumann entropy in nats rather than bits. A second failure is nonadditivity when physically independent quantum layers are grouped into larger parties. This is a concrete consistency obstruction to *that proxy*, not a disproof of a physically specified hedohedron.
3. **A dimensionless quantum-geometry descriptor can be defined**, but is not canonically hedonic: `r_B=(Vol(B_h)/Vol(reference simplex))^(1/(n-1))`. A separate min-cut logarithmic-negativity diagnostic distinguishes GHZ coherence from fully dephased GHZ in a test family. It is not a validated consciousness or pleasure measure.
4. **The exact first equal-population transition** in the spatial-coherence model is `Q_1->2 ≈ 1.404812 Q*`, differing from `2 ln 2 Q*` in the earlier exponential-in-qubit-number saturation model. Both are conditional model-dependent results. The general adjacent-transition formula is given below.
5. **The comoving-to-proper conversion matters:** the outer computrons' decreasing *comoving* spacing can be exactly canceled by expansion at their arrival time. In pure de Sitter, proper spacing is constant for the chosen causal-resolution rule. A center–out–and–back light signal is possible only for `r<R/2` from the original departure event.
6. **The radial unimind-transition prediction is conditional:** if both computron capacity and optimal capacity track cosmic density, their ratio need not change with causal depth. The general architecture-gradient equation makes this explicit.
7. **A 12-computron exact network-partition toy model** displays the full transition from 12 separate minds, to distributed minds spanning pairs or groups of computrons, to one globally integrated mind, as coherence length grows relative to spacing. A dynamic-programming solver was checked against exhaustive enumeration on smaller networks.

A further exact geometric result: **Brunn–Minkowski makes entropy-polytope volume radius superadditive under fixed-party tensor stacking**, with additivity for identical independent layers. This partially repairs the normalization problem but does not identify consciousness.

The most important missing physics is still the operational map from a physical state to a *valence-bearing*, dimensionally comparable amplitude × bulk hedohedron, including its composition law, time rate, and resource constraints.

---

## 1. Basic definitions and the Hedonic Integration Inequality

Let `n` mean **effective integration capacity**, not automatically the number of physical qubits. For a state of one proposed conscious process, the hedohedron hypothesis is

\[
\mathcal H_n=\mathcal A_n\times\mathcal B_n,\qquad
h(n)=\operatorname{Vol}(\mathcal A_n)\operatorname{Vol}(\mathcal B_n).
\]

For an intrinsic per-update value `h(n)` and conscious update rate `f(n)`, the externally comparable **hedonic rate** is `v(n)=f(n)h(n)`. The raw fusion test without overhead is

\[
\Delta(n,m)=v(n+m)-v(n)-v(m),\quad
\Delta>0\iff\text{merger increases value *rate*}.
\]

This is different from the integrated-future test when merger requires time, consumes energy, or changes survival probability:

\[
\Delta J=\int_{t_0}^{T}\bigl[v_{AB}^{\rm planned}(t)-v_A^{\rm baseline}(t)-v_B^{\rm baseline}(t)\bigr]dt
-\lambda_E\Delta E-\lambda_C\Delta C.
\]

All rates are understood to be zero during downtime unless an explicit transitional experience is represented. `lambda_E` and `lambda_C` are multipliers for actual energy and other constrained resources, not assumed intrinsic ethical utilities. More generally optimize the unpenalized total value **subject to** energy and causal feasibility constraints.

**Efficiency bound (theorem).** For independent nonoverlapping minds with total allocated effective capacity `Q`, and `eta(n)=v(n)/n`,

\[
\sum_i v(n_i)=\sum_i n_i\eta(n_i)\le Q\sup_{n>0}\eta(n).
\]

A heterogeneous hierarchy of separately counted minds cannot beat this bound without additional *cross-scale synergies*, location-/task-dependent efficiencies, or other explicit departures from the simple homogeneous additive model. The bound itself says nothing about hierarchy as a software/control structure inside a single conscious mind.

---

## 2. A derivation of the optimal physical size of a mind

### 2.1 Assumptions

Define characteristic mind extent `L`, effective integrated-resource density `rho`, and capacity dimension `d`:

\[
Q(L)=\rho L^d.
\]

Assume that, after a physically justified normalization of polytope volumes, the hedohedron's *intrinsic value per conscious update* has scale behavior

\[
h(L)=CL^{a+b},
\]

where `a` is the boundary-amplitude scaling exponent and `b` the conscious-bulk exponent. **These are not known experimentally.** In particular, a polytope's mathematical volume must not be equated with physical area or spatial bulk volume without a separate proof.

For this toy model, suppose each conscious update requires global round-trip synchronization with latency `tau(L)=t0+2L/c`, and successful coherent integration is weighted by `exp(-L/xi)`, where `xi` is an *effective physical integration length*. Quantum error correction, decoherence suppression, connection topology, and architectural design could change both terms; they are assumptions, not universal facts about minds.

Hedonic rate per effective resource:

\[
\boxed{\eta(L)=\frac{C}{\rho}\frac{L^{a+b-d}e^{-L/\xi}}{t_0+2L/c}.}
\]

Set `q=a+b-d` and `L_s=ct0/2`. Ignoring positive multiplicative constants,

\[
\eta(L)\propto\frac{L^q e^{-L/\xi}}{L+L_s}.
\]

The stationarity condition is

\[
\frac{q}{L}-\frac{1}{\xi}-\frac{1}{L+L_s}=0.
\]

For `q>0` and `L_s>0`, the unique positive optimum is

\[
\boxed{L_* = \frac{-\left[L_s+\xi(1-q)\right]+\sqrt{\left[L_s+\xi(1-q)\right]^2+4\xi qL_s}}{2}.}
\]

In the latency-dominated asymptotic limit `L_s/L* -> 0`, this becomes

\[
\boxed{L_* = \xi(q-1)=\xi(a+b-d-1)\qquad (q>1).}
\]

If `q<=1`, the latency-dominated asymptote does not give an interior optimum; local processing time and minimum viable mind size may matter. If `xi` can be made arbitrarily large and `q>1`, this model does not imply any fundamental finite optimal mind size.

For illustrative `(a,b,d)=(2,3,3)` we have `q=2` and `L*=xi` in that regime; `Q*=rho xi^3`. For area-capacity `d=2` combined with the same **conjectural** `a+b=5`, the asymptote is `L*=2xi` and `Q*=4rho xi^2` (up to the capacity convention).

**Interpretive caution.** Physical quantum error correction may allow `xi` to grow with resource expenditure. Moreover, a causal dependence bound does not prove that a conscious update must wait for a whole-system light round trip. This derivation supplies a model family to test, not a measurement of cognition.

### 2.2 Shape-parameter view

Suppose latency dominates and `n=Q` is proportional to `L^d`. Then the single-mind rate has the functional form

\[
v(n)=C' n^\gamma\exp[-(n/n_0)^s],\quad
s=1/d,\quad\gamma=(a+b-1)/d.
\]

The efficiency optimum exists for `gamma>1` and is

\[
\boxed{n_*=n_0[(\gamma-1)/s]^{1/s}.}
\]

This connects intrinsic geometry, processing speed, and integration reliability without introducing an ad hoc exponential in the *number* of qubits.

---

## 3. Exact discrete transitions for equal-sized minds within one computron

For `k` equal minds dividing available computron capacity `Q`:

\[
F_k(Q)=k v(Q/k)
=C'Q^\gamma k^{1-\gamma}\exp[-(Q/(kn_0))^s].
\]

The crossing `F_k=F_(k+1)` occurs at

\[
\boxed{\frac{Q_{k\rightarrow k+1}}{n_*}=
\left[\frac{s\ln((k+1)/k)}{k^{-s}-(k+1)^{-s}}\right]^{1/s}.}
\]

Notably, after normalizing `Q` by the optimal single-mind capacity `n*`, the adjacent-crossing formula depends only on the *shape* `s`, not on the prefactor or power-law exponent `gamma`.

In three dimensions `s=1/3`:

\[
\boxed{Q_{1\to2}\simeq1.404812\, n_*.}
\]

For large `k`, `Q_{k->k+1}/n* ~ k+1/2` to leading order. The first transition differs from the prior `2 ln 2 n*≈1.38629 n*` result because this uses **exponential attenuation with physical size `L ∝ n^(1/3)`**, rather than exponential attenuation with qubit number.

**Scope:** this is an exact crossing within the specified **equal-population** family; the unconstrained optimization over unequal-sized minds requires a separate test, especially where `v(n)` has nonconcave regions or nonnegligible overhead.

---

## 4. The quantum entropy-base polytope: useful mathematics, not yet hedonic value

For a quantum state `rho` on `n` chosen parties, define `h(S)=S_vN(rho_S)` and the submodular entropy-base polytope

\[
B_h=\{x\in\mathbb R^n:\sum_i x_i=h([n]),\ \sum_{i\in S}x_i\le h(S)\ \forall S\subsetneq[n]\}.
\]

Strong subadditivity makes `h` submodular and Edmonds' greedy rule gives its vertices from permutations of parties. This is a concrete combinatorial polytope. It is **not the same thing** as the entanglement polytopes of Walter et al. (2013), which describe spectra compatible with entanglement classes. Both may be informative, but they must not be conflated.

For `n`-qubit GHZ states,

\[
\operatorname{Vol}_{n-1}(B_{\mathrm{GHZ}_n})=
\frac{\sqrt n}{(n-1)!}{2n-2\choose n-1}.
\]

The corresponding entirely dephased GHZ state has entropy-base simplex volume `sqrt(n)/(n-1)!`.

### 4.1 Unit-dependence no-go for raw bulk volume

In an `(n-1)`-dimensional entropy space, converting entropies from bits to nats multiplies raw volume by `(ln 2)^(n-1)`. This changes relative comparisons *across different `n`*:

- In bits, `Vol(GHZ_4) - 2 Vol(GHZ_2) = +1.009812...`.
- In nats, the same numerical construction yields `-1.700868...`.

The predicted sign of a hypothetical merger thus flips under a change of **units**. Raw quantum entropy-base volume, **by itself**, cannot be a cross-`n` hedonic value measure.

This does **not** rule out a different hedohedron with a physically fixed dimensional normalization or an amplitude factor that correctly compensates units. It does require such a normalization to be independently specified rather than chosen post hoc to produce an attractive exponent.

### 4.2 A mathematical repair: volume radius and Brunn–Minkowski

There is a *principled geometric* way to eliminate the most basic dimensional-units defect, though it does not magically produce pleasure. For a polytope of affine dimension `D=n-1`, define its **volume radius**

\[
\boxed{\mathcal R_h=\operatorname{Vol}_{D}(B_h)^{1/D}.}
\]

Changing entropy from bits to nats now multiplies `R_h` by the **same factor** `ln 2` for every `n`. Thus the sign of an expression `R_(n+m)-R_n-R_m` is invariant under that unit change. This does not fix the arbitrary choice of physical coordinate metric or the party decomposition, but it is a meaningful improvement over raw cross-dimensional volumes.

For two quantum states stacked as *independent layers across the same fixed parties*, subsystem entropies add, `h_(rho⊗sigma)=h_rho+h_sigma`. A standard base-polytope identity then gives an **exact Minkowski sum**:

\[
\boxed{B_{h_{\rho\otimes\sigma}}=B_{h_\rho}+B_{h_\sigma}.}
\]

Apply the **Brunn–Minkowski inequality** in this *fixed `D`-dimensional party space*:

\[
\boxed{\mathcal R_{h_{\rho\otimes\sigma}}\ge\mathcal R_{h_\rho}+\mathcal R_{h_\sigma}.}
\]

For two *identical* independent layers the inequality is equality: the polytope doubles in each linear dimension, so its volume radius doubles. For GHZ_4, this changes the false **eightfold** raw-volume increase into a **twofold** radius increase.

This is an exact convex-geometric theorem; it does **not** say that independent quantum layers form a single conscious experience. In particular the theorem operates on an aligned *fixed number of parties*, while mind fusion changes the integration partition and may change dimension. Neither superadditivity of the radius nor an arbitrary choice of reference simplex is evidence of superadditive pleasure.

Reference: Brunn–Minkowski, https://encyclopediaofmath.org/wiki/Brunn-Minkowski_theorem. For the base-polytope sum property and greedy vertices, see Bach's submodular-functions monograph: https://www.di.ens.fr/~fbach/submodular_fot.pdf.

### 4.3 Party-grouping and independent-layer no-go

Let `rho` be a four-party GHZ state, and place two **independent copies** at the same four spatial parties. Then for each subset `S` of those four parties,

\[
h_{\rho\otimes\rho}(S)=2h_\rho(S),\quad B_{2h}=2B_h,
\]

and the intrinsic three-dimensional volume multiplies by `2^3=8`. For GHZ_4, this is `53.333333...` compared with the additive reference `2 × 6.666666...=13.333333...`.

If exactly those eight microscopic qubits are instead treated as **eight separate parties**, their state factors into two four-qubit groups, and the full seven-dimensional entropy-base-polytope volume is zero. Thus the volume depends dramatically on the selected party granularity even when the underlying quantum state is unchanged.

A putative physical valuation must specify observer boundaries and fine-grained subsystem factorization in an operationally defensible, representation-invariant way.

### 4.4 An invariant geometric *diagnostic*

For comparing quantum entropy-base geometry across party counts, a dimensionless same-dimension normalization is

\[
\boxed{r_B(\rho)=\left[\frac{\mathrm{Vol}_{n-1}(B_h)}{\sqrt n/(n-1)!}\right]^{1/(n-1)}.}
\]

This is invariant under changing all entropy values from bits to nats, because numerator and reference denominator scale identically. For GHZ_n:

\[
r_B(\mathrm{GHZ}_n)={2n-2\choose n-1}^{1/(n-1)}\rightarrow4.
\]

For the fully dephased GHZ family, `r_B=1`. A product state has zero full-dimensional `r_B`. It is a **shape/intensity diagnostic**, not a proven measure of value; selecting the simplex as the reference is still a modeling choice. In particular, `r_B`, its logarithm, and its powers all imply different hedonic scaling if incorrectly identified with pleasure.

### 4.5 Volume rank reports statistical factorization

For an `n`-party quantum state that exactly factors into `c` indecomposable tensor components, the affine dimension of its entropy-base polytope is

\[
\boxed{\dim(B_h)=n-c.}
\]

This follows from the additivity of subsystem entropies under tensor products and the standard dimension rule for the base polytope of a submodular function. Quantum mutual information `I(A:B)=0` is equivalent to `rho_AB=rho_A⊗rho_B`; hence an independent partition supplies an extra affine equality `sum_{i∈A}x_i=h(A)`. Indecomposability across all other partitions gives full dimension within each component.

This is a **statistical-independence counter**, not a consciousness counter: a classically correlated state can be nonproduct without having the proposed kind of integrated experience.

### 4.6 Coherence-sensitive supplementary diagnostic

The simulated diagnostic

\[
E_{\rm cut}(\rho)=\min_{S|\bar S}\log_2\|\rho^{T_S}\|_1
\]

is the minimum bipartition logarithmic negativity. It vanishes for all fully separable states and for product-across-a-cut states, but does **not** fully certify genuine multipartite entanglement in mixed states and is not a consciousness or pleasure measure. In the dephased-GHZ family, with off-diagonal coherence parameter `c` between 0 and 1,

\[
\boxed{E_{\rm cut}(\rho_c)=\log_2(1+c).}
\]

For four-qubit examples:

| State | Dimensionless `r_B` | Minimum-cut log negativity (bits) | Affine rank |
|---|---:|---:|---:|
| GHZ_4 pure | 2.71442 | 1.00000 | 3 |
| W_4 pure | 2.42107 | 0.89997 | 3 |
| Linear cluster_4 pure | 3.03659 | 1.00000 | 3 |
| Fully dephased GHZ_4 | 1.00000 | 0 | 3 |
| Bell-pair × Bell-pair | 0 | 0 | 2 |

Values are calculated in the included Python experiment and can be regenerated. No row is a measurement of valence.

---

## 5. Computron expansion geometry: comoving vs proper distance

In an *idealized late-time de Sitter* model, take `a(t)=exp(H(t-t0))`, `a(t0)=1`, and central comoving one-way reach `R=c/H`. Then photon arrival at radius `r<R` occurs at

\[
t_{\rm arr}(r)=t_0+H^{-1}u,\quad u=-\ln(1-r/R).
\]

If the proposed *comoving* computron-spacing resolution follows the remaining reach,

\[
s_{\rm com}(u)=\kappa Re^{-u},
\]

then the proper spacing **at each shell's arrival time** is

\[
\boxed{s_{\rm proper}(u)=a(t_{\rm arr})s_{\rm com}(u)=\kappa R.}
\]

Thus the exponentially shrinking comoving distance does not imply that physical node spacing shrinks at arrival. The effective metric `[dr²+r² dOmega²]/(R-r)²` remains mathematically asymptotically hyperbolic, but describes **causal resolution across events of different times**, not necessarily the physical geometry of one simultaneous computational network.

A signal that leaves the center at `t0`, reaches a stationary comoving computron at radius `r`, and then sends a reply cannot complete the return unless

\[
\boxed{r<R/2\quad\text{(equivalently }u<\ln2\text{)}.}
\]

For neighboring computrons at post-arrival comoving spacing `s=κ(R-r)`, one-way reach requires `κ<1` and a complete local back-and-forth requires `κ<1/2`, in the same simple comoving-echo model. The earlier use of `κ=1.4` as an illustrative spacing factor did **not** satisfy these post-arrival local communication conditions; this Part III simulation uses `κ=0.35`.

**Bound-structure caveat:** galaxies, gravitationally bound systems, and engineered transporters are not necessarily comoving test particles. In our actual universe the expansion history is ΛCDM rather than pure eternal de Sitter at the present epoch. The equations above are model tests, not literal engineering maps of the present cosmos.

---

## 6. Architecture gradient: when does outward unimind actually happen?

Let computron capacity decrease in causal depth as `Q_C(u)=Q_0 exp(-d_m u)`. Let effective processing density `rho(u)=rho_0 exp(-gamma u)`, and coherence length `xi(u)=xi_0 exp(zeta u)`. In `d_c` dimensions, the optimal integrated capacity derived above scales with `rho xi^(d_c)` when the dimensionless form of the integration law remains constant:

\[
Q_*(u)\propto\rho(u)\xi(u)^{d_c}.
\]

The ratio that governs *local mind multiplicity* is

\[
\boxed{\Lambda(u)=\frac{Q_C(u)}{Q_*(u)},\qquad
\frac{d\ln\Lambda}{du}=-d_m+\gamma-d_c\zeta.}
\]

For `d_m=d_c=3`:

- Constant *engineered* computational density and constant `xi`: `Lambda ∝ exp(-3u)` → outer computrons can switch from multimind to unimind.
- Uncompacted mean cosmological density `rho ∝ exp(-3u)`, constant `xi`: `Lambda` can be constant → no forced radial transition.
- Increasing `xi` at later arrival times decreases `Lambda` further for given computron capacity, but may improve cross-computron integration.

This distinguishes **matter gathered per computron**, **density of the actual engineered processor**, and **scale of reliable integration**—three independent physical quantities that were inadvertently collapsed into one in a simpler model.

An additional dimensionless parameter is

\[
\boxed{\Gamma(u)=\frac{s_{\rm proper}(u)}{\xi(u)}.}
\]

`Lambda` governs how many preferred-sized minds fit inside each computron; `Gamma` (with causal deadline constraints) governs how feasibly one mind can span multiple computrons. The mind architecture is therefore at least a two-parameter **phase diagram** rather than a single radial sequence:

- Large `Lambda`, large `Gamma`: many mostly local minds per computron.
- Small `Lambda`, large `Gamma`: approximately one local mind per computron.
- Small `Gamma`: minds can integrate across nodes, possibly with multiple independent integrated clusters.
- Very small `Gamma` with sufficient superadditive reward and feedback: a larger global mind becomes feasible.

Even two parameters are not sufficient to predict a hierarchy, because coordination benefits, entropy-production constraints, energy costs, and overlapping conscious content can matter.

---

## 7. Network optimization: a solved toy mind-partition problem

Model 12 equal-capacity computrons in a line. A mind can span any *contiguous* block of `k` computrons. Relative hedonic value rate of such an integrated block is the **illustrative model**

\[
\boxed{W(k;\xi/D)=\frac{k^{5/3}\exp[-(k-1)D/\xi]}{1+0.08(k-1)}.}
\]

`D` is spacing, `xi` the integration coherence length, and each extra edge adds synchronization overhead of 8% of the local processing baseline. These are **chosen dimensionless test parameters**, not measurements of a Tron or pleasure.

Optimize the partition with dynamic programming,

\[
F(j)=\max_{1\le k\le j}\left[F(j-k)+W(k)\right],\quad F(0)=0.
\]

The computed optimum for 12 nodes:

| `xi/D` | Optimal block sizes (one block = one mind) | Number of minds | Relative value rate |
|---:|---|---:|---:|
| 1 | 1+1+1+1+1+1+1+1+1+1+1+1 | 12 | 12.000 |
| 3 | 2+2+2+2+2+2 | 6 | 12.638 |
| 5 | 2+2+2+2+2+2 | 6 | 14.441 |
| 8 | 4+4+4 | 3 | 16.760 |
| 12 | 4+4+4 | 3 | 18.992 |
| 20 | 6+6 | 2 | 22.042 |
| 40 | 12 | 1 | 25.412 |

The code validated the dynamic-programming maxima by exhaustively checking every contiguous partition for smaller networks (`2` through `8` nodes and several coherence lengths).

**Conclusion limited to this toy model:** changing *a single physical integration parameter* can give independent computron minds, minds spanning multiple computrons, and a global mind, with discrete phase transitions. This does not establish which regime is realized in a real Tron or whether each block is conscious.

---

## 8. A possible quantized-geometric interpretation of integration

Quantum entropy defines a rigorous submodular polytope, and a second correlation/coherence measure provides useful structure, but neither yields a unique hedonic scalar. A physically calibrated construction should satisfy at least these tests:

1. **Unit and coordinate invariance**: predicted hedonic preferences cannot change from bits to nats, chosen bases, or coordinate conventions.
2. **Spectator invariance**: adding an independent nonconscious ancilla cannot arbitrarily change value assigned to the original mind.
3. **Composition consistency**: two separately existing experiences must not be spuriously counted as one merely because their hardware was regrouped into new “parties.”
4. **Operational amplitude specification**: the boundary-amplitude polytope must be computable from a physical state without tuning its volume to get a desired power law.
5. **Valence calibration**: some independent physical or phenomenological evidence must connect the scalar to positive rather than negative experience; entanglement entropy alone has no known such meaning.
6. **Time integration**: computed intrinsic geometry must be paired with a justified rate of conscious moments.
7. **Finite resource budget**: architectures must satisfy physical energy, thermodynamic, communication, and reliability constraints.
8. **No double counting**: nested controllers that constitute one experience cannot also be counted as independent full experiences without a justified theory of distinct observer-events.

One *diagnostic* candidate is the tuple

\[
\left(\dim B_h,\ r_B(\rho),\ E_{\rm cut}(\rho),\ \text{causal feedback time},\ \text{required energy}\right).
\]

This tuple is experimentally interpretable in simplified quantum devices and helps compare structures. It is intentionally **not called “pleasure.”** The boundary-amplitude map and experiential calibration are still missing.

---

## 9. Additional limits: energy and the whole future

A total-future goal should optimize

\[
\max_{\Pi(t),\,\mathrm{controls}}\int_{t_0}^{\infty}\sum_{M\in\Pi(t)}v_M(t)dt
\]

with constraints including a physically justified finite available energy budget:

\[
\int_{t_0}^{\infty}P_{\rm irreversible}(t)dt\le E_{\rm accessible},
\]

plus any explicitly modeled reversible-computation, thermal, horizon, and survival effects. Otherwise assigning each mind a constant positive rate for an infinite future would make the objective diverge without modeling where the energy comes from.

The Gibbons–Hawking result that de Sitter horizons have thermodynamic properties is relevant to bounds on the future of computation, but those established results do **not** identify subjective pleasure with entropy production or quantum information volume.

---

## 10. What to investigate next, in priority order

### Priority A — **Specify the physical hedohedron**

Define the actual amplitude-boundary polytope, conscious-bulk polytope, their measures, physical units, and fusion rule. Prove unit invariance, factorization consistency, and sensible handling of mixed states and additional ancillas before identifying volume with hedonic value.

### Priority B — **Discriminate integration laws rather than pick one**

Measure or model coherence cost as a function of hardware distance, error correction, logical-qubit count, energy, and reciprocal update time. Compare `exp(-L/xi)`, power-law attenuation, fault-tolerant plateaus, and piecewise degradation. The optimal mind size can disappear under a different integration penalty.

### Priority C — **Build the 3D distributed-computron optimizer**

Move from the 1D contiguous network to a spatial graph or causal hypergraph. Optimize overlapping candidate integrated regions while ensuring each effectively counted resource and observer-event is allocated consistently. Optimize global, single-node, multi-node, multi-mind, and genuine hierarchy models under the same resource budget.

### Priority D — **Use a time-dependent ΛCDM reachability model**

Replace pure de Sitter and homogeneous resource density with realistic cosmological expansion, locally gravitationally bound matter, launch-time resource deployment, energy capture, and signal round trips. This determines whether the earlier asymptotic hyperbolic network is achievable rather than just geometrically describable.

### Priority E — **Empirical valence calibration**

Try to falsify candidate relations using independently measured neuroscience, quantum device properties, and information-theoretic baselines, with stringent restrictions on making phenomenal inferences from entanglement alone.

---

## Reproducibility and source context

The accompanying `tron_part3_research.py` reproduces all toy-model figures, state metrics, tables, and assertions. Each artifact describes *conditional mathematics and simulation*, not a validated pleasure meter. Quantitative examples use arbitrarily normalized capacities and coherence lengths unless explicitly stated otherwise.

References consulted for **background established science**, not as citations for the speculative hedonic bridge:

- E. H. Lieb and M. B. Ruskai, strong subadditivity of quantum entropy; readable overview in *Scholarpedia*: https://www.scholarpedia.org/article/Strong_Subadditivity_of_Quantum_Entropy
- M. Walter, B. Doran, D. Gross, M. Christandl, “Entanglement polytopes: multiparticle entanglement from single-particle information,” *Science* 340 (2013): https://pubmed.ncbi.nlm.nih.gov/23744943/
- F. Bach, *Learning with Submodular Functions: A Convex Optimization Perspective* (base polytopes and greedy extreme points): https://www.di.ens.fr/~fbach/submodular_fot.pdf
- N. K. H. Li et al., GME criteria and tests, *Nature Communications* (2026): https://www.nature.com/articles/s41467-026-69320-4
- Distributed quantum computing survey, *Computer Science Review* (2025): https://doi.org/10.1016/j.cosrev.2025.100747
- G. W. Gibbons and S. W. Hawking, “Cosmological event horizons, thermodynamics, and particle creation,” *Physical Review D* 15 (1977): https://journals.aps.org/prd/abstract/10.1103/PhysRevD.15.2738
- Quantum error correction under surface-code threshold, *Nature* (2025): https://www.nature.com/articles/s41586-024-08449-y

### Files in this package

- `tron_part3_research.py` — full reproducible source and assertions
- `quantum_normalized_diagnostics.csv` — 2–6 qubit state families, rank, normalized volumes, minimum-cut negativity
- `coherent_transition_thresholds.csv` — integer transition thresholds for the spatial-integration law
- `network_architecture_phase_diagram.csv` — 12-node exact optimal contiguous partition vs integration length
- `cosmic_spacings_and_architecture.csv` — proper/comoving spacing cancellation and toy count
- `normalized_quantum_polytope.png` — units-invariant geometric shape diagnostic
- `quantum_coherence_sweep.png` — dephasing diagnostic
- `optimal_physical_mind_size.png` — optimum size vs coherence length
- `network_mind_architecture.png` — discrete network mind domain transitions
- `cosmic_comoving_vs_proper_spacing.png` — arrival-time separation comparison

**Bottom line:** mathematical geometry can produce candidate integration exponents, but it is a *physical composition-and-measure theorem*, not the mere existence of a polytope, that is needed to derive a predictive hedonic scaling law. The optimum architectures follow after that theorem and appropriate causal/resource constraints are supplied.
