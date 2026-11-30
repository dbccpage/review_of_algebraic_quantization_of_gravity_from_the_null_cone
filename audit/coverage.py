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
    ("5.61 5.65 5.67c 5.68 5.69", "component", "16-18,34", "Coefficient arithmetic conditional on the anomaly, measure and saddle inputs."),
    ("5.67b", "component", "15", "Gauss contraction on the flat-sphere example."),
    ("5.75 5.76", "component", "19-21; quadrupole_thermal_pair_and_horizon_integral", "Normalized oscillator number-state sum and single-quadrupole integral. Dynamic range audited separately."),
    ("5.77b", "component", "37", "Connected Gaussian fourth moment gives the Wick factor of two."),
    ("D.40", "component", "22", "Radial derivative coefficient only."),
    ("6.11 6.12", "component", "38; local_vacuum_wave_has_a_nonzero_quadratic_source", "Second-order cancellation for a four-dimensional Rosen metric with one polarization."),
    ("4.26 5.7 5.19 C.13", "finite diagnostic", "23-27,39,41", "Clock support, projection and cutoff controls on chosen spectra."),
    ("5.21d 5.23b 5.39c", "finite diagnostic", "12", "Rank bounds on supplied finite compressions."),
    ("5.44 5.45 5.46 E.9 E.17 E.18", "finite diagnostic", "28-29,35; thermal_cut_with_finite_energy_windows_crosses_a_trace_threshold", "Signed finite subsets and a prescribed shell spectrum distinguish window bounds from a full thermal trace."),
    ("5.47 5.48", "finite diagnostic", "36", "Minimal projection sandwich on a supplied finite spectrum."),
    ("5.70 5.71 5.72 5.73", "finite diagnostic", "30-31,40; product_completeness_depends_on_complex_phases_and_the_sample", "Sampled finite Gram, hidden component and Hermitian phase controls."),
    ("D.55", "finite diagnostic", "25,39", "Mode-count surrogate. The gravitational quantum transverse cost remains open."),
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
