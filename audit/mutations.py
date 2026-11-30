"""Check that three specified sign, convergence and tensor errors fail the named Rust tests."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

REPLAY = Path(__file__).resolve().parents[1] / "replay"
CASES = [
    ("phase conjugation", "src/analytic.rs", "-2.0 * k * g", "2.0 * k * g",
     ["--bin", "null-cone-replay"], "analytic::tests::pair_phase_and_normalization_from_fock_space"),
    ("absolute quadrature criterion", "src/analytic.rs", "((fine - expected) / expected).abs()", "(fine - expected).abs()",
     ["--bin", "null-cone-replay"], "analytic::tests::report_horizon_accuracy_at_widely_separated_arms"),
    ("omit inverse-metric derivative", "tests/rosen_wave.rs", "inverse_du[(k, l)] * first", "0.0 * first",
     ["--test", "rosen_wave"], "local_vacuum_wave_has_a_nonzero_quadratic_source"),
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
