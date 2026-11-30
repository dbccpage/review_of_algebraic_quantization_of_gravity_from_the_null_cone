"""Compare a native receipt with the original 32 checks and independent Python values."""

import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad, cumulative_trapezoid
from scipy.special import spence


def weyl(mode):
    u = np.linspace(0.05, 1.0, 2000)
    h = np.sin(np.pi * (u - 0.05) / 0.95)
    h /= np.sqrt(np.trapezoid(h**2, u))
    psi = h * np.exp(2j * np.pi * mode * cumulative_trapezoid(h**2, u, initial=0))
    lhs = np.trapezoid(psi.conj() * (-1j * (u * np.gradient(psi, u) + psi / 2)), u).real
    return [lhs, 2 * np.pi * mode * np.trapezoid(u * h**4, u)]


def horizon(u, v):
    a = math.log(u / v)
    value, _ = quad(
        lambda x: x * math.cos(a * x) / math.sinh(math.pi * x),
        0,
        35,
        epsabs=1e-12,
        epsrel=1e-12,
    )
    return -value / (u * v)


def amplitudes():
    def exact(g):
        return 0.5 * g * g * spence(1 - np.exp(-2j * g))

    errors = []
    for g, n in (
        (0.2, 20),
        (0.2, 100),
        (0.2, 500),
        (0.2, 5),
        (0.2, 25),
        (0.5, 10),
        (0.5, 50),
        (0.2, 49999),
    ):
        k = np.arange(1, n + 1, dtype=float)
        partial = 0.5 * g * g * np.sum(np.exp(-2j * k * g) / k**2)
        errors.append(abs(exact(g) - partial))
    small = [exact(g) for g in (0.001, 0.0005)]
    return errors, [[z.real, z.imag] for z in small]


def reference_values(reference, directory, rows):
    alpha = F(53, 45 * 16) * 64 / 2 + F(1, 2)
    slope = 2 * alpha
    q = slope / (1 + slope)
    x2 = alpha / (alpha + 1)
    trunc, small = amplitudes()
    diag = []
    for n in (1, 2, 8, 32):
        probabilities = [F(1, 2**k) for k in range(1, n + 1)]
        diag.append(
            [
                str(sum(probabilities)),
                str(sum(p * 2**k for k, p in enumerate(probabilities, 1))),
            ]
        )
    gram = json.loads((directory / "records/gram_example.json").read_text())
    audit = reference.gram_residual(gram["gram"], gram["product_count"])

    def count(kmax, lmax, b, angular):
        return sum(
            2 * (2 * l + 1)
            for k in range(1, kmax + 1)
            for l in range(2, lmax + 1)
            if k + (F(l * (l + 1), k) if angular else 0) <= b
        )

    masses = []
    for v, indices, weights in [
        ([F(1, 5), F(3, 10), F(1, 2)], {0, 1}, [1, 2, 3]),
        ([F(1, 7), F(2, 7), F(1, 7), F(3, 7)], {0, 2}, [F(3, 2), 5]),
    ]:
        p = sum(v[i] for i in indices)
        masses.append(
            str(
                sum(
                    abs(w * va * ((i in indices) - p))
                    for w in weights
                    for i, va in enumerate(v)
                )
            )
        )
    vectors = [
        [1, 0, 0, 0, 0],
        [0, F(4, 5), 0, F(3, 5), 0],
        [0, 0, F(4, 5), 0, F(3, 5)],
    ]
    lam = [0, 1, 1, 4, 4]
    e = max(sum(x * x * a for x, a in zip(v, lam)) for v in vectors)
    trace = sum(x * x for v in vectors for x, a in zip(v, lam) if a < 4)
    return {
        1: 0.0,
        2: 1.7 * math.sinh(2.3 / 3.4),
        3: 0.0,
        4: [weyl(2), weyl(3)],
        5: "0",
        6: bool(rows[5][0]),
        7: bool(rows[6][0]),
        8: trunc,
        9: small,
        10: [str(-sum(F(1, k) for k in range(1, n + 1))) for n in (1, 2, 3, 8, 16)],
        11: sum(1 / k for k in range(1, 501)),
        12: [
            np.exp(-np.linspace(0, cap, n)).sum()
            for cap in (0.5, 2, 5)
            for n in (1, 4, 16, 64)
        ],
        13: 4 * math.exp(1.2) / (1 + math.exp(1.2)) ** 2,
        14: math.tanh(0.6) ** 2,
        15: "0",
        16: str(alpha - F(1, 2)),
        17: [str(alpha), str(q)],
        18: [str(x2), str(q / (2 * (1 - q)) - F(1, 2))],
        19: [str(F(1, 3) / (1 + F(1, 3)) ** 2), horizon(0.5, 0.5)],
        20: horizon(0.3, 0.7),
        21: horizon(1.2, 0.4),
        22: str(F(4, 9) ** 2 / 8),
        23: diag,
        24: [
            [str(F(n, 1001 * n)), str(F(n, 2 * n)), str(F(1000 * l, 1001 * l))]
            for n, l in ((4, 4), (50, 50))
        ],
        25: [
            [count(6, l, 6, False) for l in (4, 8, 16, 32)],
            [count(k, l, 6, True) for k, l in ((6, 6), (6, 20), (20, 6), (20, 20))],
            count(15, 15, 10, True),
        ],
        26: [str(x) for x in [F(1, 2), F(1, 2), 0, 0]],
        27: list(map(str, [e, trace, sum(a < 4 for a in lam), 3 * (1 - e / 4)])),
        28: masses,
        29: [str(-F(n, 4)) for n in (1, 2, 4, 16, 64, 100)],
        30: audit,
        31: [
            reference.gram_residual([[1, 0], [0, 1]], 1)["residual_gram"],
            reference.gram_residual(
                [[int(i == j) for j in (0, 1, 2, 3, 3)] for i in (0, 1, 2, 3, 3)], 4
            )["residual_gram"],
        ],
        32: [0, 1],
        33: str(F(13, 7) * F(7, 3)),
        34: [str(x2), str(alpha / (alpha + F(1, 2)))],
        35: [
            str(sum(2**j * F(1, 2**j) for j in range(1, n + 1))) for n in (1, 8, 32, 96)
        ],
        36: np.outer([1, 3, 0], [2, 1, 4]).flatten(order="F").tolist(),
        37: str(2 * F(-2) ** 2),
        38: str((1 + 2 * F(2, 3)) * F(3, 20) + F(-1, 4) ** 2),
        39: [(l + 1) ** 2 - 4 for l in (2, 3, 5, 10, 20, 50)],
        40: [x * x for x in (0, 1, 2)],
        41: [
            str(sum((p for t, p in [(1, F(1, 9)), (3, F(4, 9))] if t <= k), F()))
            for k in (0, 1, 2, 3, 50)
        ],
    }


def compare(label, actual, expected, atol):
    if isinstance(expected, float):
        if type(actual) in (int, float) and math.isclose(
            actual, expected, rel_tol=3e-13, abs_tol=atol
        ):
            return
    elif isinstance(expected, list):
        if isinstance(actual, list) and len(actual) == len(expected):
            for i, (a, b) in enumerate(zip(actual, expected)):
                compare(f"{label}[{i}]", a, b, atol)
            return
    elif isinstance(expected, dict):
        if isinstance(actual, dict) and actual.keys() == expected.keys():
            for key in expected:
                compare(f"{label}.{key}", actual[key], expected[key], atol)
            return
    elif type(actual) is type(expected) and actual == expected:
        return
    raise ValueError(f"{label}: Rust {actual!r}, Python {expected!r}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("receipt", type=Path)
    p.add_argument(
        "--reference",
        type=Path,
        default=Path(__file__).parent / "reference",
        help="directory containing the pinned review script and its fixture",
    )
    args = p.parse_args()
    directory = args.reference.resolve()
    hashes = json.loads(Path(__file__).with_name("reference_hashes.json").read_text())
    script = directory / "paper_rewritten_checks.py"
    if not script.is_file():
        script = directory / "7_paper_rewritten_checks.py"  # historical Omega Codex layout
    for name, expected in hashes.items():
        path = script if name == "paper_rewritten_checks.py" else directory / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"unrecognized reference bytes for {name}")
    spec = importlib.util.spec_from_file_location(
        "original", script
    )
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)
    rows = reference.run_checks()
    failures = [message for ok, message in rows if not ok]
    if len(rows) != 32 or failures:
        raise ValueError(
            f"Python reference returned {len(rows)} rows, failures {failures}"
        )
    receipt = json.loads(args.receipt.read_text())
    expected = reference_values(reference, directory, rows)
    checks = receipt["checks"]
    if (
        receipt["schema"] != "null-cone-replay/v1"
        or receipt["passed"] is not True
        or [row["id"] for row in checks] != sorted(expected)
    ):
        raise ValueError("incomplete, unrecognized or unsuccessful native replay")
    for row in checks:
        i = row["id"]
        if row["passed"] is not True:
            raise ValueError(f"native check {i} failed")
        compare(
            f"{i}. {row['calculation']}",
            row["value"],
            expected[i],
            {4: 2e-11, 8: 2e-16, 9: 3e-20}.get(i, 1e-12),
        )
    print(
        "32/32 original Python checks passed. All 41 native result rows matched the Python comparison."
    )


if __name__ == "__main__":
    main()
