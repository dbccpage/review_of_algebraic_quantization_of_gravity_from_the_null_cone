# How much of the null-cone calculation has been reproduced?

The Rust program reproduces selected calculations in our review of Chandrasekaran's arXiv v1. The Python parity result answers a narrow question. Both programs can start from the same expression, omit the same physical step and agree to machine precision.

## Coverage of the manuscript

The 83-page transcription contains **530 distinct standalone equation labels** across §§2–6 and Appendices A–E. Another 22 labels occur in prose as references to equation families such as (3.26). The historical inventory counted both, giving 552. We matched every standalone label to the same PDF page in a second extraction with Poppler. Counts measure labeled displays. They do not weight their difficulty or count unnumbered arguments.

| Evidence in Rust | Display labels | What the entry means |
|---|---:|---|
| Calculated component | 73 | An identity, coefficient, matrix element or specialization of the display has an identified calculation. |
| Finite diagnostic | 20 | A finite example tests a condition or a proposed inference associated with the display. |
| Source locator alone | 3 | The replay locates the source passage. |
| No mapped Rust calculation | 434 | The paper or the written review supplies the argument. This audit found no Rust replay of the displayed operation. |

The equation index gives the PDF page, exact source-unit ID, Rust row or test, and the scope of that evidence. The nine phrase checks in the optional source command can overlap the numerical and diagnostic categories. [Equation index](equations.csv) · [Pinned paper](../notes/paper.pdf) · [Complete dissection](../notes/dissection.md)

## Reproductions from physical inputs

The v0.2 library evolves an axisymmetric null surface, builds the ordered finite quantum clock and its transverse focusing modes, contracts the spin-2 and ghost heat traces on Schwarzschild, and solves both reflecting free graviton channels on global AdS₄. It also computes the separated metric covariance and quadratic Ricci source of an explicit Gaussian plane-wave family. At fixed input energy and cap, angular and radial refinements can be varied separately. The measurements show the rank of an area sector changing when the occupation cutoff increases. [Methods, assumptions and commands](../replay/NATIVE_CALCULATIONS.md) · [Default and refinement outputs](../replay/verification/native-results.json)

## Review controls from the earlier edition

| Paper calculation | Independent test and observed result | Limit |
|---|---|---|
| Classical clock, (3.25f)–(3.27), pp. 15–16 | The original rescaling row cancels a scale between two factors. We prescribed the conformal metric diag(exp(av), exp(−av)) on one expanding generator and obtained Ξ = a²(v²−ε²)/8. A quadrature for the proposed clock set the endpoint time for an independent fourth-order integration of the affine Raychaudhuri equation. The evolution recovered the corner radius and slope to relative scale 2×10⁻¹² for three shear parameters and three initial slopes. Reversing focusing overshot the radius on every nonzero-shear case. | A caustic-free generator on a capped cone. Matching two cones, solving the transverse constraints and reducing the symplectic form remain separate operations. |
| Graviton pair, (4.32)–(4.34), pp. 33–34 | We applied the quadratic insertion to a three-mode oscillator vacuum, rotated the occupation states and subtracted the disconnected part. The connected matrix element reproduced both phase and normalization of the radial sum. An occupation cutoff of one destroys the pair. An independent Fourier polynomial and log-sine integral checked both parts of the infinite-mode dilogarithm at six couplings through g=0.5. At g=10⁻⁶ the old absolute series-tail rule missed the test's relative imaginary-part target; scaling the remainder to its leading term fixed it. | One selected polarization and angular harmonic. The paper prescribes the Gaussian variances and relative phase. This test does not derive the interacting gravitational dynamics. |
| Thermal quadrupole, (5.75)–(5.77), p. 51 | A normalized finite Schmidt sum for ⟨aL aR⟩ converged to 1/(2 sinh(bω)) at three temperatures. The fixed-grid quadrature also recovered the signed two-point kernel over both orderings of the arms through absolute log-ratio 12 and under common rescaling. | One quadrupole and the paper's smearing and near-horizon scale assumptions. Extreme arm ratios expose cancellation in binary64. |
| AdS disjoint cut, (5.44)–(5.46), p. 44 | In two spectra with energies j and degeneracy 2ʲ, complete rows cancel exactly. With exp(−β)=1/4 the truncated trace is 1−2⁻ᴺ. With exp(−β)=1/2 it is N. For diamond probabilities (1/4,3/4), the absolute mass equals 3 Zₙ/8 in both cases. The negative entries alone sum to −3 Zₙ/16. These are direct integer calculations through N=16 and geometric sums for general N. | Finite energy windows and row cancellation admit both answers. Establishing convergence on the gravitational joint cut requires independent control of arbitrary finite subsets. The example leaves that physical question open. |
| Two-boundary factorization, (5.70)–(5.73), p. 50 | A generated singular, nonorthogonal product basis with two held-out vectors gave residual diag(0,4). A separate Hermitian example with w=iv has complex Gram rank one. Dropping the imaginary entries gives real rank two. | The current Gram CLI accepts real rational pairings. Feeding it only the real parts of complex boundary overlaps can create a spurious independent direction. Neither example supplies an independently evaluated gravitational double. |
| Backreaction, (6.11)–(6.14), pp. 53–54 | The initial replay used the scalar polynomial g+g². We evaluated all Ricci components from the four-dimensional metric ds²=−2du dv+a²dx²+b²dy², using the connection and its derivative. With a=1+εu² and b=1−εu² the coefficient of ε² in Rᵤᵤ is 4u². Adding ε²u⁴/3 to b cancels it; doubling that correction reverses its sign. The tests check the tensor at three points and two perturbation sizes. | A local classical plane-wave family at Λ=0. The quantum two-point tensor, gauge constraints, coincident-point subtraction, finite renormalization and covariant conservation of the resulting source remain uncomputed here. |

### A failure that passed the former tolerance

For (5.76) we chose uL uR = 1 and divided out c⊥. The closed value is −1/(uL+uR)². The following values came from the Rust Simpson routine with 4,096 panels, compared with 2,048 panels. The extreme separations are numerical stress inputs. A physical use must also check the affine scales against the Planck length and horizon radius.

| log(uL/uR) | Computed | Closed | Difference between meshes | Relative error |
|---:|---:|---:|---:|---:|
| 16 | −1.125351494×10⁻⁷ | −1.125351494×10⁻⁷ | 1.09×10⁻¹⁷ | 3.93×10⁻¹¹ |
| 30 | −9.358191667×10⁻¹⁴ | −9.357622969×10⁻¹⁴ | 1.90×10⁻¹⁸ | 6.08×10⁻⁵ |
| 48 | +6.324512673×10⁻¹⁹ | −1.425164083×10⁻²¹ | 5.69×10⁻¹⁸ | 4.45×10² |

The earlier absolute acceptance rule would accept all three, including the wrong sign. The revised rule requires the expected sign, relative agreement with the closed expression, and relative agreement between grids. It rejects the last two here. The new residue expansion recovers −1.4251640827409352×10⁻²¹ at log-ratio 48. The old fixed-grid routine remains a test of when the quadrature loses the signal. [Implementation](../replay/src/amplitudes.rs)

## Where the physics remains open in this replay

- **Reduction and quantization.** Sections 3–4 and Appendices A–B derive the null-boundary and corner symplectic structure and a reduced Hamiltonian. We now have optical evolution and finite ordered quantum clocks. The nonlinear observable algebra, faithfulness of the incoming embedding and operator domains of the exponentiated clock require other arguments. The paper gives a chosen-state GNS construction at (4.16)–(4.18). [Review §§2.2–2.4 and 4](../notes/dissection.md)
- **Clock support and dimension.** Appendix C constructs a limit on its support. A bound on the actual regulated Gaussian and noncommuting clock that survives independent cutoff removal is needed for the intended state. We now count unrestricted bosonic occupations in a finite derived transverse spectrum. A uniform bound as both mode cutoffs are removed remains open. Finite compression inequalities alone cannot determine the diamond dimension. [Review for the author](../notes/review_for_the_authors.md)
- **Entropy and the AdS spectrum.** The local Schwarzschild curvature traces give 53/45 and the paper’s replica and ensemble prescriptions yield 106/45. The full determinant, its zero modes and boundary contributions remain open. For the thermal trace the open step is an independently justified closed-gluing convergence rule for the gravitational amplitudes. The spectral conclusion conditional on a finite trace is a different step. [Conditional reconstruction](../notes/paper_rewritten.md)
- **Formal scope.** For example, `disjoint_product_l1_sum_factorizes` factors a finite integer absolute sum, and `gram_example_schur_witness` concerns the displayed finite fixture. Both depend on `propext`. Across the 18 audited Lean declarations, three use no axioms, five use only `propext`, and ten use `propext` and `Quot.sound`. [Statements](../notes/proofs.lean) · [Kernel output](../replay/verification/lean-axioms.txt)

## Reproduce the audit

From the repository root, with Rust and the Python comparison dependencies installed, run the commands below. The mutation runner uses a temporary copy. It requires each baseline to pass and the named test to fail on the altered code. Nine changes exercise the pair phase, relative error, Ricci tensor, focusing sign, noncommuting operator factors, ghost multiplicity, reflecting boundary condition, transverse energy and two-boundary overlap.

```sh
python audit/coverage.py --check
cargo test --locked --manifest-path replay/Cargo.toml -- --nocapture
cargo run --quiet --locked --manifest-path replay/Cargo.toml > results.json
python replay/verification/compare.py results.json
python audit/mutations.py
```

The earlier edition passed 14 Rust tests, all 32 original Python assertions, all 41 Rust/Python result comparisons, and caught all three deliberate changes. The longer restored Python audit passed its six goals and 12 corruption controls, including its Lean kernel check. [Native values](../replay/verification/rust-results.json) · [Historical audit instructions](../editions/README.md)

The v0.2.1 standalone suite contains **30 Rust tests**, including 16 calculation tests. A separate Python comparison checks all 41 reference outputs. The measured outputs cover five characteristic grids, six input variations and the default coupled examples. [New calculation tests](../replay/tests/native_calculations.rs) · [Measurements](../replay/verification/native-results.json)

Reversing the sign of affine focusing passed the original integrated characteristic check. The new independent solution for each ray catches it. A second test distinguishes two positive operator orderings with identical spectra by comparing the full complex clock matrix. [Equations and controls](../replay/NATIVE_CALCULATIONS.md#testing-the-sign-and-operator-order)
