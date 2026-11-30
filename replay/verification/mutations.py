"""Check that deliberate changes to gravity operators and numerical criteria fail the named Rust tests."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

REPLAY = Path(__file__).resolve().parents[1]
CASES = [
    ("phase conjugation", "src/analytic.rs", "-2.0 * k * g", "2.0 * k * g",
     ["--bin", "null-cone-replay"], "analytic::tests::pair_phase_and_normalization_from_fock_space"),
    ("absolute quadrature criterion", "src/analytic.rs", "((fine - expected) / expected).abs()", "(fine - expected).abs()",
     ["--bin", "null-cone-replay"], "analytic::tests::report_horizon_accuracy_at_widely_separated_arms"),
    ("omit inverse-metric derivative", "tests/rosen_wave.rs", "inverse_du[(k, l)] * first", "0.0 * first",
     ["--test", "rosen_wave"], "local_vacuum_wave_has_a_nonzero_quadratic_source"),
    ("reverse affine focusing", "src/characteristic.rs", "-p.radius * gu * gu", "p.radius * gu * gu",
     ["--test", "native_calculations"], "angular_radii_solve_the_affine_raychaudhuri_equation_at_each_latitude"),
    ("exchange positive operator factors", "src/quantum.rs", "z.dz2.adjoint() * exp * &z.dz2",
     "calculus(&z.z1, f64::exp)? * z.dz2.adjoint() * &z.dz2 * calculus(&z.z1, f64::exp)?",
     ["--test", "native_calculations"], "ordered_clock_recovers_the_noncommuting_rank_one_projector"),
    ("remove vector ghost multiplicity", "src/schwarzschild.rs", "tensor - ghost * 2", "tensor - ghost",
     ["--test", "native_calculations"], "schwarzschild_spin_and_ghost_traces_and_radial_integral"),
    ("impose axial reflection on the polar mode", "src/ads.rs",
     "let neumann = channel == Polarization::Polar;", "let neumann = false;",
     ["--test", "native_calculations"], "ads_radial_solver_and_unrestricted_bose_sum"),
    ("remove the transverse connection cost", "src/focusing.rs", "wa * wb", "0.0 * wa * wb",
     ["--test", "native_calculations"], "transverse_normal_connection_matches_independent_initial_value_integral"),
    ("discard the mixed Hermite coefficient", "src/gluing.rs", "p[(0, 1)] * b", "0.0 * p[(0, 1)] * b",
     ["--test", "native_calculations"], "two_boundary_norm_and_product_overlaps_are_computed_separately"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp) / "replay"
        shutil.copytree(REPLAY, root, ignore=shutil.ignore_patterns("target", "__pycache__"))
        env = os.environ.copy()
        # A mutant built into a shared target can be mistaken for a fresh
        # baseline when separate worktrees have the same package fingerprint.
        env["CARGO_TARGET_DIR"] = str(Path(temp) / "target")
        env["CARGO_BUILD_BUILD_DIR"] = str(Path(temp) / "build")
        base = ["cargo", "test", "--locked"] + (["--offline"] if args.offline else [])
        for label, file, old, new, target, test in CASES:
            path = root / file
            original = path.read_text()
            if original.count(old) != 1:
                raise ValueError(f"ambiguous mutation for {label}")
            for mutated in [False, True]:
                path.write_text(original.replace(old, new) if mutated else original)
                run = subprocess.run([*base, *target, test, "--", "--exact"], cwd=root, env=env,
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
                expected = "FAILED" if mutated else "ok"
                if (run.returncode != (101 if mutated else 0)
                        or f"test {test} ... {expected}" not in run.stdout):
                    raise RuntimeError(f"{label}: unexpected outcome\n{run.stdout}")
            path.write_text(original)
            print(f"Caught {label} in {test}")


if __name__ == "__main__":
    main()
