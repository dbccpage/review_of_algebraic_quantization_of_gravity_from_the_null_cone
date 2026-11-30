"""Rebuild the equation index from the pinned v1 source units and explicit test mappings."""
import argparse
import csv
from io import StringIO
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TAG = re.compile(r"\(([2-6A-E]\.\d+[a-z]?)\)")
# Only attach a result after identifying the operation exercised by the named
# replay row or test. A label found elsewhere in a search proves no equation.
MAPPINGS = [
    ("2.4c", "component", "1-2", "Two cap endpoints of the quoted JT clock expression."),
    ("2.9b", "component", "3", "Homogeneous dilaton at the corner."),
    ("2.14a 2.15", "component", "4", "Two phase-modulated modes on the 2000-point Weyl grid."),
    ("3.25f 3.26a 3.26b 3.26c 3.26d 3.27", "component", "5,33; shear_clock_from_affine_evolution", "Diagonal shear on one expanding generator. Independent affine evolution checks the integral and its endpoint slope."),
    ("4.21a 4.21b 4.21c", "component", "6-7", "Determinant and tangent metric for the two-coordinate unimodular parametrization."),
    ("4.32 4.33", "component", "8-9; pair_phase_and_normalization_from_fock_space; dilogarithm_against_fourier_real_part_and_clausen_integral", "One angular channel. Three-mode oscillator overlap and independent unit-circle dilogarithm."),
    ("4.34", "component", "10-11", "Finite harmonic coefficient and growth at sampled truncations."),
    ("5.29", "component", "13-14", "Boosted two-point ratio from the specified shear kernel."),
    ("5.61 5.65 5.67c 5.68 5.69", "component", "16-18,34; schwarzschild_spin_and_ghost_traces_and_radial_integral", "Local spin-2 and ghost heat traces yield the anomaly. Apply the prescribed replica corner, measure and saddle factors."),
    ("5.67b", "component", "15", "Gauss contraction on the flat-sphere example."),
    ("5.75 5.76", "component", "19-21; quadrupole_thermal_pair_and_horizon_integral; horizon_extreme_arm_and_unit_circle_pair_branches", "Normalized oscillator number-state sum and single-quadrupole integral. The residue evaluator resolves the extreme-separation stress input."),
    ("5.77b", "component", "37", "Connected Gaussian fourth moment gives the Wick factor of two."),
    ("D.39 D.40 D.42a D.43", "component", "transverse_normal_connection_matches_independent_initial_value_integral", "Integrate the normal connection, assemble the two pieces of the transverse quadratic form and reduce with the declared symplectic scale in a finite radial basis."),
    ("6.11 6.12", "component", "38; local_vacuum_wave_has_a_nonzero_quadratic_source; backreaction_matches_an_exact_gaussian_tidal_perturbation", "Local Rosen curvature and a propagated two-polarization plane wave with Gaussian initial data."),
    ("5.7 5.19 C.13", "finite diagnostic", "23-27,39,41", "Clock support, projection and cutoff controls on chosen spectra."),
    ("5.21d 5.23b", "finite diagnostic", "12", "Rank bounds on supplied finite compressions."),
    ("5.44 E.9 E.17 E.18", "finite diagnostic", "28-29,35; thermal_cut_with_finite_energy_windows_crosses_a_trace_threshold", "Signed finite subsets and a prescribed shell spectrum distinguish window bounds from a full thermal trace."),
    ("5.47 5.48", "finite diagnostic", "36", "Minimal projection sandwich on a supplied finite spectrum."),
    ("5.70 5.71 5.72 5.73", "finite diagnostic", "30-31,40; product_completeness_depends_on_complex_phases_and_the_sample; two_boundary_norm_and_product_overlaps_are_computed_separately", "Sampled rational and complex Gram tests, and a Gaussian oscillator with independently sewn reflection double and Hermite boundary overlaps."),
    ("D.55", "finite diagnostic", "25,39", "Mode-count surrogate. The gravitational quantum transverse cost remains open."),
    ("2.4a 2.4b 2.5 2.14b 2.14c 2.17b", "component", "jt_flux_clock_states_and_projected_area_entropy", "AdS2 cap coordinates, specified null matter flux, phase-coordinate overlaps and finite compression at supplied charges."),
    ("3.22 3.25a 3.25c 3.25d 3.25e 3.28 D.51", "component", "optical_tensors_and_clock_match_integrated_log_shear; examples/null_cone.rs", "Two-polarization expanding generators, tracefree shear and expansion, conformal path length, and radius-weighted angular clock."),
    ("3.57c 3.57d 3.57e D.37 D.38", "component", "angular_hierarchy_closes_the_gauss_bonnet_and_cross_focusing_integrals; angular_radii_solve_the_affine_raychaudhuri_equation_at_each_latitude", "Regular axisymmetric sheared sphere with cosmological constant. Evolve normal connection, ingoing expansion and ingoing shear; compare integrated constraints."),
    ("4.22 4.23 4.24a 4.24b 4.25 4.26", "component", "quantum_clock_agrees_with_both_scalar_channels; quantum_ordering_is_covariant_for_complex_noncommuting_area_data; ordered_clock_recovers_the_noncommuting_rank_one_projector", "Ordered positive-matrix clock and fixed-area weights on a finite angular grid and finite complex Hilbert space."),
    ("5.28b 5.28d 5.33 D.19 D.20", "component", "null_shear_boost_with_disjoint_compact_support", "Disjoint positive-width smearings for a single polarization, frequency and position contractions, relative boost and Gaussian sine expectation."),
    ("5.39a 5.39b 5.39c 5.40 5.50", "component", "jt_flux_clock_states_and_projected_area_entropy; examples/null_cone.rs", "Assemble finite fixed-area sectors from clock eigenvalues; compute projected ranks, Gibbs trace and entropy."),
    ("5.45 5.46 5.49", "finite diagnostic", "ads_radial_solver_and_unrestricted_bose_sum; thermal_cut_with_finite_energy_windows_crosses_a_trace_threshold", "Both free reflecting AdS4 graviton polarizations with all Bose occupations. Direct radial and character checks, plus synthetic shell countermodels. Interacting gravitational gluing remains open."),
    ("5.67a", "component", "schwarzschild_spin_and_ghost_traces_and_radial_integral", "Contract the bulk Ricci-flat Euler density and integrate the Euclidean exterior at fixed smooth period."),
    ("6.9a 6.9b 6.13", "component", "backreaction_matches_an_exact_gaussian_tidal_perturbation", "First and covariance-weighted second variations of an exact plane-wave family yield the mean metric, separated covariance and quadratic Ricci source."),
    ("D.8", "component", "gaussians_glue_with_sources_and_the_free_cylinder_has_a_zero_mode", "Compute endpoint Schur complement, log determinant and sources for Gaussian time slices, then close the trace."),
    ("D.42b", "component", "transverse_normal_connection_matches_independent_initial_value_integral", "Check the connection integral in the finite radial basis against independent integration."),
    ("D.45b", "component", "occupancy_bins_enclose_explicit_bosonic_counts", "Finite-frequency Gibbs upper bound and integer counts with unrestricted occupations at a supplied energy budget; the continuum mode-growth estimate remains open."),
    ("D.47", "finite diagnostic", "jt_flux_clock_states_and_projected_area_entropy", "Evaluate the cyclic to disjoint replica ratio on finite clock-projected sectors."),
    ("4.17 C.15a 6.14", "source locator", "source subcommand", "The edition and its cited phrase are located. This supplies textual evidence only."),
]


def table():
    notes = ROOT / "notes/records"
    units = [json.loads(line) for line in (notes / "source_units.jsonl").read_text().splitlines()]
    recorded = set(json.loads((notes / "transcription_notes.json").read_text())["equation_tags_sorted"])
    first, displays = {}, {}
    for unit in units:
        for match in TAG.finditer(unit["text"]):
            first.setdefault(match[1], unit)
        if label := TAG.fullmatch(unit["text"].strip()):
            if label[1] in displays:
                raise ValueError(f"duplicate display {label[1]}")
            displays[label[1]] = unit
    if set(first) != recorded:
        raise ValueError("extracted tags differ from the pinned inventory")
    mapped = {}
    for labels, status, evidence, scope in MAPPINGS:
        for label in labels.split():
            if label in mapped or label not in displays:
                raise ValueError(f"ambiguous or missing display {label}")
            mapped[label] = (status, evidence, scope)
    out = StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["label", "source_kind", "pdf_page", "source_unit", "Rust_coverage", "row_or_test", "scope"])
    def order(tag):
        section, number, suffix = re.fullmatch(r"([2-6A-E])\.(\d+)([a-z]?)", tag).groups()
        return section, int(number), suffix
    for label in sorted(first, key=order):
        unit = displays.get(label, first[label])
        kind = "display" if label in displays else "family reference"
        status = mapped.get(label, ("unreplayed", "", "")) if label in displays else ("cross-reference", "", "")
        writer.writerow([label, kind, unit["page_number"], unit["id"], *status])
    return out.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "audit/equations.csv"
    result = table()
    if args.check:
        if result != path.read_text():
            raise SystemExit("equations.csv differs from source units or test mappings")
    else:
        path.write_bytes(result.encode())
