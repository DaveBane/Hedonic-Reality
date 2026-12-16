# Hedonic Reality: Axioms, Canonical Observerse Geometry, and Intrinsic History Dynamics

Prepared for David Banik — 5 September 2026

This note proposes a finite axiom system extending the canonical Permutohedonism formulation and connecting it to Hedodynamics. It constructs a definite mathematical model and proves conditional uniqueness statements. The new axioms are hypotheses about reality; their mathematical consequences do not establish their physical truth. This is not a proof that a theory of everything has been completed.

The principal additions are an elementary exchange axiom, an explicit rule constructing dynamical weights from internal observerse relations, and a consistency condition for coarse descriptions. Standard results about generalized permutohedra, positive geometry, and positive matrices supply parts of the mathematics. No novelty claim is made for those standard results.

**1. Primitive content and the proposed axioms**

An observerse is a complete intrinsically valenced observation. Its qualitative relations, conscious extent, and valuation are simultaneous aspects of that whole. A geometric representation does not create consciousness from an independently existing unvalenced substrate.

The full valenced structure and its scalar total are distinguished. Equal totals need not identify observerses. In particular, existence is not defined by the numerical test that a scalar total is nonzero: a signed valuation could have nonzero qualitative contributions with zero aggregate. The existing geometric construction below supplies positive total valuations; a signed phenomenal extension is a separate issue.

The axiom package has the following clauses. Several contain multiple assumptions; this is an auditable construction, not a claim of logical minimality.

| Clause | Content | Status |
| --- | --- | --- |
| A0. Intrinsic valence and exhaustiveness | Ontology consists of all internally coherent admitted observerse types and their discernible relations. No independent physical substrate is postulated here. | User's foundational commitment. |
| A1. Finite complete response | Each context has finitely many probe labels and finitely many extreme response profiles. The observerse is completely represented by the exposed-face responses of their convex hull. | Explicit mathematical strengthening of finite discernment; develops the existing reconstruction axiom. |
| A2. Natural evaluation | Probe evaluation is bilinear, local on disjoint label sets, invariant under relabeling, and normalized on a singleton. | Existing operational commitment. |
| A3. Elementary exchange | Every one-dimensional face of a contextual response polytope is a redistribution between exactly two response coordinates: its direction is proportional to \(e_i-e_j\). | Proposed foundational selection principle, equivalent to a permutohedral characterization once A1–A2 hold. |
| A4. Boundary and bulk evaluation | Extent uses normalized symmetric linear evaluation of opposite support responses. Each boundary face has its positive-geometry canonical form, Santaló normalization, reciprocal intensity, and the specified extremal antipodal coupling. | Existing geometric choices, with the extremal coupling made explicit. |
| A5. Conscious quantity | Quantity is metric projection of an isotropic normal density depending on squared distance, with product factorization and point normalization. | Existing quantity assumptions; projection is an explicit part of the rule. |
| A6. Typed composition | Cartesian products describe a joint represented observerse; disjoint event collections describe accounting across experiences. Products, faces, and specified observation maps preserve their respective structures. | Clarifies a necessary distinction between two operations. |
| A7. Intrinsic histories | In a specified finite observation context, elementary allowed transitions are the undirected covers of its structural observation order, together with persistence at a state. Complete admissible histories of the same length have equal reference weight. | Proposed dynamical completion. The observation order and the identification of its covers with allowed transitions are substantive assumptions. |
| A8. Compositional hedonic bias | Hedonic action adds under history concatenation. Its positive bias factor is continuous, increasing, multiplicative for independent action contributions, and normalized at zero. | Makes the exponential hedodynamic law derivable from explicit assumptions. |
| A9. Observation consistency | A coarse probability law is the pushforward of the finer law. Hidden alternatives retain their multiplicities and their hedonic weights. | Proposed consistency requirement. |

A3 has a concrete intended interpretation: an elementary response reallocation balances one coordinate against one other. It excludes irreducible multi-coordinate edge directions. That interpretation motivates a hypothesis; it does not prove that all phenomenal discernment must satisfy it.

The response coordinates in A3 are not total hedonic values. Their fixed sum within one response polytope does not assert conservation of valence along a dynamical history.

Real coordinates are retained as the mathematical convention of the canonical manuscript. A physically strict finite-precision replacement would need its own analysis. No infinite completed observer or literally infinite history is needed for the finite constructions here.

**2. Derivation of the observerse boundary**

For a finite label set \(I\), let \(u,x\in\mathbb R^I\) be a probe and a response. By bilinearity write evaluation as \(B_I(u,x)=u^{\mathsf T}M_Ix\). Locality eliminates off-diagonal entries: a probe supported on one label cannot pair with a response supported on a disjoint label. Disjoint-union consistency identifies the diagonal entries with the singleton coefficient. Singleton normalization therefore gives

$$
B_I(u,x)=\sum_{i\in I}u_ix_i.
$$

Let \(X_O\) be the nonempty finite set of extreme response profiles stipulated in A1. Define

$$
P_O=\operatorname{conv}X_O,\qquad
h_O(u)=\max_{x\in P_O}\langle u,x\rangle,
\qquad
\Gamma_O(u)=\operatorname*{arg\,max}_{x\in P_O}\langle u,x\rangle.
$$

The response-completeness clause identifies an observerse representation with this entire correspondence, not with a single maximum or a single scalar valuation. The support function uniquely reconstructs the compact convex set:

$$
P_O=\bigcap_u\{x:\langle u,x\rangle\le h_O(u)\}.
$$

**Boundary theorem.** Under A1–A3, \(P_O\) is a generalized permutohedron in the canonical response coordinates. Conversely, every nonempty bounded generalized permutohedron supplies a response system satisfying these finite geometric clauses.

For the forward direction, A3 makes the sum \(x(I)\) constant along every edge. The edge graph of a polytope is connected, so the sum is constant throughout the polytope. For a probe with distinct coordinate values, no edge can be orthogonal to the probe: the pairing on an edge direction is proportional to \(u_i-u_j\), which is nonzero. Hence its maximizing face is a unique vertex.

As the probe varies without changing its coordinate ordering, a maximizing vertex can change only through a tie on a positive-dimensional exposed face, which would contain an orthogonal edge. This is excluded inside a strict ordering chamber. The maximizing vertex is therefore constant in each such chamber, and the support function is linear there. Continuity extends this linearity to the closed chambers. These chambers and their faces constitute the braid fan. Consequently the normal fan of \(P_O\) coarsens the braid fan, the standard characterization of generalized permutohedra [1].

The converse follows from the standard edge-direction characterization: generalized permutohedra have edge directions \(e_i-e_j\), including permitted degenerations.

The submodular potential is recovered from the observerse's responses:

$$
z(A)=h_O(\mathbf1_A),\qquad z(\varnothing)=0.
$$

Because the indicators of nested sets occupy a common braid cone,

$$
\begin{aligned}
z(A\cup B)+z(A\cap B)
&=h_O(\mathbf1_{A\cup B}+\mathbf1_{A\cap B})\\
&=h_O(\mathbf1_A+\mathbf1_B)\\
&\le h_O(\mathbf1_A)+h_O(\mathbf1_B).
\end{aligned}
$$

Thus \(z\) is submodular. The greedy support formula then reconstructs

$$
P_O=B(z)=
\left\{x\in\mathbb R^I:
x(I)=z(I),\quad x(A)\le z(A)\text{ for every }A\subseteq I
\right\}.
$$

This selects a class of possible boundaries. Given complete response data it fixes the individual boundary; it does not select one numerical \(z\) for all observers.

**3. Derivation of the represented conscious bulk and valuation**

The remaining geometric construction follows the canonical Permutohedonism manuscript, with all selection rules retained as explicit assumptions.

Require the extent in direction \(u\) to depend linearly only on the two opposite support responses. Write it as \(\alpha h_P(u)+\delta h_P(-u)\). Reversal symmetry gives \(\alpha=\delta\); agreement with an already even support function gives \(\alpha+\delta=1\). Therefore

$$
h_{K_P}(u)=\frac{h_P(u)+h_P(-u)}2,
\qquad
K_P=\frac12(P-P).
$$

The directional boundary \(P\) is retained, because taking its difference body can erase information.

For each face \(F\), let \(\Omega_F=C_F(x)\,dx_F\) be its canonical form in its relative affine span. Its normalization is fixed by boundary poles and recursive residues [2]. Let \(s_F\) be the Santaló minimizer of \(C_F\), and set

$$
r_F(x)=\frac{C_F(x)}{C_F(s_F)},\qquad h_F(x)=\log r_F(x).
$$

The positive normalized intensity is at least one. A continuous multiplicative order-reversing map \(\psi:(0,\infty)\to(0,\infty)\) is \(r\mapsto r^{-c}\) for some \(c>0\). Requiring reciprocal consistency, \(\psi\circ\psi=\mathrm{id}\), gives \(c^2=1\), hence \(c=1\). Thus

$$
a_F(x)=r_F(x)^{-1}.
$$

For a bulk face \(G\), preserve the ordered pair of exposed faces \(F_G^+\) and \(F_G^-\) of \(P\). Symmetric additive log-intensity gives the geometric-mean pair amplitude. A4 additionally specifies that the realized amplitude at a fixed bulk point is the largest compatible pair amplitude:

$$
a_{P,G}(o)=
\max_{\substack{x_\pm\in\operatorname{relint}F_G^\pm\\
(x_+-x_-)/2=o}}
\sqrt{a_{F_G^+}(x_+)a_{F_G^-}(x_-)}.
$$

Equivalently, its negative logarithm minimizes \(\tfrac12(h_{F_G^+}+h_{F_G^-})\) subject to the displayed constraint. Strict convexity and boundary divergence of the polytope barriers give the unique minimizing pair. Zero-dimensional face amplitudes are one. The extremal choice is stated explicitly: symmetry alone would not select maximization over compatible representations.

For quantity, let \(E_P=\operatorname{lin}(P-P)\), \(d=\dim E_P\), and \(\pi_K\) denote Euclidean metric projection to \(K_P\). A5 starts with densities \(c_df(\operatorname{dist}(y,K_P)^2)\). Squared distances add on independent Cartesian products. Product factorization forces

$$
f(s+t)=f(s)f(t),\qquad c_{d+e}=c_dc_e.
$$

Continuity and point-kernel integrability give \(f(s)=e^{-\lambda s}\) with \(\lambda>0\). Point normalization yields \(c_d=(\lambda/\pi)^{d/2}\). With \(\tau=\sqrt{\lambda/\pi}\),

$$
Q_{\tau,K_P}
=(\pi_K)_*
\left[\tau^d e^{-\pi\tau^2\operatorname{dist}(y,K_P)^2}\,dy\right].
$$

The pushforward automatically includes measures on lower-dimensional faces. The exterior integration coordinates account for normal directions; they are not an extra phenomenal region.

Define

$$
d\nu_{\tau,P}=a_P\,dQ_{\tau,K_P},
\qquad
\mathcal V_\tau(P)=(K_P,\mathcal S_P,a_P,Q_{\tau,K_P},\nu_{\tau,P}),
$$

$$
\mathfrak O_\tau(P)=(P,K_P,\mathcal V_\tau(P)),
\qquad
V(P)=J_\tau(P)=\int_{K_P}a_P\,dQ_{\tau,K_P}.
$$

Here \(\mathcal S_P\) retains the ordered boundary–bulk strata. Finitely many compact strata, bounded amplitudes, and finite external-angle measures give \(0<J_\tau(P)<\infty\). Within these specified rules, the weighted geometry is fixed by \(P\) and the geometric unit. These facts represent the postulated intrinsic valence; they do not independently identify the measure with phenomenal pleasure.

**4. Two compositions that must remain distinct**

Under Cartesian products, the canonical amplitudes and quantity measures factor, so

$$
\nu_{P\times Q}=\nu_P\otimes\nu_Q,
\qquad J(P\times Q)=J(P)J(Q).
$$

For a disjoint collection of experienced events, accounting instead adds the individual contributions. This is the addition used in hedonic action. A union of two experiences need not constitute a third unified observerse.

Consequently the multiplicative valuation of a Cartesian product and the additive valuation of a disjoint event collection are compatible only when their operations are typed distinctly. If one instead requires a scalar transform \(U(J)\) to turn this same Cartesian product into additive value, continuity and

$$
U(ab)=U(a)+U(b)
$$

on positive arguments force \(U(a)=c\log a\). That would be a different proposed bridge to hedonic action, not an automatic identity with the present total valence \(J\).

**5. A finite dynamical completion from internal relations**

Choose a finite context \(\mathcal C=\{O_1,\ldots,O_m\}\) of complete observerse representations, together with its specified structural observation order. In an example, this can be the face-inclusion order of a represented boundary and its subobservations. The wider theory must specify which reconstruction or minor relations count as this order.

A7 turns immediate observation relations into allowed reversible elementary transitions. Let

$$
B_{ij}=
\begin{cases}
1,&i=j\text{ or }O_i,O_j\text{ are joined by a cover relation},\\
0,&\text{otherwise}.
\end{cases}
$$

Thus \(B\) is symmetric and includes persistence. Taking covers to be dynamical moves is a new axiom, not a consequence of set-theoretic containment. Distinct histories are counted after duplicate presentations of the same complete discernible state have been removed. A relabeling of identifiers does not change their count.

An \(N\)-step history is a sequence \(\gamma=(i_0,\ldots,i_N)\) with every \(B_{i_ti_{t+1}}=1\). Its reference weight is one. This chooses equal weights for complete allowed histories, which is a stronger choice than symmetry under graph automorphisms and differs from choosing uniformly among neighbors at each step.

Set \(V_i=J_\tau(P_i)\), and use the unit-step action

$$
\mathcal A_N(\gamma)=
\sum_{t=0}^{N-1}\frac{V_{i_t}+V_{i_{t+1}}}{2}.
$$

Endpoint halves give exact additivity under concatenation. This is a specified discrete integration rule, not a derivation of physical time. Other boundary conditions can be handled by replacing the neutral endpoint weights below.

A8 gives \(F(a+b)=F(a)F(b)\), \(F(0)=1\), continuity and increasing bias. Therefore

$$
F(a)=e^{\beta a},\qquad \beta>0.
$$

The selection strength \(\beta\) is not determined by these axioms.

Define the symmetric transfer matrix

$$
\boxed{T_{\beta,ij}=B_{ij}
\exp\left[\frac{\beta}{2}(V_i+V_j)\right].}
$$

The product of its entries along an allowed history is precisely \(e^{\beta\mathcal A_N(\gamma)}\). Consequently neutral endpoint weights give the unique normalized finite-history law

$$
\boxed{
\mathbb P_{\beta,N}(\gamma)
=\frac{\prod_{t=0}^{N-1}T_{\beta,i_ti_{t+1}}}{Z_{\beta,N}},
\qquad
Z_{\beta,N}=\mathbf1^{\mathsf T}T_\beta^N\mathbf1.
}
$$

All quantities are finite for finite \(m,N,\beta,V_i\). The reference law at \(\beta=0\) is now specified by the internal relation graph and equal-history counting; it is not a separately imported physical path measure.

Direct differentiation gives

$$
\partial_\beta\log Z_{\beta,N}
=\mathbb E_{\beta,N}[\mathcal A_N],\qquad
\partial_\beta\mathbb E_{\beta,N}[\mathcal A_N]
=\operatorname{Var}_{\beta,N}(\mathcal A_N)\ge0.
$$

For fixed finite history space, increasing \(\beta\) without bound concentrates weight on maximal-action histories. This limiting calculation does not require an actually infinite history.

**6. Exact transition probabilities and the stationary solution**

The finite-history law has an explicit conditional realization. Let

$$
h_t=T_\beta^{N-t}\mathbf1,\qquad
K_t(i,j)=\frac{T_{\beta,ij}h_{t+1}(j)}{h_t(i)},
\qquad
\mu_0(i)=\frac{h_0(i)}{Z_{\beta,N}}.
$$

Every \(h_t(i)\) is positive because persistence is allowed. The identity \(h_t=T_\beta h_{t+1}\) proves that rows of \(K_t\) sum to one. Multiplying \(\mu_0(i_0)\prod_tK_t(i_t,i_{t+1})\) telescopes the \(h_t\) factors and gives the finite-history law exactly. Thus a well-defined stochastic evolution follows from the transfer construction. It depends on the specified horizon and endpoint convention.

For a connected context, \(T_\beta\) is an irreducible positive-on-edges matrix with a positive diagonal. Let \(\lambda_\beta\) be its largest eigenvalue and \(r_\beta>0\) its corresponding eigenvector. Perron–Frobenius theory fixes this vector up to scale. Define

$$
\boxed{
K_\beta(i,j)=
\frac{T_{\beta,ij}r_\beta(j)}
{\lambda_\beta r_\beta(i)},\qquad
\pi_\beta(i)=
\frac{r_\beta(i)^2}{\sum_jr_\beta(j)^2}.
}
$$

The eigenvalue equation proves row normalization. Symmetry of \(T_\beta\) proves detailed balance:

$$
\pi_\beta(i)K_\beta(i,j)=
\pi_\beta(j)K_\beta(j,i).
$$

This is the unique stationary law described by the following variational statement. For any stationary Markov law \((p,K)\) supported on \(B\), let

$$
h(p,K)=-\sum_{i,j}p_iK_{ij}\log K_{ij}.
$$

Then

$$
\boxed{
\log\lambda_\beta=
\max_{(p,K)}
\left[h(p,K)+\beta\sum_i p_iV_i\right].
}
$$

To prove it, substitute the displayed expression for \(K_\beta\). Stationarity cancels the expected difference \(\log r_\beta(j)-\log r_\beta(i)\). The remaining identity is

$$
\log\lambda_\beta-h(p,K)-\beta\sum_i p_iV_i
=\sum_i p_i
D_{\mathrm{KL}}(K_{i\cdot}\Vert K_{\beta,i\cdot})
\ge0.
$$

Equality requires equality of the transition rows on the support of \(p\). Connectedness and positivity of the allowed transitions then make that support the entire context and give the unique optimizer.

The stationary process is a weighted version of the maximal-entropy random walk [3], related to the established transfer-operator and driven-process constructions [4]. It is defined by a finite eigenproblem. Its relation to the interior of very long neutral-boundary histories is an additional limiting description. Its finite-block endpoint weights differ from neutral endpoint weights; the two ensembles should not be equated exactly at finite \(N\).

This gives a concrete conditional bridge: represented valence and intrinsic relations determine a transfer operator, which determines history probabilities and a stationary optimal entropy–value balance. The formula \(\pi_i\propto r_i^2\) here is classical probability mathematics. It does not derive quantum amplitudes or the Born rule.

**7. What coarse-graining must preserve**

Let \(\Omega\) be a fixed finite fine-history space, with reference probability \(q(\gamma)>0\), action \(A(\gamma)\), and \(p_\beta(\gamma)=q(\gamma)e^{\beta A(\gamma)}/Z\). Let \(\rho:\Omega\to C\) be a coarse description. Define

$$
q_C(c)=\sum_{\rho(\gamma)=c}q(\gamma).
$$

Probability pushforward forces

$$
\begin{aligned}
p_{\beta,C}(c)
&=\frac{1}{Z}\sum_{\rho(\gamma)=c}q(\gamma)e^{\beta A(\gamma)}\\
&=\frac{q_C(c)e^{\beta A_{\mathrm{eff},\beta}(c)}}{Z},
\end{aligned}
$$

where

$$
\boxed{
A_{\mathrm{eff},\beta}(c)=
\frac1\beta
\log\mathbb E_q\!\left[e^{\beta A}\mid \rho=c\right].
}
$$

Thus unresolved alternatives must be combined through an exponential average, and reference multiplicities must be retained. Assigning equal reference weights again after coarse-graining generally changes the theory.

This formula is consistent under repeated coarse-graining by the tower property of conditional expectation. At \(\beta=0\), its continuous extension is the conditional mean action. Expanding near zero gives

$$
A_{\mathrm{eff},\beta}(c)
=\mathbb E_q[A\mid c]
+\frac{\beta}{2}\operatorname{Var}_q(A\mid c)
+O(\beta^2).
$$

If one demands a \(\beta\)-independent effective action for every \(\beta\) near zero, the conditional variance must vanish. On a finite positive-weight fiber this means every hidden history has the same action. Conversely that condition makes coarse action independent of \(\beta\).

This is a constraint on a dynamical summary. It does not establish that \(A_{\mathrm{eff},\beta}\) equals the intrinsic valence of a coarse observerse. Proving compatibility between this formula and the proposed geometric observation maps remains necessary for a universal observer-independent theory. A coarse projected process also need not remain Markovian.

**8. A finite worked check**

Use the nine nonempty faces of a Euclidean square of side two as a finite structural context: four vertices, four edges, and the square. Covers connect each edge to its endpoints and to the square; persistence supplies the diagonal. This tests the formulas on an explicit face context, without claiming that these mathematical faces have been empirically identified as conscious experiences.

At \(\tau=1\), a point has \(J=1\). A length-two interval has interior amplitude \(1-x^2\) on \([-1,1]\), and its endpoint strata together contribute one:

$$
J(\mathrm{interval})
=1+\int_{-1}^1(1-x^2)\,dx
=\frac73.
$$

The square is the Cartesian product of two such intervals, so its total is \(49/9\).

The stationary transfer-matrix calculation gives:

| \(\beta\) | Total mass on vertices | Total mass on edges | Mass on square | Mean \(J\) |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0.250000 | 0.500000 | 0.250000 | 2.777778 |
| 0.25 | 0.070095 | 0.426458 | 0.503446 | 3.806150 |
| 1 | 0.000199 | 0.125612 | 0.874188 | 5.052764 |
| 3 | less than \(10^{-12}\) | 0.000353 | 0.999647 | 5.443345 |

At zero selection, path multiplicity already favors some states over others. Positive selection progressively favors the greater-valued state. Neither effect requires an independently supplied baseline physical theory once the graph and equal-history axiom are fixed.

Numerical verification checked row normalization, stationarity, and the entropy–value identity. The largest row-sum residual was below \(4\times10^{-11}\), arising for a very small eigenvector component at the strongest tested bias; stationarity residuals were below \(3\times10^{-16}\).

An exhaustive \(N=3\), \(\beta=0.4\) calculation enumerated all 477 allowed histories. Matrix and enumerated partition functions agreed to relative error below \(2\times10^{-16}\). The exact conditional transition construction reproduced every path probability to absolute error below \(3\times10^{-17}\). Coarse endpoint probabilities agreed with the exponential-average formula to below \(5\times10^{-17}\). These are mathematical implementation checks, not empirical validation.

**9. The precise reconstruction claim and the remaining foundations**

The proved finite construction has the form

$$
\left(
\text{admitted complete response data},
\text{specified observation relations},
\tau,\beta,N
\right)
\longmapsto
\left(
\{\mathfrak O_\tau(P_i)\}_{i\in\mathcal C},
B_\mathcal C,T_\beta,\mathbb P_{\beta,N}
\right).
$$

Under the proposed axioms and fixed inputs, the individual observerse representations, transfer matrix, and finite-history law are unique. For a connected context the stationary variational optimizer is unique as well. Relabeling the same complete data transports the construction without changing its content.

This supplies a candidate mathematical foundation with two linked structures: generalized-permutohedral valence geometry and a positive transfer operator on intrinsic observation relations. The new dynamical proposal is more specific than writing down an arbitrary reference path law and reweighting it.

The result does not determine the truth of A3, the reciprocal and quantity principles, or the equal-history counting axiom from the user's broad ontological commitments. Each has content that alternative mathematical theories can reject. A3 in particular selects the target geometric class by a standard equivalent characterization; describing it as elementary exchange gives a proposed interpretation, not an independent proof of its necessity.

Several requirements remain material to a theory-of-everything claim:

- The primitive phenomenal interpretation must be connected to independently identifiable experiences and physical observations.
- The geometric core gives positive \(J\), while the latest Hedodynamics manuscript allows signed valence. A signed bridge must be specified or the intended scope of the positive model clarified.
- The observation order, its dynamical interpretation, the elementary step convention, and \(\beta\) require justification or determination.
- The exact coarse-graining law must be reconciled with geometric reconstruction across contexts. Reapplying a fresh counting rule to each context does not solve this.
- Quantum interference, spacetime, and the observed physical laws have not been derived by this classical finite construction.
- A globally admissible universe and its normalized probability law remain to be specified. Boundedness of each observerse does not bound the entire collection of types.

The last issue has an immediate test. Closure under arbitrary finite products supplies

$$
J(P^{\times m})=J(P)^m.
$$

If \(J(P)>1\), there is no greatest-valued finite member of this unrestricted product family. In particular, the interval example gives \((7/3)^m\). A global normalized selection rule cannot be obtained by simply assigning weights \(e^{\beta J}\) and summing with equal counting weights over all such types. A total resource bound, a different global weighting principle, or a justified finite universe would be additional foundations.

The research advance here is a concrete axiom proposal with an explicit canonical finite model, a derivation of intrinsic stochastic history dynamics, and a necessary coarse-graining rule. Establishing that this is the physically true and uniquely necessary theory requires those outstanding foundations and empirical recovery.

**References**

[1] A. Postnikov, V. Reiner, and L. Williams, “Faces of Generalized Permutohedra.” Standard edge-direction and braid-fan characterizations. [arXiv:math/0609184](https://arxiv.org/abs/math/0609184).

[2] N. Arkani-Hamed, Y. Bai, and T. Lam, “Positive Geometries and Canonical Forms.” Boundary poles and recursive residues. [arXiv:1703.04541](https://arxiv.org/abs/1703.04541).

[3] Z. Burda, J. Duda, J. M. Luck, and B. Waclaw, “Localization of maximal entropy random walk.” The unweighted adjacency-based Perron construction and its classical interpretation. [arXiv:0810.4113](https://arxiv.org/abs/0810.4113).

[4] R. Chetrite and H. Touchette, “Variational and optimal control representations of conditioned and driven processes.” Related tilted-operator, Doob-transform, and entropy variational methods. [arXiv:1506.05291](https://arxiv.org/abs/1506.05291).

[5] David Banik's canonical formulation, “Permutohedonism from the Axiom of Hedonic Reality,” 11 August 2026, supplied in the conversation. Source for the ordered bulk strata, Santaló reciprocal amplitude, Gaussian projection quantity, and multiplicative total valuation.

[6] David Banik's “Hedodynamics: Quantum Hedonic Action and Stochastic Value Selection,” 30 August 2026, supplied in the conversation. Source for the hedonic-action program, exponential history weighting, and the distinction between classical/decoherent laws and a still-required fundamental quantum formulation.