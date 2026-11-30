# Calculate a null cone and a free AdS graviton in Rust

The library accepts shear profiles, Hermitian matrices, boundary data and mode cutoffs. Two Rust examples turn those inputs into measured clocks, spectra, correlators and curvature. A separate executable compares 41 values with the reviewers’ Python. The calculations below run with Rust alone. [Paper, arXiv v1](https://arxiv.org/abs/2611.34924v1)

## Run the examples

From the standalone repository:

```sh
cd replay
cargo run --locked --example characteristic_cut -- 0.2 64 96
cargo run --locked --example null_cone -- fixtures/native_cone.json
cargo test --locked --test native_calculations
```

In Omega Codex use the same commands from `code/rust/sciences/physics/relativity/null_cone_replay` with `-p null-cone-replay` after the Cargo subcommand. The first example accepts shear amplitude, angular intervals and affine steps. The second accepts a JSON file or uses the bundled input. Edit `sky` for the two real shear polarizations and the area distribution, `wave_covariance` for separated-point correlations, or `ads_inverse_temperature` for the thermal trace. Library callers can supply their own profile functions and matrices. [Input](fixtures/native_cone.json) · [Characteristic example](examples/characteristic_cut.rs) · [Multi-calculation example](examples/null_cone.rs)

## Three results to reproduce

**Evolving a sheared null surface.** The input is an initially round sphere of radius 2, outgoing radial slope 1, ingoing expansion −1/2 and Λ = −0.15. The conformal metric changes with both latitude and affine time. The solver evolves the area radius, the normal connection and the transverse optical data. At the final cut it gives area 103.218138 and ∫R dA = 25.13274123. The integrated identity (D.38) offers a second check. Its left side comes from successive cuts, its right side from the final area and connection. The table includes independent grid changes. [Evolution equations](src/characteristic.rs) · [Measurements](verification/native-results.json)

| Angular intervals | Affine steps | Absolute difference in (D.38) |
|---:|---:|---:|
| 32 | 48 | 0.000610860 |
| 64 | 96 | 0.000152965 |
| 64 | 192 | 0.000038219 |
| 128 | 96 | 0.000153067 |
| 128 | 192 | 0.000038244 |

**Counting the free AdS₄ graviton.** Fix the conformal boundary metric, set ℏ=1 and remove the vacuum energy. Both channels obey the radial equation with potential ℓ(ℓ+1)/sin²x on 0 < x < π/2. Regularity at the center and Dirichlet (axial) or Neumann (polar) conditions at the boundary give ωL = ℓ+2+2n and ℓ+1+2n respectively, with ℓ≥2. The finite-difference solver obtains the two lowest frequencies independently. At 96 intervals and L=1 it gives 3.99982151 and 2.99996653. Summing all ℓ, m, n and Bose occupations at β/L=0.8 gives log Z = **2.021267280065299**, with an analytic series truncation bound of 1.20×10⁻¹⁴, exclusive of roundoff. A direct mode sum checks three temperatures. A further check uses the conserved spin‑2 character in three boundary dimensions, (5q³−3q⁴)/(1−q)³, with five primary components and three divergence descendants. This is a linearized benchmark for the thermal-trace question at (5.45)–(5.49). The interacting gravitational spectrum and the gravitational closed-gluing measure remain open. [AdS solver](src/ads.rs) · [Boundary conditions and modes](https://arxiv.org/abs/1109.1825)

**Computing the Schwarzschild logarithm.** In the Ricci-flat Euclidean Schwarzschild tetrad, construct the curvature endomorphisms on ten symmetric-tensor components and four vector-ghost components. Contract the local heat coefficient in exact arithmetic. Dividing out the Kretschmann scalar and the conventional heat-kernel prefactor gives 19/18 for the tensor and −11/180 for one ghost. Subtracting two ghosts yields 53/45. With the paper’s round-corner replica factor and area-to-mass prescription this gives **106/45** and the saddle parameter **257/302**. Independently the regular Euclidean exterior gives ∫Riem² dV = 64π² as the wall goes to infinity. The full fluctuation determinant, its boundary and zero-mode contributions, and the replica prescription are distinct inputs or further calculations. [Exact tensor contractions](src/schwarzschild.rs) · [Universal heat coefficients](https://arxiv.org/abs/hep-th/0306138)

## Additional calculations

| Operation | Inputs, check and reach |
|---|---|
| [Classical clock](src/clock.rs), (3.22)–(3.28), (D.51) | Integrate the two-polarization null constraint along each generator, reconstruct the optical tensors, then evaluate the radius-weighted corner clock. A logarithmic shear profile has an independent analytic solution. The example gives 0.81748214565 under affine refinement. |
| [Ordered quantum clock](src/quantum.rs), (4.22)–(4.26), and [area ensemble](src/diamond.rs) | Form positive operators from prescribed complex matrices, preserve the exponential and sandwich order, and diagonalize the clock. The tests include a noncommuting area density under a complex unitary change of basis. At clock cut 0.85, raising each oscillator cutoff from three to four changes the three sector ranks from (3,8,0) to (3,11,0). This measures regulator dependence. Cutoff removal, continuum operator domains and the physical incoming state remain open. |
| [Transverse focusing](src/focusing.rs), (D.39)–(D.45) | Integrate the normal-connection constraint in a sine basis for x=vh, assemble its quadratic energy and skew form, then compute the paired Hamilton frequencies. The example fixes both endpoint connections and uses symplectic scale 32, since (D.42a) gives a proportionality. The integer counts enclose unrestricted Bose occupations for the supplied finite set of floating-point costs. Unpaired directions are reported separately. Neither the grid counts nor their bounds certify errors in the Galerkin eigenvalues. |
| [Sewing a cut](src/gluing.rs), (D.8), (5.70)–(5.73) | Assemble Euclidean oscillator slices, integrate the shared boundary using the determinant and Schur complement, then compute the closed trace. For a displaced oscillator, independently sew the reflected double and integrate the two open ends against Hermite functions. The omitted norm squared falls from 0.0630331 at 3×7 product levels to 0.000009499 at 15×20 and 7.23×10⁻¹¹ at 32×40. Sewing requires a positive Hessian on the shared boundary at the precision of its input blocks. For the cut with rows (2, 1) and (1, 1/2), translation along (1, −2) leaves the quadratic action constant, so its open amplitude at zero endpoints diverges. A shared free coordinate makes the trace and reflected-double norm divergent. After sewing, the trace also checks positivity against the precision of the endpoint blocks. A weak or rotated direction can be numerically unresolved. |
| [Wave backreaction](src/plane_wave.rs), (6.9), (6.11)–(6.13) | Propagate two tracefree tidal profiles, their Jacobi matrices and their first and contracted second variations. The supplied covariance gives a separated metric two-point function. At the last cut the quadratic Ricci source is +0.0112837596845953 and the linear Ricci response of the mean shift is −0.0112837596845952. This is a smooth, finite Gaussian plane-wave family, before a caustic. The general coincident, renormalized graviton tensor requires further work. |
| [Pair and horizon amplitudes](src/amplitudes.rs), (4.32)–(4.34), (5.75)–(5.77) | Evaluate the complex unit-circle dilogarithm for a single angular harmonic. Switch between quadrature and a convergent residue expansion for the horizon integral. At unit arm product and log arm ratio 48, the latter gives −1.42516408274×10⁻²¹. The original fixed-grid quadrature gave the wrong sign there. |
| [Smeared shear](src/shear.rs), (5.28), (5.29), (D.19)–(D.20) | Integrate compact, disjoint affine smearings for the two-point function, its boost and the finite-source sine expectation. The test recomputes the cross contraction in frequency space. Evaluating (D.20) with `expm1` retains the weak-source response. For two sources of 10⁻⁹ on arms (1, 0.2), rapidity 0.8 and 128 panels, the boost changes the expectation by +3.61296×10⁻²⁰. |
| [JT clock and matter](src/jt.rs), (2.4)–(2.5), (2.14)–(2.17) | Integrate a supplied matter flux for the dilaton, then evaluate overlaps and generator shifts of phase-modulated states. The output includes the finite trace compression at the supplied corner charges. |

The receipt includes the full default output, six single-input variations and five characteristic grids. To reproduce a variation, copy the bundled JSON, change only the listed field and pass the copy to `null_cone`. The tests also compare binned occupation counts with explicit enumeration, the undriven cylinder with the Mehler spectrum, and plane-wave variations with independent analytic or finite-difference solutions. [Tests](tests/native_calculations.rs) · [Inputs](fixtures/native_cone.json) · [Results](verification/native-results.json)

## Testing the sign and operator order

On the manufactured data γ(u,x)=(1−x²)κu, each angular ray has its own exact solution of r″=−k²r with k=(1−x²)κ. Replacing focusing by defocusing still satisfied the earlier integrated checks on the sphere. The radius and slope comparison catches the reversal at individual latitudes.

For the ordered quantum clock, choose Z₁=aσ_z and D=∂Z₂=I+σ_y=2P. Then D exp(2Z₁) D=4 cosh(2a)P. Swapping the positive factors preserves the eigenvalues but changes the eigenspace. An independent power-series integral gives every entry of the expected clock, so this test distinguishes the two orderings.

Run `python verification/mutations.py --offline` from the standalone crate with a populated Cargo cache. The runner changes one term at a time in a temporary source copy. Each named test must pass before the change and fail after it. [Test implementations](tests/native_calculations.rs) · [Nine reproducible mutations](verification/mutations.py) · [Observed failures](verification/mutation-results.txt)
