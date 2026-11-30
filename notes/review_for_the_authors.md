# Comments on "An algebraic quantization of gravity from the null cone"

**Paper.** Venkatesa Chandrasekaran, *An algebraic quantization of gravity from the null cone*, manuscript dated 23 November 2026; arXiv:2611.34924v1 [hep-th] submitted 25 November 2026 (83 pages; SHA-256 `d17caccbee57cfbee6fc2eeed2e5a53467c9401be979fd2952aa2bf92d5443af`).  
**Revised 29 November 2026.**

**From.** [reviewers]

Dear Dr. Chandrasekaran,

Thank you for making the proposal detailed enough to check individual steps against the equations. Our main question is what justifies convergence of the closed AdS sum in (5.44). We also have a question about the support of the limiting clock you construct in Appendix C.2.

## Summary of our reading

The manuscript contains:

1. a classical first-order edge-mode and Raychaudhuri-clock formulation on truncated intersecting null cones (Section 3, Appendices A–B), contrasted with a 2D JT gravity prologue (Section 2);
2. a `C*`/GNS algebraic framework with a fixed-area Fock space and a closed-form $\mathrm{Li}_2$ pair amplitude in one angular channel (Section 4, Appendix C);
3. a cycle-permutation argument for $\dim\mathcal{H}_{\mathscr{D}} < \infty$, an AdS boundary trace argument, a Schwarzschild logarithmic entropy calculation, and a two-boundary pairing argument (Section 5, Appendix D);
4. a coherent-state semiclassical and one-loop backreaction derivation (Section 6) and a Lorentzian-to-Euclidean axiomatic equivalence (Appendix E).

Our main findings are:

- The classical null-cone phase space on its declared invertible-tetrad caustic-free domain (Section 3), JT contrast calculation (Section 2), unimodular metric `(4.21a)–(4.22)`, one-channel `Li_2(e^{-2i/s})/(2s^2)` sum `(4.33)` and its cubic Taylor / `g^3 log(2g)` asymptotics `(4.34)`, Sen `106/45` and `257/302` arithmetic `(5.67c)–(5.69)`, ground-state projector membership $Q_0 \in \mathcal{M}_\partial$ on p. 45 by bounded Borel spectral calculus once a finite-multiplicity ground state exists, and the analytic residue evaluation of `(5.76)` all check out.
- The monotone form limit in (C.11)–(C.14) defines a clock on its support. Establishing unit overlap of the incoming Gaussian with that support as the field regulators are removed would justify (5.19).
- On the disjoint union $\mathrm{AdS} \sqcup \mathscr{D}$, unconditional arbitrary-subset convergence in `(5.44)` has the exact scalar strength of $Z_\beta < \infty$ in `(5.45)` unless an independent closed-gluing convergence principle is supplied.
- Gluing yields the proposed pairing (5.71). Does insertion on the two boundaries exhaust the full norm of every allowed connected preparation? Given that equality, (5.73) follows by Parseval.
- The covariance in Section 6 pairs on-shell tangent modes. We ask how Appendix D.2’s local subtraction extends to a conserved renormalized coincident tensor.

## A. Points that change or block a result

**A1. Which incoming states lie in the support of the limiting clock?**

For $M=\overline{\operatorname{Dom}Q}$, your monotone form construction extends finite-reading projections by zero on $M^\perp$. Hence $\lim_{\ell\to\infty}\|P_\ell\Omega_{\mathscr A}\|^2=\|P_M\Omega_{\mathscr A}\|^2$. Positive overlap gives a nonzero projection at some finite reading. Unit overlap gives (5.19). Even if a uniform positive mode floor were established, the angular count $(L+1)^2 - 4$ would concern an expectation value and could not settle support by itself.

Can the finite-mode Wigner estimate in (C.15a)–(C.16d) be extended to the noncommuting operators of Footnote 18 with sufficient control as the angular and radial regulators are removed?

**A2. What spectral conclusion follows from Appendix D.3’s independent focusing check?**

Equations (D.38)–(D.46c) give a one-loop occupation bound. Equations (D.50)–(D.55) also bound the integrated classical shear variation and radiative symplectic area on a shrinking patch with fixed corner data. A quantum bound on spectral rank would require a further step. The cycle-gluing proof in Section 5.2 proceeds separately.

Our matrix examples use two chosen projections and say nothing about the actual gravitational commutator. Conversely, to force infinite rank by the spectral Markov inequality one would need arbitrarily large orthonormal families in the actual clock form domain, all below the same expectation bound $E<\Lambda$. We have no such family.

**A3. Unconditional subset convergence on disjoint $\mathrm{AdS} \sqcup \mathscr{D}$ in `(5.44)–(5.45)` already has trace-class strength.**

On the disjoint union of the AdS thermal cylinder and $\mathscr{D}$, let $c_a = v_a[\mathbf{1}_I(\mathscr{A}_a) - p]$ with $\sum_a v_a = 1$ and $p = \sum_{a\in I} v_a \in (0, 1)$. Exact algebra gives $\sum_a c_a = 0$, $\sum_a |c_a| = 2p(1-p)$, and $\sum_{i,a}|w_i c_a| = 2p(1-p) Z_\beta$ (for $v=(1/2,1/2)$, $p=1/2$, $w_i=1$, paired rows sum to $0$ while negative-only subsets sum to $-N/4$). By the standard scalar equivalence between unconditional convergence over arbitrary finite subsets $F$ and absolute summability, asserting unconditional subset convergence in `(5.44)` presupposes $2p(1-p)Z_\beta < \infty$ unless an independently justified closed-gluing convergence principle supplies it. (Once `(5.45)` provides a finite-multiplicity ground state, $Q_0 \in \mathcal{M}_\partial$ on p. 45 follows directly by spectral calculus.)

*Repair.* Supply an independent closed-gluing convergence principle for `(5.44)`, or state $Z_\beta < \infty$ in `(5.45)` as an explicit AdS boundary hypothesis.

**A4. Does the gluing in (5.71) preserve every connected norm?**

Gluing each filling to a reflected filling yields the pairing in (5.71) by summing over the two boundary bases. If the overlap map is an isometry on the whole connected sector, (5.73) follows by Parseval. On a finite sample, a Schur residual measures only what lies outside the chosen product span. An incomplete product sample can give a positive residual even in a factorized Hilbert space.

What ensures that every allowed connected filling has its entire norm accounted for by the product-boundary overlaps?

**A5. How is the coincident graviton tensor renormalized?**

The tangents in (6.6)–(6.12) come from families of solutions and are on shell. Changing their covariance pairs those modes. Appendix D.2, p. 71, explicitly subtracts the local vacuum singularity before taking coincidence.

Could you specify the full prescription for (6.13), including the finite local terms and the Ward/Bianchi identity after subtraction, or give the corresponding construction on the reduced phase space?

## B. Points that limit scope

**B1. Gravitational algebra and GNS representation.** Given the incoming embedding, (4.16)–(4.18) choose a pure extension and construct its irreducible GNS representation. Can the scalar-field construction on fixed Minkowski spacetime be extended to the declared gravitational deformations with a nonzero quotient and a faithful embedding? Which continuity and domain properties hold for the later operators? Footnote 20 separately leaves equivalence across extensions open.

**B2. Bounded-area trace and relative boosts.** For a rank-$N$ projection $P$ on the sector $0\le s\le s_*I$, one has $Ne^{-s_*}\le\operatorname{Tr}(Pe^{-s}P)\le N$. Thus a finite closed trace here is equivalent to finite dimension. Fixed-vector Cauchy–Schwarz holds even for the identity on $\ell^2$, whose trace diverges. In using the boost ratio `4 e^eta / (1 + e^eta)^2` in (5.38), how are the projected boundary data identified across the boosted cut, and how are closed convergence and the saddle remainder controlled?

**B3. Marginal saddle and fixed ratio.** Footnote 23 gives $x^2=257/347$ ($x\approx 0.8606$) for $q=257/302$. Holding the ratio fixed along this scaling family is consistent. The exponent $\alpha=257/90$ gives the fixed-mass coefficient $106/45$. Equation (5.67c) concerns a one-loop logarithmic determinant ratio with smooth bulk and cap terms cancelling. How are boundary terms and configurations outside the marginal saddle controlled in the projected ensemble?

**B4. One-angular-channel scope and nonanalytic $g^3\log(2g)$ term in `(4.33)–(4.34)`.** Summing all radial modes $k \ge 1$ in one angular channel gives `Li_2(e^{-2i/s})/(2s^2)` with truncation error $\le g^2/(2N)$ ($g = 1/s$), whose small-$g$ expansion contains $i g^3[\log(2g)-1]$, explaining the finite-$N$ cubic Taylor divergence $-i H_N$ while relying on an external `1/(s omega_1)` shift (Footnote 17).

**B5. Appendix E.3.** The application of Axiom 5 uses the earlier finite-dimension and AdS trace results together with the closure identification (E.15a). Resolving the earlier gluing questions would clarify the scope of this application.

## C. Notation and presentation notes

| Where | As printed | Note / Should be |
|---|---|---|
| `(4.34)`, p. 34 | $\frac{G_N^3}{3!}\frac{\partial^3}{\partial G_N^3}[\dots]\big|_{G_N=0} = -\frac{i}{s^3}\sum \frac{1}{k}$ | Standard Taylor notation `g^3 A_N'''(0)/3!` (explained as $N\to\infty$ by $i g^3\log(2g)$ in $\frac{g^2}{2}\mathrm{Li}_2(e^{-2ig})$); note the one-angular-channel and external `1/(s omega_1)` scope (`B4`). |
| p. 47–48 vs `(5.61)` | `at fixed \ell(\mathscr{D})/r_h` (p. 48) | Clarify that on the asymptotic one-loop saddle `q = 257/302`, Footnote 23 gives `x^2 = 257/347` ($x \approx 0.8606$), linking `ell(D)/r_h` to `q`. |
| `(D.46c)` / p. 75 | $Q_* \lesssim_\epsilon 1 + [\ell(\mathscr{D})/\varrho_S - (1-\epsilon)]^{1/3}$ | State how ambient curvature and non-spherical cut bounds keep $s Q_*$ controlled as $\varrho_S \to 0$. |
| p. 48 | `(5.59)` $\to$ `(5.62)` $\to$ `(5.65)` | `(5.60)–(5.61)` appear in Footnote 23 and `(5.63)–(5.64)` in Footnote 24; helpful to cross-reference in main text. |
| p. 12, Figs. 7–8 | Clipped TikZ labels `(a) (b) (c)` in PDF | Re-export TikZ figures without hidden clipped text layers so `pypdf`-style extractors do not emit ghost labels. |

## D. Ordered roadmap to discharge open steps

1. Identify an estimate for the Gaussian’s support in Appendix C under removal of the field regulators. State separately what Appendix D.3 implies for quantum occupation.
2. Justify the gravitational algebra, incoming embedding and regularity needed in the chosen GNS representation.
3. Specify the matching of projected boundary data under a relative boost and establish convergence and the saddle margin for (5.38).
4. Supply an independent closed-gluing principle or direct AdS proof for $Z_\beta < \infty$ in `(5.45)`.
5. Separate classical saddle marginality `(5.66)` from operator marginality on $\mathcal{H}_{\mathscr{D}}$ and note the asymptotic saddle relation $x = \sqrt{257/347}$.
6. Check whether the double boundary insertion in (5.71) preserves the full connected norm. Give the renormalized coincident tensor and its conservation identity for (6.13).

## How to check this letter

- `py -3.12 checks.py` executes 27 scoped Python check suites covering `paper.pdf` / `paper.md` / `records/source_units.jsonl` custody, SymPy checks of `(2.4c)`, `(3.25f)–(3.27)`, `(4.21a)–(4.21c)`, `(4.33)–(4.34)`, `(5.29)`, `(5.67b)–(5.69)`, and `(5.76)–(5.77b)`, exact `Fraction` counterexamples and `scripts/gram_audit.py` Schur certificates, relational verification of `records/reference_ledger.yaml` against `source_units.jsonl`, receipt-gated `TypedClaim` staleness propagation, and `proofs.lean` / Rust DAG checks.
- `py -3.12 paper_rewritten_checks.py` runs 32 independent checks for the conditional reconstruction in `paper_rewritten.md`.
- `lean proofs.lean` checks 18 bounded finite-carrier theorems under Core Lean 4.33.0 (`#print axioms` standard axioms only).

With respect for a rich and detailed construction that states its equations explicitly enough to check,

[reviewers]
