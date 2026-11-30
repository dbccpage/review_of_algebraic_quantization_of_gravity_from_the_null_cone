# Null-cone quantization replay

This package reproduces calculations from the review of Venkatesa Chandrasekaran’s *An algebraic quantization of gravity from the null cone*, arXiv:2611.34924v1. The reference Python is the reviewers’ reconstruction. The native executable runs the 32 reference checks and nine additional controls. It emits the measured values and returns a nonzero exit status if a check fails. [Manuscript](https://arxiv.org/abs/2611.34924)

## Calculate from physical inputs

Run the characteristic evolution, finite quantum clock, Schwarzschild heat coefficient, two-polarization AdS thermal trace and plane-wave backreaction with the Rust library and two examples. The guide specifies the boundary conditions, editable inputs and independent checks. [Native calculations and results](NATIVE_CALCULATIONS.md)

## Run the original comparison

From the package directory with stable Rust and Cargo installed:

```sh
cargo test --locked -p null-cone-replay
cargo run --quiet --locked -p null-cone-replay > results.json
cargo run --quiet --locked -p null-cone-replay -- gram fixtures/gram_example.json
```

Cargo downloads the locked crates on first use. Add `--offline` when they are already cached. The Rust executable needs neither Python nor Lean. The separate Gram command accepts a square positive-semidefinite matrix, encoded as integer JSON values or exact rational strings, and a count of leading product preparations. It returns the independent product indices, ranks and the residual Gram matrix. For this fixture, the product block has rank two. The full matrix has rank three and the residual is `[[0,0,0],[0,1,2],[0,2,4]]`. This is a statement about those six preparations.

## Reproduce the comparison

The standalone distribution includes the original reconstruction script, its exact Gram implementation and fixture under `verification/reference/`. The comparison checks their hashes, executes all 32 original assertions, and compares each native result with Python. Exact rational values and matrix entries must match exactly. Numeric comparisons use a relative tolerance of `3e-13` and absolute tolerances recorded in the comparator, including `3e-20` for the small-coupling amplitude. The original in-repository reference can also be selected with `--reference DIRECTORY`.

```sh
python -m pip install -r verification/requirements.txt
python verification/compare.py results.json
(cd lean && lean proofs.lean)
```

The reference environment used Python 3.12. The Lean file uses core Lean 4.33.0. Its 18 printed dependency reports are in [lean-axioms.txt](verification/lean-axioms.txt). For example, the spectral Markov helper bounds low-energy rank given a finite spectral carrier, orthonormal weights and an expectation cap. The Gram helper checks the residual for the displayed integer fixture. The audited declarations use combinations of `propext` and `Quot.sound`, with some using neither. [Lean statements](lean/proofs.lean) · [Recorded Rust values](verification/rust-results.json)

## What is compared

| Rows | Calculation | Method and scope |
|---|---|---|
| 1–7 | JT clock endpoints, dilaton, Weyl expectation, Raychaudhuri equation and DeWitt metric | The numerical Weyl check differentiates the complex wave function on the original 2,000-point grid. The ODE and metric checks use exact rational identities on interpolation grids of sufficient degree after clearing denominators. |
| 8–11 | Pair amplitude for one angular harmonic and all radial modes | Direct finite sums are compared with an independent evaluation of the dilogarithm by Euler reflection. The checks use the absolute tail bound, the small-coupling expansion and exact cubic harmonic coefficients. |
| 12–18 | Bounded-area traces, relative boost, Gauss equation and Schwarzschild coefficient | Finite compressions and exact ratios. The spin-2 and ghost curvature traces now supply the local anomaly coefficient. The calculation then gives the measure shift, the fixed-mass coefficient and the compatible limiting ratio. |
| 19–22 | Two-sided horizon correlator and transverse focusing weight | The alternating residue series is checked against its rational sum. Independent composite Simpson integration at two resolutions checks the horizon integral, including equal arms. The integration ends at 35, matching the Python reference. |
| 23–29 | Clock support diagnostics, two cutoffs, spectral Markov bound and closed gluing | Exact finite probabilities, ranks and signed sums. The matrices for noncommuting projections are a specified example. |
| 30–32 | Product-sector completeness and kernel preservation | Symmetric elimination computes the rational residual even for a singular product block. Enlarging a product sample can remove an apparent defect. |
| 33–41 | Affine rescaling, entropy moments, thermal cylinder, rank-one sandwich, Wick moment, second variation, angular multiplicity, Parseval and proper clock support | Additional checks drawn from the longer mathematical audit and the follow-up discussion. |

For the cylinder control, take energies `n = 1, 2, …`, degeneracy `2^n` and inverse temperature `log 2`. Each shell contributes exactly one, so the trace through level `N` is `N`. Every bounded energy window is finite while the unrestricted thermal trace diverges. The example isolates the distinction used in Appendix E. A proof for the proposed gravitational system would have to establish its own convergence. The questions of Gaussian support after removing the field regulators and of a renormalized coincident graviton tensor also remain open.

## Source and attribution

The Python checks, Lean file and finite fixture were taken from the Omega Codex review at revision `cb99e5b259612dbc20867cbd98bad1114af8ea86`. The Rust is an independent implementation of those calculations. The source package includes its original [license](LICENSE). From this directory run `cargo run --locked -p null-cone-replay -- source ../notes/paper.md` to verify the edition hash and nine cited passages. The resulting report concerns source attribution. [Review source](https://github.com/dbccpage/omega_codex/tree/cb99e5b259612dbc20867cbd98bad1114af8ea86/experiments/general_relativity/algebraic_quantization_of_gravity_from_the_null_cone)

The [calculation audit](../audit/README.md) documents the independent oscillator, null-generator, thermal and tensor tests and the precision limits of the quadrature.
