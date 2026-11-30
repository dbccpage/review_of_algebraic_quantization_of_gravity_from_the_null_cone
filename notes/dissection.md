# A critical reading of *An algebraic quantization of gravity from the null cone* — clock domains and closed-gluing convergence

Venkatesa Chandrasekaran, *"An algebraic quantization of gravity from the null cone"*, Leinweber Institute for Theoretical Physics, Stanford University, manuscript dated November 23, 2026 (`arXiv:2611.34924v1 [hep-th]`, submitted November 25, 2026, 83 pages; pinned local copy `paper.pdf`, SHA-256 `d17caccbee57cfbee6fc2eeed2e5a53467c9401be979fd2952aa2bf92d5443af`).

The sharpest question concerns the closed AdS trace in (5.44)–(5.45). The insertion on the disjoint diamond has mean zero. Completing each row of the sum therefore gives zero, even when the thermal trace is infinite. What ensures convergence when the cut states can be included in any order? Section 4.7 gives an explicit test of this inference.

A second question concerns the incoming Gaussian at fixed positive corner area. Appendix C constructs a clock on the support of a limiting form. Does that support contain the Gaussian after removal of the field regulators? Section 4.5 distinguishes the overlap needed for a nonzero projected state from the stronger limit in (5.19).

The executable checks verify selected identities and finite-model diagnostics. Claims about the completeness of the paper’s arguments remain source-based mathematical judgments. The examples isolate particular inferences. A counterexample to the complete gravitational construction would also have to satisfy its gravitational gluing and domain conditions.

The paper develops classical characteristic data and edge modes on intersecting null cones. Its exact calculations include the JT clock states, the dilogarithm amplitude for one angular harmonic, the one-loop Schwarzschild coefficient and the two-sided horizon integral. In the sections below, **the paper shows** marks a derivation on its stated terms, **the paper assumes** identifies an input, and **the paper claims** introduces a conclusion whose argument we examine. Equation and page references follow the pinned 83-page manuscript.

---

## 1. Sections 5.3–6.2 and Appendix E, sentence by sentence

These closing physics and axiomatic sections state what the null-cone formalism is supposed to establish about black holes, spacetime topology, semiclassical gravity, and Euclidean equivalence. We examine them first, before accepting their interpretation of earlier sections.

### 1.1 "For this reason we use a marginally trapped surface as our local notion of a black hole." (Section 5.3, p. 45)

**The paper shows** why future infall distinguishes a global event horizon from the local conditions in (5.51). On a smooth future marginal Schwarzschild cut, $\Theta_{(\ell)}=0$ and $\Theta_{(n)}<0$, and (5.52a) gives $\nabla_a\varrho\nabla^a\varrho=0$. At the bifurcation sphere both null expansions vanish.

**The paper assumes**, however, in `(5.66)`–`(5.69)` that this classical marginality condition restricts the trace `Z(ℓ)` in `(5.66)`. In the quantum Hilbert space $\mathcal{H}_{\mathscr{D}}$ of `(5.1)`–`(5.2)`, the projector $P_{\mathscr{D}} = \mathbf{1}_{[0,\ell(\mathscr{D})]}(\widehat{\bar{u}}_*)$ restricts only the averaged affine clock; it contains no projection onto $\widehat{\Theta}_{(\ell)}|_S = 0$.

**What this would need.** An explicit self-adjoint operator realization of $\widehat{\Theta}_{(\ell)}|_S$ on $\mathcal{H}_{\mathscr{D}}$ (or a demonstration that expanding about the classical Schwarzschild saddle with $\Theta_{(\ell)} = 0$ in `(5.66)` approximates the full trace `Z_{D,1}` over $\mathcal{H}_{\mathscr{D}}$ rather than only a selected saddle-point sector).

### 1.2 "By computing $q$ for the gravitational clock on the future null cone of a marginally trapped surface, we have thus recovered the same logarithmic correction to the entropy of a Schwarzschild black hole at fixed mass." (Section 5.3, p. 49)

**The paper shows** a clean chain of algebra in `(5.56)`–`(5.69)`: if $\frac{1}{\ell}\int_0^\ell Z(\ell') d\ell' = [1 - q + o(1)]Z(\ell)$ with $q \in (0,1)$, then $\log Z_{\mathscr{D},1} = [\frac{q}{1-q} + o(1)]\log(\ell/\ell_0)$, giving the area-ensemble entropy log coefficient $\frac{q}{2(1-q)}$ in `(5.65)`. Using the one-loop conformal anomaly coefficient $\frac{53}{45(4\pi)^2}$ on a smooth $R_{ab}=0$ background with $\int_S R[q] dA = 8\pi$, `(5.67c)` gives $\frac{106}{45}\log s_b$, the measure `(5.66)` shifts the exponent by $+1/2$ to $\frac{257}{90}$ (`q = 257/302` in `(5.68)`), and transforming from horizon area $s_b = 4\pi G_N M^2/\hbar$ to fixed mass $M$ subtracts $1/2$, returning $\frac{q}{2(1-q)} - \frac{1}{2} = \frac{106}{45}$ in `(5.69)`, matching Sen [34].

In (5.67a)–(5.67c) the smooth bulk and cap contributions cancel in the ratio of the one-loop determinants. The corner Euler term supplies the logarithmic coefficient. How well does the marginal Schwarzschild saddle approximate the full clock-projected trace? This requires specifying the ensemble, its boundary terms and the contribution of other configurations.

**Ensemble clarification.** Section 5.3 holds $\ell(\mathscr D)/r_h$ fixed along a scaling family. Footnote 23 relates its limiting value to $q$ through $x=(1-\epsilon)r_h/\ell(\mathscr D)$ and $q=2x^2/(1+x^2)$. The one-loop value $q=257/302$ gives $x^2=257/347$. Section 4.8 gives a distribution realizing both moments.

### 1.3 "Any set of more than $d_{\mathscr{D}}$ such fillings therefore admits a null superposition [74]." (Section 5.4, p. 50)

**The paper shows** accurately in `(5.70)` that if $\dim \mathcal{H}_{\mathscr{D}} = d_{\mathscr{D}} < \infty$, any Gram matrix $G_{ij} = \langle v_i | v_j \rangle$ of states $|v_i\rangle \in \mathcal{H}_{\mathscr{D}}$ has $\mathrm{rank}\,G \le d_{\mathscr{D}}$, so more than $d_{\mathscr{D}}$ interior-handle states are linearly dependent.

**The paper assumes** that adding arbitrary interior handles to a cobordism defines maps into the same $\mathcal{H}_{\mathscr{D}}$ constructed from null cones of spherical topology $S^2$ (`∫_S R[q] dA = 8π` in `(D.37)`) and that $\dim\mathcal{H}_{\mathscr{D}} < \infty$ has already been established (Section 5.2, examined in Sections 4.5–4.6 below).

**What this would need.** A derivation showing that the gluing path integral on higher-genus interior fillings stays inside the $S^2$-cut Hilbert space $\mathcal{H}_{\mathscr{D}}$ without topological superselection sectors.

### 1.4 "Here that component is null by (5.73), so spatial topology does not correspond to a superselection sector within $\mathcal{B}(\mathcal{H}_{\Sigma})$, whose center contains only multiples of the identity." (Section 5.4, p. 50)

**The paper claims** that `(5.73)` eliminates the Marolf–Maxfield factorization obstruction [74] (where a connected filling $|\mathscr{M}\rangle$ can have a nonzero component orthogonal to disconnected product preparations $|q_{ij}\rangle = u_i \sqcup u_j^\dagger$).

**The paper argues for (5.71)** by gluing a filling to a reflected filling and inserting single-boundary states on both cuts. The check is whether the product-boundary overlaps account for the full glued norm of every allowed connected preparation. If so, Parseval gives (5.73). For a finite sample the Schur residual $S=G_{CC}-G_{CP}G_{PP}^{+}G_{PC}$ measures the part outside the sampled product span. In $\mathbb C^2\otimes\mathbb C^2$, the overlap of $|11\rangle$ with $|00\rangle$ vanishes. Its squared residual is one for this product sample and zero for the full four-state product basis.

**Question for the gluing argument.** Does boundary insertion give an isometry for all allowed fillings, including connected ones? The finite Gram calculation tests only the preparations entered into it.

### 1.5 "Thus the area fluctuations on the disconnected caps reproduce the dependence on affine parameter along one Schwarzschild horizon generator from $-u_L$ to $u_R$." (Section 5.4, p. 51)

**The paper shows** a genuine analytic calculation in `(5.75)`–`(5.77b)`: pairing linearized odd-parity quadrupole graviton modes at frequency $\omega$ in the Hartle–Hawking entangled state `(5.75)` produces the Fourier integral `(5.76)`, which evaluates analytically by contour residue summation at $z_n = i n$ via $\int_0^\infty \frac{x\cos(ax)}{\sinh(\pi x)}\,dx = \frac{1}{4\cosh^2(a/2)}$ at $a = \log(u_L/u_R)$ to $-c_\perp/(u_L + u_R)^2$ (cross-checked numerically by quadrature in `checks.py`), and Gaussian Wick contractions under the Raychaudhuri relation `(5.77a)` yield the factor $2$ in the second-derivative area correlator $2 c_\perp^2 / (u_L + u_R)^4$ in `(5.77b)`.

**The paper assumes** the regime $\ell_P \ll u_L, u_R \ll r_h$, linearized perturbations around fixed Schwarzschild backgrounds, and Gaussian normal ordering in the freely falling vacuum. This is a sound perturbative two-sided entanglement calculation; it does not depend on the nonperturbative finite-dimensionality claims of Section 5.2.

### 1.6 "In this limit, invariance of the amplitude under field shifts in the interior yields the Einstein equations in each subregion, and matching Cauchy data across the intermediate slices joins their solutions into a single spacetime between the external boundaries, as in Figure 19." (Section 6, pp. 51–52)

**The paper shows** in `(6.1a)`–`(6.4)` that if an incoming state in $\mathcal{H}_\omega$ is sharply peaked at $(\phi_i)$ with $O(\hbar)$ variance and the relative $S$-matrix satisfies the shift invariance `(4.2d)`, then stationary-phase evaluation at $\hbar \to 0$ recovers the classical constraint equations `(3.5)` and Einstein equations $R_{ab} - \frac{1}{2}R g_{ab} + \Lambda g_{ab} = 0$ in `(6.4)`.

**The paper assumes** that coherent incoming states of sharp phase-space localization $O(\hbar)$ exist *inside* $\mathcal{H}_{\mathscr{D}} = P_{\mathscr{D}} \mathcal{H}_\omega$ (after the clock cutoff) and evolve without hitting null caustics before $\Sigma_1$, and that the formal operator identity `(4.2d)` holds in a representation of the full nonlinear reduced action.

**What this would need.** Identify the regularity and domains needed to implement the field variations in the chosen gravitational representation, and control the spread of a clock-projected coherent state during evolution.

### 1.7 "the equation for the expectation value becomes" $E_{ab}[\bar{g}] + \langle E^{(2)}_{ab}[h,h]\rangle_{\mathcal{G}} = O(\hbar^2)$ (keeping terms through $O(\hbar)$ in `(6.11)`–`(6.12)`, Section 6.2, p. 53)

**The paper shows** formally that expanding exact classical solution families $E_{ab}[g(\phi)] = 0$ around $\phi_0$ in `(6.6)`–`(6.12)` keeps tangent variations on shell ($E^{(1)}[\delta_I g] = 0$), produces the second-order identity `(6.12)`–`(6.13)`, and satisfies $\nabla^a E^{(2)}_{ab}[h, h] = 0$ in `(6.15)` at order $\varepsilon^2$ by the classical contracted Bianchi identity.

Appendix D.2, p. 71, specifies subtraction of the local vacuum singularity before coincidence in the affine and transverse directions. In (6.14) the covariance pairs tangents obtained by varying exact solutions. Each tangent already solves the linearized equations.
**What this would need.** Give the renormalized coincident graviton tensor in (6.13), or the equivalent prescription on the reduced phase space. Which finite local curvature terms are allowed, and how does the resulting tensor satisfy the Bianchi/Ward identity?
For a separately proposed spacetime filter $S$, preservation of $\ker E^{(1)}$ would suffice to keep a filtered mode on shell. The matrix examples distinguish kernel preservation from commutation. They test hypothetical filters and furnish no evidence of a conservation violation in the paper.

### 1.8 "In Appendix E we show that first order gravity satisfies Lorentzian axioms under which amplitudes on closed spacetimes determine a Hilbert space on a cut and a trace on boundary observables. These axioms are equivalent to the Euclidean axioms of [36] when the Euclidean cylinder has finite trace." (Section 1 / Appendix E, p. 5, pp. 76–80)

**The paper shows** an operator-algebraic theorem in Appendix E.2 (`(E.6)`–`(E.14c)`): *assuming* a functional $\zeta_L$ on cobordisms satisfies Axioms 1–5 (`(E.1a)`–`(E.5)`, including finite compact-energy trace $\zeta_L(\mathrm{cl}_\Sigma(F_{\Sigma,g}^\dagger F_{\Sigma,h})) < \infty$), analytic continuation of boundary time/boost translations yields a Hilbert algebra, a bounded-below Hamiltonian, and an isometric intertwiner $V$ to a Euclidean theory satisfying the axioms of `[36]`, with positive integer sector weights $m(\mu)$.

**The paper claims** in Appendix E.3 (`(E.15)`–`(E.18)`) that first-order gravity realizes Axioms 1–5. However, Axiom 5 on the causal-diamond sector (`(E.17)`) directly imports `d_D = dim H_D < infinity` from `(5.39c)`, and Axiom 5 on the AdS boundary (`(E.18)`) directly imports `Z_beta < infinity` from `(5.45)`–`(5.46)`. Moreover, `(E.15a)` assumes closing a cobordism in the path integral equals `Tr_{H_Sigma}(a_hat)`. Thus Appendix E.3 inherits the unresolved obligations of Sections 5.2 and 5.4 without independent verification (an unclosed upstream dependency rather than a logical cycle).

**Dependency.** Appendix E can use the conclusions of Section 5. The strength of the application to gravity therefore turns on the earlier trace and closure arguments.

---

## 2. The Conclusion, sentence by sentence

The paper has no separate numbered "Conclusion" section at the end of Section 6; its concluding synthesis of claims appears in the Abstract (p. 1) and the Section 1 overview (pp. 4–5). Below we dissect each numbered claim from those synthesis statements against what was derived.

### 2.1 "Starting from first order gravity, we solve the gravitational constraints on intersecting null cones of a bulk subregion and obtain the reduced phase space at finite $G_N$." (Abstract, p. 1)

**The paper shows** this locally on smooth caustic-free truncated null cones `(e, e_Sigma) in B_epsilon` (`(3.18)`–`(3.19)`), deriving the Raychaudhuri clock `(3.27)` and symplectic form `(3.42b)`, `(A.14)`, `(A.39)`.

**The paper assumes** an invertible tetrad and a single Plebański simplicity branch `(3.4)`, smooth data without caustics inside each diamond, and a globally hyperbolic cover `(3.31)` whose overlapping diamonds match `(e_i, omega_i)` up to local Lorentz gauge (legitimate classical domain declarations, while quantum compatibility across refinements or transport maps between covers remains to be constructed).

### 2.2 "We promote its canonical Poisson brackets to commutation relations and use deformations of the reduced action to define an algebra of observables." (Abstract, p. 1)

**The paper shows** the Weyl relations `(4.20)` for linear canonical variables and the Buchholz–Fredenhagen generators `S_I(F)` in `(4.1)`–`(4.2e)`.

**Question about the algebra.** Equations (4.2d)–(4.2e) impose the nonlinear shift and causal-factorization relations. One quotients by the kernel of the supremum seminorm. For the proposed gravitational deformations, does this give a nonzero quotient in which the intended incoming algebra embeds faithfully? Section 4.3 discusses the scope of the cited construction.

### 2.3 "Equipped with this, we use Gaussian wavefunctions of canonical pairs to construct a nonperturbative Hilbert space representation, for which this algebra generates a type I factor." (Abstract, p. 1)

**The paper shows** that the incoming Weyl algebra on the fixed-area Fock space $\mathcal K_{\mathscr A}$ has weak closure $\mathcal B(\mathcal K_{\mathscr A})$. Given its embedding, the paper chooses a pure extension $\omega$ of the incoming Gaussian state. Equations (4.16)–(4.18) construct the corresponding GNS representation. Purity gives irreducibility and hence $\pi_\omega(\mathcal A)''=\mathcal B(\mathcal H_\omega)$.

Footnote 20 leaves equivalence across extensions open. Regularity, continuous generators and their operator domains enter the subsequent analytic operations. An occupation cutoff is unnecessary for the GNS representation. Finite dimensionality of the restricted diamond is a later claim.

### 2.4 "By composing amplitudes between states prepared on null cones, we then obtain a Lorentzian path integral in which each sum over intermediate states converges absolutely." (Abstract, p. 1)

**The paper shows** in `(4.29)`–`(4.31)` a Hilbert-space identity: for any unitary operators $U_1, U_2$ on a Hilbert space and normalized vectors $|\phi\rangle, |\psi\rangle$, inserting a resolution of the identity $\sum_\alpha |e_\alpha\rangle\langle e_\alpha| = \hat{1}$ satisfies $\sum_\alpha |\langle\phi|U_2|e_\alpha\rangle\langle e_\alpha|U_1|\psi\rangle| \le \|\phi\|\|\psi\|$ by Cauchy–Schwarz.

**What this would need.** This inequality applies to already constructed Hilbert vectors and bounded unitary operators on $\mathcal{H}_\omega$. It does not establish finiteness of closed thermal traces $\mathrm{Tr}(C^\dagger C) < \infty$ or define the interacting generator `Q(H_c)` / `e^{Xi_hat}` on $\mathcal{H}_\omega$, nor does it show that the formal path-integral measure `(4.5)` equals `(4.18)` beyond perturbation theory.

### 2.5 "As a check, we compute the amplitude for graviton pair creation and annihilation on a null cone nonperturbatively in $G_N$ and find a finite closed form expression, even though expanding first in $G_N$ yields a logarithmic divergence." (Abstract, p. 1)

**The paper shows** an exact sum in one angular channel (summing infinitely many radial modes $k \ge 1$) in `(4.33)`: $\sum_{k=1}^\infty 2(\Delta q_k)^4 e^{-2ik/s} = \mathrm{Li}_2(e^{-2i/s})/(2s^2)$ for $(\Delta q_k)^2 = 1/(2sk)$, with tail bound $|A(g) - A_N(g)| \le g^2/(2N)$ for $g = 1/s > 0$. Its finite-$N$ Taylor expansion yields $\frac{G_N^3}{3!}\frac{\partial^3}{\partial G_N^3}[\dots]|_{G_N=0} = -\frac{i}{s^3}\sum_{k=1}^N \frac{1}{k} = -\frac{i}{s^3}[\log N + O(1)]$ in `(4.34)` (exact rational cubic coefficient $-i H_N$ verified in `checks.py`), explained analytically by the nonanalytic $i g^3[\log(2g)-1]$ term in the small-$g$ expansion of $\frac{g^2}{2}\mathrm{Li}_2(e^{-2ig})$.

**Scope.** The observable selects one angular harmonic and sums all its radial modes. Footnote 17 motivates the prescribed affine shift $1/(s\omega_1)$ in the second source. Extending the calculation to other observables would require specifying their angular dependence.

### 2.6 "We next use diffeomorphism invariance of the path integral to show that a macroscopic causal diamond with a given maximum size has a finite dimensional Hilbert space." (Abstract, p. 1)

**The paper claims** that $\dim \mathcal{H}_{\mathscr{D}} < \infty$ follows from `(5.19)`, `(5.29)`, and `(5.38)`.

**What this would need.** Section 5.1 needs control of the incoming state on the limiting clock support. Section 5.2 then compares closed cycle gluings of the projected boundary data under a relative boost and uses a saddle estimate to obtain a sign contradiction. Appendix D.3 gives an independent focusing check. Sections 4.5–4.6 examine these arguments separately.

### 2.7 "and hence that its area operator has a discrete spectrum." (Section 1, p. 4)

**The paper shows** directly in `(5.40)` that if $\dim \mathcal{H}_{\mathscr{D}} = d_{\mathscr{D}} < \infty$, any self-adjoint operator on $\mathcal{H}_{\mathscr{D}}$ has at most $d_{\mathscr{D}}$ eigenvalues.

**What this would need.** Since discreteness here is a corollary of $\dim\mathcal{H}_{\mathscr{D}} < \infty$, it inherits every obligation in Claim 2.6 above.

### 2.8 "From the Lorentzian trace we obtain the Bekenstein Hawking entropy for marginally trapped surfaces and calculate its logarithmic correction for large Schwarzschild black holes, recovering at one loop the coefficient Sen obtained through Euclidean methods." (Abstract, p. 1)

**The paper shows** the exact arithmetic linking `(5.58)`, `(5.67c)`, `(5.68)`, and `(5.69)`.

The one-loop determinant ratio at the marginal Schwarzschild saddle gives (5.67c). Extending this saddle result to the full projected trace requires control over the ensemble and the other contributing configurations. The fixed-ratio limit is consistent with Footnote 23.

### 2.9 "With the boundary conditions held fixed, we show in Section 5.4 that a state prepared on a connected slice can also be represented by an entangled superposition on two disconnected spatial components, realizing the algebraic criterion for ER = EPR derived by [35]." (Section 1, p. 4)

**The paper claims** that `(5.73)` removes non-factorizing spatial topology sectors.

**What this would need.** The paper glues both boundaries in (5.71). Section 1.4 asks whether this pairing measures the entire connected norm. Parseval then yields (5.73).

### 2.10 "We end by deriving the semiclassical Einstein equations to one loop as the low energy limit of this theory." (Abstract, p. 1)

**The paper shows** classical stationarity `(6.4)` at $\hbar\to 0$ (assuming sharp coherent states in $\mathcal{H}_{\mathscr{D}}$ and `(4.2d)` shift invariance) and the second-variation identity `(6.12)`–`(6.13)`.

**What this would need.** Appendix D.2 specifies local subtraction. Section 1.7 asks how to fix the remaining finite local terms for the coincident tensor and obtain the conserved source in (6.13).

---

## 3. Dependencies, scope conditions, and unresolved steps

The first two rows give the classical domain of the construction. The remaining rows identify where the paper supplies an input or an argument and what further question arises in applying it.

| Structure or condition | Source location | Question for the application | What the paper gives |
|---|---|---|---|
| Invertible tetrad & single Plebański branch | `(3.4)`, p. 12 | Declared classical scope, or dynamically constrained across signature/orientation branches at quantum level | Declared classical solution branch of $\mathfrak{S} = 0$ (`(3.4)`) with invertible tetrad |
| Caustic-free cap domain $\mathscr{B}_\epsilon$ & diamond cover | `(3.18)`, `(3.31)`, pp. 14–17 | Compatible quantum refinement/transport maps across covers or a cover-independent construction | Classical convex normal covers `(3.31)` matched up to local Lorentz gauge |
| Nonlinear gravitational observable algebra | (4.2d)–(4.2e) | Nonzero quotient and faithful incoming embedding for these deformations | Shift and causal-factorization relations and a supremum seminorm |
| Fiducial Gaussian centers $(q_j^0, p_j^0)$ and widths $\Delta q_j$ | `(4.7)`, p. 27 | Shown unitarily equivalent or physically selected | Positive widths $\Delta q_j > 0$ fixing Gaussian moments at finite $G_N$ |
| Pure state extension $\omega$ from incoming Weyl $C^*$-subalgebra to $\mathcal{A}$ | `(4.16)`, p. 29 | Compatible with `(4.2d)` with observable dependence on $\omega$ tracked | Hahn–Banach / `[60]` existence step from the incoming $C^*$-subalgebra (whose weak closure is $\mathcal{B}(\mathcal{K}_{\mathscr{A}})$); equivalence deferred (fn. 20) |
| Unitary cap evolution $U_{\mathscr{M}} = S_{I_0}(V_{\mathscr{M}})$ | `(4.18)`, p. 29 | Shown well-defined and unitary for nonlinear $H_c$ | Asserted assuming $I_0 + V_{\mathscr{M}}$ shares reduced phase space and constraints |
| Limiting clock form | (4.27), (C.11)–(C.16d) | Gaussian support after angular and radial regulator removal | Monotone limit on the closure of the form domain and a finite-mode Wigner estimate |
| Area-scaled affine shift $1/(s\omega_1) \propto G_N$ in one angular channel | `(4.32)`, p. 33, fn. 17 | Derived dynamically from multi-channel gravitational backreaction | Prescribed externally in one angular channel `(4.32)` |
| Noncommuting tail heuristic for `1 - <Omega_A\|Psi_L>` | `(5.16)`, p. 37, fn. 18 | Uniform operator bound on noncommuting $\widehat{\varrho}_S$, $\hat{\mathfrak{a}}$, and $\widehat{\Xi}_y(v)$ | Classical Wigner integral bound `(C.16c)` explicitly flagged as a heuristic (fn. 18) |
| Projected data at a boosted cut | (5.38) | Does gluing preserve the projected boundary conditions and corner terms? | Diffeomorphism invariance and a cycle comparison |
| Angular concentration | (D.40), (D.50)–(D.55) | What quantum spectral estimate follows from this independent check? | One-loop occupation bound and nonlinear classical bounds on localized deformations |
| Unconditional net convergence on disjoint $\mathrm{AdS} \sqcup \mathscr{D}$ | `(5.44)`, p. 44 | Independently justified closed-gluing convergence principle or direct AdS trace-class proof | Asserted for arbitrary finite subsets $F$, which has the exact scalar strength of `(5.45)` $Z_\beta < \infty$ |
| Marginality $\Theta_{(\ell)}|_S = 0$ in `Tr(C_b^\dagger C_b)` | `(5.51)`, `(5.66)`, pp. 45, 48 | Operator projector on $\mathcal{H}_{\mathscr{D}}$ or saddle-dominance bound | Classical condition on the Schwarzschild saddle in `(5.66)` |
| Single-boundary trace pairing | (5.71)–(5.73) | Is the overlap map isometric on all allowed connected fillings? | Double boundary insertion, then Parseval |
| Renormalized coincident graviton tensor | (6.13)–(6.15), Appendix D.2 | Which finite terms yield a conserved tensor? | On-shell tangent covariance and local vacuum subtraction |

---

## 4. The mathematics, in plain terms

Each subsection isolates one mathematical module of the paper, states what holds in our checks, identifies where an assumption or obstruction enters, and specifies the **Repair (and price)**.

### 4.1 The JT gravity prologue (Section 2, pp. 5–11)

**The paper shows** in `(2.1)`–`(2.15)` a clean two-dimensional control case. Using global $\mathrm{AdS}_2$ coordinates $(\tau, \sigma)$ and caps at $\lambda_c = \epsilon w/2$, the normalized affine clock reading is
$$u_*(w) = L_{\mathrm{AdS}}\frac{\sinh[w/(2L_{\mathrm{AdS}})] - \sinh(\epsilon w/(2L_{\mathrm{AdS}}))}{\cosh(\epsilon w/(2L_{\mathrm{AdS}}))},$$
which increases strictly with width $w$ from $0$ (`u_* -> L_AdS sinh(w/(2L_AdS))` as $\epsilon \to 0$, checked in `checks.py`). Integrating the null constraint `(2.5)` shows that matter shock $\partial_u\varphi$ lowers $\Phi(S_R)$ at fixed $u_*$. Even with $\Phi(S_L), \Phi(S_R)$ and the matter state $|\xi\rangle$ fixed, the homogeneous dilaton mode $\Delta\Phi = c\sin\tau/\cos\sigma$ in `(2.9b)` vanishes at both corners and leaves $p_{u_*}$ unbounded, so the phase-modulated states $\Psi_n(u_*) = h(u_*) e^{2\pi i n F(u_*)}|\xi\rangle$ in `(2.14a)` are orthonormal, separated by the Weyl dilation $\mathcal{Q}(u_* p_{u_*})$ in `(2.15)`, and enter `Tr(W) = N e^{-2\pi(\mathscr{K}_L+\mathscr{K}_R)/\hbar} -> infinity` in `(2.17b)`.

**Repair (and price):** None required for Section 2 as a 2D contrast model; its role is to motivate why 4D requires shear-clock coupling.

### 4.2 Classical 4D null-cone phase space and Raychaudhuri clock (Section 3 & Appendices A–B, pp. 11–24, 54–64)

**The paper shows** how Plebański constrained BF theory `(3.2)`–`(3.5)` reduces to Einstein's equations on the invertible branch `(3.4)` and how the boundary action `(3.15a)`–`(3.15b)` cancels normal variations of the spin connection `(3.9)`. Along an expanding null cone with $v = \varrho/\varrho_S \in [\epsilon, 1]$, the Raychaudhuri equation `(3.25f)` integrates explicitly to `(3.26b)`–`(3.27)`:
$$u_*(y) = p_{\epsilon,y}[u(1,y) - u(\epsilon,y)] = \varrho_S(y)\int_\epsilon^1 e^{\Xi_y(v)}\,dv, \qquad \Xi_y(v) = \frac{1}{8}\int_\epsilon^v s\,(\partial_s\bar{q})^{AB}\partial_s\bar{q}_{AB}\,ds.$$
SymPy check (`plebanski_and_raychaudhuri_clock` in `checks.py`) confirms that $\varrho'(u) = p_{\epsilon,y} e^{-\Xi_y(\varrho/\varrho_S)}$ satisfies `(3.25f)` identically and that $u_*(y)$ is invariant under positive rescaling of $u$. Appendix A.2–A.3 computes the reduced symplectic form `(3.42b)` and `(A.14)`, `(A.39)` on caustic-free truncated null cones $\mathscr{B}_\epsilon$.

**What is missing:** Working on an invertible tetrad branch and smooth caustic-free truncated cones `(3.18)` is a clean classical domain choice. When caustics form (`Fig. 8`, `Fig. 10`), the paper glues overlapping classical diamonds `(3.30)`–`(3.31)`, leaving open how compatible quantum transport/refinement maps or a cover-independent quantum construction glue representations across covers.

**Repair (and price):** Explicitly scope Section 3's reduced phase space to the fixed-cover classical symplectic sector `(3.19)` and state quantum compatibility under cover refinement/transport at finite $\hbar$ as an open quantization obligation.

### 4.3 Observable algebra and pure state extension (Sections 4.1–4.2, pp. 24–29)

**The paper shows** that the incoming algebra on $\mathcal K_{\mathscr A}$ has weak closure $\mathcal B(\mathcal K_{\mathscr A})$, including the rank-one operators $|u\rangle\langle v|$ of Appendix C.3.

Buchholz and Fredenhagen construct their dynamical algebra for scalar-field functionals on fixed Minkowski spacetime. Applying that construction to gravitational deformations involves the constrained action in (4.2d)–(4.2e). Does the quotient by the kernel of its supremum seminorm remain nonzero and faithfully contain the incoming algebra? [Buchholz and Fredenhagen](https://arxiv.org/abs/1902.06062)
On that embedding the paper chooses a pure extension and constructs its irreducible GNS representation in (4.16)–(4.18). Footnote 20 leaves the unitary equivalence of different choices open.

**Analytic question.** In the chosen representation, which continuity and domain results justify the later unbounded operators? Counting states below a clock bound is a separate spectral question.

### 4.4 The $\mathrm{Li}_2(e^{-2i/s})$ pair amplitude in one angular channel (Section 4.4, pp. 31–34)

**The paper shows** in `(4.29)`–`(4.31)` that inserting an orthonormal basis between unitary evolution operators on $\mathcal{H}_\omega$ converges absolutely by Cauchy–Schwarz (which applies to already constructed Hilbert vectors and unitaries and does not establish closed thermal trace finiteness $\mathrm{Tr}(C^\dagger C) < \infty$). In `(4.32)`–`(4.33)`, within one angular channel summing all radial modes $k \ge 1$ with $(\Delta q_k)^2 = \frac{1}{2sk}$ and $g = 1/s > 0$, the connected pair amplitude sums to
$$A(g) = \lim_{N\to\infty} A_N(g) = \lim_{N\to\infty} \frac{g^2}{2}\sum_{k=1}^N \frac{e^{-2ikg}}{k^2} = \frac{g^2}{2}\mathrm{Li}_2(e^{-2ig}) = \frac{\mathrm{Li}_2(e^{-2i/s})}{2s^2},$$
with explicit truncation bound $|A(g) - A_N(g)| \le \frac{g^2}{2}\sum_{k=N+1}^\infty \frac{1}{k^2} \le \frac{g^2}{2N}$. Its finite-$N$ cubic Taylor term $\frac{G_N^3}{3!}\frac{\partial^3}{\partial G_N^3}[\dots]\big|_{G_N=0} = -\frac{i}{s^3}\sum_{k=1}^N \frac{1}{k} = -\frac{i}{s^3}H_N$ in `(4.34)` uses standard Taylor notation (verified in exact rationals in `checks.py`), and the divergence of $-i H_N$ as $N \to \infty$ matches the exact small-$g$ expansion
$$A(g) = \frac{\pi^2 g^2}{12} - \frac{\pi g^3}{2} + i g^3[\log(2g) - 1] + O(g^4),$$
whose nonanalytic $i g^3 \log(2g)$ term prevents thrice-differentiability at $g = 0$.

**Scope of the example.** The observable in (4.33) selects one angular harmonic. Within that harmonic the radial sum is infinite. The affine shift of order $G_N$ in the second boundary unitary is prescribed in (4.32) and motivated in Footnote 17.

**Repair (and price):** State explicitly that `(4.33)`–`(4.34)` is a sound calculation in one angular channel with an externally prescribed $O(G_N)$ shift, illustrating how nonanalytic $g^3\log(2g)$ behavior obstructs termwise $G_N \to 0$ expansion without constituting a multi-channel 4D amplitude.

### 4.5 Support of the limiting clock and the independent focusing check

The focusing cutoff $\Xi_*$, the clock reading $\ell$, and the number of field modes play different roles in these limits.

**The paper shows** in `(4.21a)`–`(4.22)` that the unimodular metric $\bar{q}_{AB}(z^1, z^2)$ has $\det\bar{q} = 1$ and DeWitt metric $\mathrm{diag}(1, e^{2z^1})$, so
$$\widehat{\Xi}_y(v) = \frac{1}{4}\int_\epsilon^v s\left[(\partial_s \hat{z}^1)^\dagger \partial_s \hat{z}^1 + (\partial_s \hat{z}^2)^\dagger e^{2\hat{z}^1}\partial_s \hat{z}^2\right]ds$$
is formally nonnegative.

**What Appendix C constructs.** At positive fixed corner area the regulated closed forms increase with $\Xi_*$. Equations (C.11)–(C.14) give a positive self-adjoint clock $T$ on $M=\overline{\operatorname{Dom}Q}$. At fixed $L>0$ the regulated resolvents give $L(L+T)^{-1}P_M\psi$. The finite-reading spectral projections $P_\ell$ extend by zero on $M^\perp$. Consequently, for normalized incoming $\Omega_{\mathscr A}$,
$$\lim_{\ell\to\infty}\|P_\ell\Omega_{\mathscr A}\|^2=\|P_M\Omega_{\mathscr A}\|^2.$$
Positive overlap suffices for a nonzero projected Gaussian at some finite reading. The unit limit in (5.19) requires $\Omega_{\mathscr A}\in M$. Density throughout the original space is stronger. Appendix C also explains how estimates on displaced states would give density in the fixed-area Fock space.
**What remains to show.** The Wigner calculation in (C.15a)–(C.16d) uses finitely many canonical pairs. Footnote 18 labels the estimate for the noncommuting operators heuristic. Which estimate controls the Gaussian overlap as both angular and radial cutoffs are removed? A divergent first moment alone cannot decide support. For example, $Te_n=2^ne_n$ and $|\psi_n|^2=2^{-n}$ for $n\ge1$ give infinite mean and finite-reading mass tending to one.
**What focusing controls.** Appendix D.3 gives an independent one-loop occupation bound (D.40). It also addresses nonlinear classical localization. For profiles agreeing outside a patch of area $A_P$, with corner data fixed during the radiative deformations, (D.50)–(D.55) bound $\int_P D(y)^2\,dA$ and the enclosed radiative symplectic area. At fixed clock bound the estimates scale at most as $A_P[1+\log(A_*/A_P)]$, up to the stated constants, including $1/G_N$ for the symplectic area. Both bounds vanish as $A_P\to0$. Turning that suppression into a bound on quantum spectral rank would require another argument. Section 5.2 pursues its own cycle-gluing proof.

**Scope of the diagnostics.** For $P=\operatorname{diag}(1,0)$ and $Q=\tfrac12\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$, $PQ\ne QP$. These matrices illustrate a general issue in combining projections. The gravitational commutator has not been calculated here. For nonnegative $T$, $m$ orthonormal form-domain vectors each of expectation at most $E<\Lambda$ imply $\operatorname{rank}\mathbf1_{[0,\Lambda)}(T)\ge m(1-E/\Lambda)$. To establish infinite rank for the actual clock this way would require arbitrarily large such families at the same $E,\Lambda$. This review exhibits none.

### 4.6 Cycle-permutation finiteness and bounded-area trace equivalence (Section 5.2 & Appendix D.2, pp. 38–44, 70–73)

**The paper shows** an ingenious contradiction strategy:
- In `(5.29)` / `(D.19)`, a relative boost $\ell_R^a \mapsto e^\eta \ell_R^a$ scales the flat-space vacuum shear correlator across $S$ by $\frac{4e^\eta}{(1+e^\eta)^2} = 1 - \tanh^2(\eta/2)$, producing $\delta_\eta = \langle 0 | \Delta_\eta \widehat{\mathcal{O}} | 0 \rangle > 0$ (`(5.34)`).
- In `(D.35)`–`(D.36)`, suppressing $|\langle \Delta_\eta \widehat{\mathcal{O}}\rangle|$ below $\delta_\eta/2$ forces normal-ordered shear energy $\int g^2 \langle :\widehat{\sigma}_\perp^2: \rangle du \gtrsim c_f/d$, whereas the uncut smooth background preparation $C_b$ has $O(c_f B/b^2)$.
- If $\dim\mathcal{H}_{\mathscr{D}} = \infty$, partitioning $[0, s_*]$ into narrow intervals finds an infinite-dimensional interval $I$; grouping states into cycles of length $r$ with at most 1 outside state gives variance $\le (\Delta s)^2 + \frac{s_*^2}{r e^{-s_*} m_{b,\mathscr{D}}}$ (`(D.25)`), forcing $|\langle \Delta_\eta \widehat{\mathcal{O}}\rangle_P| \le \delta_\eta/2$ and `Z_P[X] <= 0 < Z[X]` (`(5.38)`).

**Strength of a closed trace.** On $0\le s\le s_*I$ with $C_{\mathscr D}^\dagger C_{\mathscr D}=e^{-s}$, any rank-$N$ projection $P$ satisfies
$$Ne^{-s_*}\le\operatorname{Tr}(Pe^{-s}P)\le N.$$
Thus $\operatorname{Tr}(e^{-s})<\infty$ is equivalent to finite dimension on this sector. An independent closed-gluing argument could establish that fact. Ordinary composition already works for the identity on $\ell^2$ for every pair of fixed vectors, although $\operatorname{Tr} I=\infty$.

**Question about (5.38).** When the cut is closed after a relative boost, do the projected boundary data and corner contributions give the same gluing? The sign argument also needs a nonzero projected sector, convergence of the closed cycle amplitude and a remainder below the boost margin in (D.36).

### 4.7 Disjoint AdS boundary trace and ground-state spectral calculus (Section 5.2, pp. 44–45)

**The paper claims** in `(5.44)`–`(5.46)` that because $\dim \mathcal{H}_{\mathscr{D}} < \infty$, closing a thermal AdS cylinder *disjoint* from $\mathscr{D}$ with the zero-mean insertion $\mathbf{1}_I(\widehat{\mathscr{A}}) - p\hat{1}$ on $\mathscr{D}$ establishes $Z_\beta = \mathrm{Tr}(e^{-\beta(\hat{H}-E_0)}) < \infty$.

Let $w_i\ge0$ be the AdS thermal weights, let $v_a\ge0$ be the normalized diamond weights, and set $p=\sum_{a\in I}v_a$ with $0<p<1$. For $c_a=v_a(\mathbf1_I(a)-p)$, a complete row vanishes because $\sum_a c_a=0$. Summing the absolute values gives
$$\sum_{i,a}|w_i c_a|=2p(1-p)\sum_i w_i=2p(1-p)Z_\beta.$$
For scalar series, convergence of the net over arbitrary finite subsets is equivalent to absolute summability. Thus on these terms unconditional convergence has exactly the strength of $Z_\beta<\infty$.

The paper itself makes the crucial observation on p. 44 that unused negative entries can be appended. Take $w_i=1$ and $v=(1/2,1/2)$ with $p=1/2$. Starting from any finite set, complete its rows of $(+1/4,-1/4)$ to obtain zero. Append one negative entry from each of $N$ fresh rows to obtain $-N/4$. The contradiction with a well-defined closed sum is valid **if** that sum must converge over arbitrary finite subsets. What principle gives that requirement? Completing rows and applying Cauchy–Schwarz to fixed external vectors in (4.30) leave it open.

*Note on p. 45 minimal projections (withdrawn objection `W7`):* Page 45 defines the boundary von Neumann algebra $\mathcal{M}_\partial$ to contain bounded functions of the Hamiltonian $\hat{H}$. Consequently, *once* `(5.45)` supplies a finite-multiplicity ground state, its ground-state projector $Q_0 = \mathbf{1}_{\{E_0\}}(\hat{H})$ belongs to $\mathcal{M}_\partial$ automatically by bounded Borel spectral calculus without needing `[17]`, and the rank-one sandwich $O_i P_0 O_j^\dagger = |v_i\rangle\langle v_j|$ in `(5.47)`–`(5.48)` holds algebraically (`given_rank_one_projector_sandwich`).

**Repair (and price):** Either supply an independent closed-gluing convergence principle for `(5.44)` or state $Z_\beta < \infty$ in `(5.45)` as an explicit AdS boundary hypothesis, after which $Q_0 \in \mathcal{M}_\partial$ and `(5.47)`–`(5.48)` follow cleanly on the cyclic sector.

### 4.8 Schwarzschild entropy, `q = 257/302`, and Sen's `106/45` (Section 5.3, pp. 45–49)

**The paper shows** exact algebraic consistency (`proofs.lean` `sen_log_coefficient_and_fn23_consistency`):
- Gauss equation `(5.67b)` holds identically on both Schwarzschild ($R[q] = 2/r_h^2$, $2K^{ab}K^{(n)}_{ab}=0$, $-2 R_{abcd}\ell^a n^b \ell^c n^d = 2/r_h^2$) and flat-space spheres ($R_{abcd}=0$, $2K^{ab}K^{(n)}_{ab} = -2/r^2 = R[q] + 2\Theta_{(\ell)}\Theta_{(n)}$).
- `(5.67c)` gives $\frac{53}{45(4\pi)^2} \cdot (8\pi)^2 \cdot \frac{1}{2} = \frac{106}{45}$.
- `(5.68)` shifts the exponent by $+1/2$ from `(5.66)`'s measure `ds_b / sqrt(4 pi s_b)` to $\alpha = \frac{257}{90}$, solving $\frac{q}{1-q} = 2\alpha = \frac{257}{45} \implies q = \frac{257}{302}$.
- `(5.69)` converts area to fixed mass $M$: $\frac{q}{2(1-q)} - \frac{1}{2} = \frac{106}{45}$.
- Footnote 23 (`(5.61)`) gives the asymptotic one-loop saddle relation $q = \frac{2x^2}{1+x^2}$ and $\frac{q}{2(1-q)} = \frac{x^2}{1-x^2}$; at $x^2 = \frac{257}{347}$, this evaluates in exact rationals to $q = \frac{257}{302}$ and respects $q^2 < x^2 < q$ (`(5.54b)`–`(5.54c)`).

**A consistency example.** Let $t=s/s_*$ have cumulative distribution $t^\alpha$ on $[0,1]$ with $\alpha=257/90$. Its moments are $\mathbb E[t]=\alpha/(\alpha+1)=257/347$ and $\mathbb E[\sqrt t]=\alpha/(\alpha+1/2)=257/302$. This realizes both limiting numbers within the retained asymptotics. It is an example distribution, without a claim to have derived the gravitational measure.

**Question about the trace.** How does the clock-projected ensemble implement marginality and control configurations away from the saddle? Holding the ratio fixed along the scaling family is consistent with its value at that saddle.

### 4.9 Two-boundary pairing and analytic horizon residue (Section 5.4, pp. 49–51)

**The paper shows** analytically by contour residue summation ($\sum_{n=1}^\infty (-1)^{n-1} n e^{-na} = \frac{1}{4\cosh^2(a/2)}$) that for the entangled quadrupole state `(5.75)`, the horizon integral `(5.76)` equals $-\frac{c_\perp}{(u_L + u_R)^2}$ (cross-checked to $10^{-15}$ by quadrature in `checks.py`), and Gaussian Wick contractions give `(5.77b)` $\frac{2 c_\perp^2}{(u_L + u_R)^4}$.

In (5.71) the paper glues connected fillings to time-reflected fillings and sums the overlaps over the two boundary bases. Does this map preserve the full norm for every allowed connected filling? If it does, (5.73) follows by Parseval.

The exact Gram check in Section 1.4 tests the span of the supplied preparations. A positive residual on an incomplete product sample can occur even in a factorized space. The example supplies no gravitational filling with a residual outside the full product sector.

### 4.10 Semiclassical limit and one-loop backreaction (Section 6 & Appendix D.1–D.2, pp. 51–54, 68–71)

**The paper shows** `(6.4)` in the $\hbar \to 0$ stationary-phase limit (given sharp coherent states and `(4.2d)`), on-shell tangent variations $E^{(1)}[\delta_I g] = 0$ and the second-variation identity `(6.12)` + contracted Bianchi conservation `(6.15)`, and explicit local vacuum singularity subtraction before coincidence in Appendix D.2 (p. 71, before `(D.21)`, cross-referencing `(6.14)`).

**Coincidence limit.** Section 6 pairs on-shell tangent solutions with the incoming covariance. Appendix D.2 specifies a local vacuum subtraction. For (6.13), which finite local curvature terms remain, and how does the resulting coincident graviton tensor satisfy the Ward identity?

An equivalent construction on the reduced phase space would also answer this question. The finite matrix tests in Section 1.7 concern an optional further spacetime filter.

---

## 5. Put back together: what the paper establishes

Stated so that each result stays within its checked mathematical support:

1. **A complete classical characteristic-data & edge-mode kinematics on truncated null cones (Section 3, Appendices A–B).** On smooth caustic-free truncated null cones $\mathscr{B}_\epsilon$ in an invertible tetrad branch, Plebański constrained BF theory reduces to Einstein gravity, boundary terms cancel normal spin-connection variations, and the Raychaudhuri equation integrates explicitly to the rescaling-invariant clock $u_*(y)$ in `(3.27)`.
2. **A clean JT gravity counterexample to purely geometric clock bounds (Section 2).** In 2D JT gravity with a massless scalar, fixed corner dilatons and a bounded clock reading $\ell(\mathscr{D})$ admit infinitely many orthogonal states `(2.14a)` and a type $\mathrm{I}_\infty$ algebra.
3. **A conditional `C*`/GNS framework and fixed-area Fock space (Sections 4.1–4.2, Appendix C.3).** At fixed corner area $\mathscr{A}$, Gaussian excitations form a bosonic Fock space $\mathcal{K}_{\mathscr{A}}$ whose incoming Weyl $C^*$-subalgebra has weak closure $\mathcal{B}(\mathcal{K}_{\mathscr{A}})$, extending (given a unitary representation of `(4.2d)`–`(4.2e)` and a choice of pure extension $\omega$) to an irreducible representation with weak closure $\mathcal{B}(\mathcal{H}_\omega)$.
4. **An exact $\mathrm{Li}_2$ pair amplitude in one angular channel (Section 4.4).** Summing all radial modes $k \ge 1$ in one angular channel with variance $1/(2sk)$ and an external $1/(s\omega_1)$ shift converges with tail $\le g^2/(2N)$ to $\mathrm{Li}_2(e^{-2i/s})/(2s^2)$, whose nonanalytic $i g^3\log(2g)$ small-$g$ term explains the $-i H_N$ cubic Taylor divergence in `(4.34)`.
5. **Schwarzschild one-loop entropy (Section 5.3).** The corner term of the determinant ratio, the area measure and the fixed-mass conversion give Sen’s coefficient $106/45$. Footnote 23 fixes the limiting ratio consistently. Applying the coefficient to the full projected trace requires saddle control.
6. **An analytic two-sided horizon residue integral and conditional axiomatic bridge (Section 5.4, Appendix E).** Contour residue summation on `(5.75)` yields the exact $-c_\perp/(u_L+u_R)^2$ horizon correlator `(5.76)` (and Gaussian Wick factor $2$ in `(5.77b)`), ground-state membership $Q_0 \in \mathcal{M}_\partial$ holds by spectral calculus once a finite-multiplicity ground state is given, and Appendix E.2 connects Lorentzian Axioms 1–5 to Euclidean cylinder axioms `[36]` whenever Axioms 1–5 hold.

The following questions would sharpen the stronger claims.

- Justify the gravitational quotient and faithful incoming embedding, and specify the domains used in the chosen GNS representation.
- Establish the Gaussian’s overlap with the support of the Appendix C clock under field regulator removal. For (5.19), show that this overlap has unit norm.
- Determine what spectral consequences follow from Appendix D.3’s independent concentration bounds.
- Justify gluing of projected boundary data under a relative boost, convergence of the closed cycles and the saddle estimate in (5.38).
- Supply an independent closed-gluing convergence principle or direct AdS dynamics proof for $Z_\beta < \infty$ in `(5.45)` rather than inferring it from `(5.44)` on $\mathrm{AdS} \sqcup \mathscr{D}$.
- Show how (5.71) accounts for the full norms of all allowed connected fillings.
- Specify the renormalized coincident graviton tensor and the finite terms compatible with the Ward/Bianchi identity.

---

## 6. For anyone who wants to push back

Each item below is a concrete statement anchored to a specific equation or page of `paper.pdf`. For each open question, a specific passage giving the estimate or construction would let a reader reassess the conclusion.

1. **Clock support, Appendix C.2.** Infinite Gaussian expectation of the shear, even if established, would leave open the overlap with $M=\overline{\operatorname{Dom}Q}$. Section 4.5 gives the exact spectral limit.
2. **Appendix C.2, pp. 66–67:** Equations `(C.15a)`–`(C.16d)` establish convergence only `"For the finite set L of reduced canonical pairs"`, and pointwise regulator decay (such as $f_N(L) = N/(L+N) \to 0$ at fixed $N$ with $\sup_N f_N(L) = 1$) does not establish a uniform `(L, K)` cutoff-removed limit for `(4.27)`.
3. **Equation `(5.16)` and Footnote 18, p. 37:** Footnote 18 explicitly notes that estimating `(5.7)` from `(C.16c)` is `"a heuristic for the noncommuting operators in (4.26)"`, so `(5.19)` lacks a uniform operator bound at finite $G_N$ and $\hbar$.
4. **Appendix D.3.** Can the independent one-loop occupation estimate and nonlinear classical bound (D.55) be lifted to a spectral bound for the actual projected states? The finite diagnostics in Section 4.5 specify the terms of a rank test.
5. **Algebra and states, Section 4.2.** Given the gravitational algebra and incoming embedding, (4.16)–(4.18) yield an irreducible GNS representation for the chosen pure extension. Footnote 20 leaves equivalence across extensions open.
6. **Pair amplitude, (4.32)–(4.34).** All radial modes enter the chosen angular harmonic. The source shift is prescribed in Footnote 17.
7. **Diamond trace, Section 5.2.** The compression estimate in Section 4.6 makes finite closed trace equivalent to finite dimension on the bounded-area sector. Which gluing argument establishes this for the projected boundary data?
8. **Equations `(5.44)`–`(5.46)`, p. 44:** On $\mathrm{AdS} \sqcup \mathscr{D}$, exact finite algebra gives $\sum_{i,a}|w_i c_a| = 2p(1-p)Z_\beta$ (`proofs.lean` `disjoint_product_l1_sum_factorizes`, `disjoint_cut_paired_zero_vs_neg_subset`, `nat_prefix_sum_unbounded_iff_neg_mul_unbounded_below`), so by standard scalar series analysis unconditional arbitrary-subset convergence in `(5.44)` has the exact strength of $Z_\beta < \infty$ unless an independent closed-gluing principle supplies it.
9. **Equations `(5.51)` and `(5.66)`, pp. 45, 48:** Marginality $\Theta_{(\ell)}|_S = 0$ is imposed as a classical condition on the Schwarzschild saddle in `(5.66)`, not as an operator projector inside $P_{\mathscr{D}}$ (`(5.2)`) on $\mathcal{H}_{\mathscr{D}}$.
10. **Footnote 23.** The large-area scaling family can hold the ratio fixed at the value compatible with $q=257/302$, namely $x^2=257/347$.
11. **One-loop logarithm, (5.67c).** Smooth bulk and cap terms cancel in the determinant ratio. How does the saddle calculation control the full trace?
12. **Pairing, (5.71)–(5.73).** Does gluing to a reflected connected filling yield the entire norm from its product-boundary overlaps? The sampled Gram test cannot answer that for all gravitational fillings.
13. **Backreaction, (6.13)–(6.15).** Which finite local terms in the renormalized coincident tensor preserve the Ward/Bianchi identity after Appendix D.2’s subtraction?
14. **Appendix E.3.** The application of Axiom 5 inherits (5.39c) and (5.45), together with the closure identification in (E.15a). Its force depends on those earlier arguments.
15. **Equation `(D.45a)`–`(D.46c)` and p. 75:** The flat-space bound $Q_* \lesssim_\epsilon 1 + [\ell(\mathscr{D})/\varrho_S - (1-\epsilon)]^{1/3}$ leaves the $s Q_*$ scaling sensitive to how $\ell(\mathscr{D})/\varrho_S$ behaves as $\varrho_S \to 0$ when $\mathscr{D}$ is not spherically symmetric, and `Q[h]` is not part of `(5.2)`.
16. **PDF Page 12 & Page 48 provenance:** In `paper.pdf`, p. 12 contains clipped TikZ labels in Figures 7–8 that `pypdf` extracts as ghost text (avoided by PyMuPDF), and p. 48 interleaves `(5.60)`–`(5.61)` (Footnote 23) and `(5.63)`–`(5.64)` (Footnote 24) inside the main equation sequence `(5.59), (5.62), (5.65)`.

A passage establishing closed-cut convergence for arbitrary finite subsets would answer the main criticism directly. The exact calculations and the clock construction on its support stand independently of that question.
