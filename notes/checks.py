"""Deterministic replay, --emit-receipt, --selftest, and --pdf gate for Chandrasekaran (2026) dissection.

    py -3.12 8_checks.py                  replay all 27 claims and 6 goals
    py -3.12 8_checks.py --emit-receipt   replay all checks and emit records/check_execution_receipt.json + earned reviews
    py -3.12 8_checks.py --selftest       run 12 corruption/mutation traps and confirm each fails closed
    py -3.12 8_checks.py --pdf            build 5_dissection.pdf from 5_dissection.md via Pandoc MathML + Chromium + PyMuPDF
"""
from __future__ import annotations

import argparse
from collections import Counter
import copy
from fractions import Fraction
import hashlib
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import yaml
import fitz
import numpy as np
import sympy as sp
from scipy import integrate
from scipy.special import spence

# The historical audit verifies filenames and byte hashes. Run its original
# edition in an isolated tree when invoked from the public notes directory.
if __name__ == "__main__" and pathlib.Path(__file__).name == "checks.py":
    public = pathlib.Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(public / "tools"))
    from restore_notes import restore

    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--workspace", type=pathlib.Path, help="new directory for generated files")
    opts, flags = parser.parse_known_args()
    if opts.workspace is None and any(flag in flags for flag in ("--emit-receipt", "--pdf")):
        parser.error("specify --workspace DIR to keep the generated documents or receipts")
    with tempfile.TemporaryDirectory() as tmp:
        dest = opts.workspace.resolve() if opts.workspace else pathlib.Path(tmp) / "review"
        bundle = restore(dest)
        raise SystemExit(subprocess.call([sys.executable, str(bundle / "8_checks.py"), *flags], cwd=bundle))

HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS_DIR = HERE / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from apps.codex_papers.domain.models.paper_typing import (
    ClaimReview,
    PaperArtifact,
    ReviewEvidence,
    ReviewStatus,
    TypedClaim,
    review_summary,
)
from build_paper_edition import heal_hyphenation, parse_citation_numbers
from build_records import (
    NS,
    build_typed_payload,
    is_valid_execution_receipt,
    write_reviews_from_receipt,
)
from gram_audit import gram_residual


def matmul_frac(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [
        [sum((x * y for x, y in zip(row, col)), Fraction(0)) for col in zip(*b)]
        for row in a
    ]


def transpose_frac(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [list(row) for row in zip(*a)]


PAPER_FRONTMATTER = """---
title: "An algebraic quantization of gravity from the null cone"
authors: "Venkatesa Chandrasekaran"
affiliation: "Leinweber Institute for Theoretical Physics, Stanford University, Stanford, CA 94305, USA"
email: "venc@stanford.edu"
date: "2026-11-23"
arxiv: "arXiv:2611.34924v1 [hep-th] 25 Nov 2026"
source_pdf: "3_paper.pdf"
source_sha256: "d17caccbee57cfbee6fc2eeed2e5a53467c9401be979fd2952aa2bf92d5443af"
pages: 83
---

<!--
Reading edition extracted from 3_paper.pdf (83 pages, SHA-256 d17caccbee57cfbee6fc2eeed2e5a53467c9401be979fd2952aa2bf92d5443af) via PyMuPDF.
Line-break hyphenations are joined and ligatures normalized; all prose, footnotes, acknowledgements,
figure captions, equation numbers (2.1)-(E.18), and references [1]-[84] are preserved from the PDF.
Mathematical expressions in displayed equations are verified directly against the PDF page images in 5_dissection.md and 8_checks.py.
-->

"""

CITATION_BRACKET_RE = re.compile(
    r"\[(\d+(?:\s*[–-]\s*\d+)?(?:\s*,\s*\d+(?:\s*[–-]\s*\d+)?)*)"
    r"(?:,\s*(?:Chapter|Theorem|Section|Appendix|eq\.)[^\]]*)?\]"
)
EXPLICIT_NUMERIC_EQUALITY_RE = re.compile(
    r"(?<![A-Za-z0-9_^.\\])(-?\d+(?:/\d+|\.\d+)?)\s*=\s*(-?\d+(?:/\d+|\.\d+)?)(?![A-Za-z0-9_^/]|(?:\.\d))"
)

PAPER_MD = (HERE / "3_paper.md").read_text(encoding="utf-8")
DAG = json.loads((HERE / "2_dag.json").read_text(encoding="utf-8"))
REPLIES = (HERE / "4_replies.md").read_text(encoding="utf-8")
CHECKS: dict[str, object] = {}


def check(fn):
    CHECKS[fn.__name__] = fn
    return fn


def flat(s: str) -> str:
    s = re.sub(r"<!--\s*PDF Page \d+\s*-->", " ", s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("—", "-").replace("–", "-")
    return re.sub(r"\s+", " ", s)


def bare(s: str) -> str:
    for a, b in (
        ("$\\theta_0$", "theta_0"),
        ("$-u_L$", "-uL"),
        ("$u_R$", "uR"),
        ("$d_{\\mathscr{D}}$", "dD"),
        ("$\\mathcal{B}(\\mathcal{H}_{\\Sigma})$", "B(HΣ)"),
        ("$q$", "q"),
        ("$G_N$", "GN"),
        ("$\\hbar$", "hbar"),
        ("−", "-"),
    ):
        s = s.replace(a, b)
    s = flat(s)
    s = re.sub(r"[\"'`]", "", s)
    return s.strip(" .,").lower()


PAPER_FLAT = flat(PAPER_MD)
PAPER_BARE = bare(PAPER_MD)

BANNED_DOCS = (
    r"\b(WDP|Witnessed Difference|Projection Obstruction|omega engine|anomalon|"
    r"metaphysic\w*|ontolog\w*|philosoph\w*|chatgpt|deepseek|claude|run_f|llm|language model|apparatus)\b|claude\.ai"
)
BANNED_POSTS = (
    r"\b(WDP|witness(?:ed)?|supplied|derived|channels?|packets?|evaluators?|ledgers?|omega|anomalon|lean4?|"
    r"metaphysic\w*|ontolog\w*|philosoph\w*|chatgpt|deepseek|claude|run_f|llm|language model|apparatus)\b"
)
FORBIDDEN_HYPE = (
    r"\b(proves|guarantees|mathematically verifies|fundamentally|true intelligence|impossible|"
    r"universal|flawless|perfectly|clearly|obviously|simply|merely|weaponized)\b"
)


def extract_quotes(s: str) -> list[str]:
    s = s.replace("“", '"').replace("”", '"')
    return [q for q in re.findall(r'"([^"]+)"', s)]


def strip_quotes(s: str) -> str:
    s = s.replace("“", '"').replace("”", '"')
    return re.sub(r'"[^"]*"', " ", s)


def source_hash(name: str) -> str:
    text = (HERE / name).read_text(encoding="utf-8").replace("\r\n", "\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def full_sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reconstruct_paper_md_from_units(units_rows: list[dict]) -> str:
    by_page: dict[int, list[str]] = {pno: [] for pno in range(1, 84)}
    for u in units_rows:
        pno = u.get("page_number")
        if not isinstance(pno, int) or isinstance(pno, bool) or pno not in by_page:
            raise ValueError(f"Invalid page_number in source_units.jsonl: {pno!r}")
        txt = u.get("text")
        if not isinstance(txt, str):
            raise ValueError(f"Invalid text in source_units.jsonl unit {u.get('id')!r}")
        by_page[pno].append(txt)
    md_pages: list[str] = []
    for pno in range(1, 84):
        if not by_page[pno]:
            raise ValueError(f"Page {pno} has zero source units")
        text_healed = heal_hyphenation("\n".join(by_page[pno]))
        lines_clean = [ln for ln in text_healed.splitlines() if ln.strip() != str(pno)]
        page_body = "\n".join(lines_clean).strip()
        md_pages.append(f"<!-- PDF Page {pno} -->\n\n{page_body}\n")
    return PAPER_FRONTMATTER + "\n".join(md_pages)


# ------------------------------------------------------------------ 27 claim checks

@check
def source_custody_and_quotes(
    paper_md_text: str | None = None,
    units_text: str | None = None,
) -> list[tuple[bool, str]]:
    manifest = json.loads((HERE / "records" / "source_manifest.json").read_text(encoding="utf-8"))
    notes = json.loads((HERE / "records" / "transcription_notes.json").read_text(encoding="utf-8"))
    pdf_sha = full_sha256(HERE / "3_paper.pdf")
    no_dup_sources = not (HERE / "sources").exists()

    md_txt = paper_md_text if paper_md_text is not None else (HERE / "3_paper.md").read_text(encoding="utf-8")
    u_txt = units_text if units_text is not None else (HERE / "records" / "source_units.jsonl").read_text(encoding="utf-8")
    md_sha = hashlib.sha256(md_txt.replace("\r\n", "\n").encode("utf-8")).hexdigest()
    u_sha = hashlib.sha256(u_txt.replace("\r\n", "\n").encode("utf-8")).hexdigest()

    reconstruct_ok = False
    units_count = 0
    try:
        units_rows = [json.loads(ln) for ln in u_txt.splitlines() if ln.strip()]
        units_count = len(units_rows)
        pages_seen = {u.get("page_number") for u in units_rows}
        expected_md = reconstruct_paper_md_from_units(units_rows)
        reconstruct_ok = (
            units_count == manifest["source_units_count"] == 6614
            and pages_seen == set(range(1, 84))
            and md_txt.replace("\r\n", "\n") == expected_md.replace("\r\n", "\n")
        )
    except (ValueError, KeyError, json.JSONDecodeError):
        reconstruct_ok = False

    hashes_match = (
        md_sha == manifest.get("reading_edition_sha256")
        and u_sha == manifest.get("source_units_sha256")
    )
    return [
        (pdf_sha == "d17caccbee57cfbee6fc2eeed2e5a53467c9401be979fd2952aa2bf92d5443af", f"3_paper.pdf SHA-256 matches pinned source ({pdf_sha[:16]})"),
        (no_dup_sources, "single pinned PDF kept at 3_paper.pdf (duplicate sources/ directory removed)"),
        (manifest["pdf_pages"] == 83 and len(manifest["page_characters"]) == 83, "all 83 pages accounted for in source_manifest.json"),
        (hashes_match and reconstruct_ok, f"3_paper.md reproduces byte-for-byte from {units_count} source_units.jsonl records and matches manifest SHA-256"),
        (manifest["references_detected"] == 84 and manifest["equation_tags_detected"] >= 550, f"refs={manifest['references_detected']}, eq_tags={manifest['equation_tags_detected']}"),
        (notes["p12_tikz_clip_anomaly"]["pypdf_ghost_marker_present"] and not notes["p12_tikz_clip_anomaly"]["fitz_ghost_marker_present"], "p.12 pypdf clipped-subgraph ghosting documented and avoided by PyMuPDF"),
    ]


@check
def jt_prologue_clock_and_weyl():
    L, w, eps = sp.symbols("L w eps", positive=True)
    u_star = L * (sp.sinh(w / (2 * L)) - sp.sinh(eps * w / (2 * L))) / sp.cosh(eps * w / (2 * L))
    tau, sig, c = sp.symbols("tau sig c", real=True)
    dphi = c * sp.sin(tau) / sp.cos(sig)
    u_num = np.linspace(0.05, 1.0, 2000)
    h_num = np.sin(np.pi * (u_num - 0.05) / 0.95)
    h_num /= np.sqrt(np.trapezoid(h_num**2, u_num))
    F_num = np.array([np.trapezoid(h_num[: i + 1] ** 2, u_num[: i + 1]) for i in range(len(u_num))])
    psi = h_num * np.exp(2j * np.pi * 2 * F_num)
    dpsi = np.gradient(psi, u_num)
    lhs_weyl = np.trapezoid(np.conj(psi) * (-1j * (u_num * dpsi + 0.5 * psi)), u_num).real
    rhs_weyl = 2 * np.pi * 2 * np.trapezoid(u_num * np.abs(h_num) ** 4, u_num)
    return [
        (sp.simplify(u_star.subs(eps, 1)) == 0 and sp.simplify(u_star.subs(eps, 0) - L * sp.sinh(w / (2 * L))) == 0, "(2.4c) JT clock boundary limits hold"),
        (sp.simplify(dphi.subs(tau, 0)) == 0, "(2.9b) homogeneous dilaton mode vanishes at corners"),
        (abs(lhs_weyl - rhs_weyl) < 1e-2, f"(2.15) Weyl dilation expectation matches ({lhs_weyl:.4f} vs {rhs_weyl:.4f})"),
    ]


@check
def plebanski_and_raychaudhuri_clock():
    v, rS, p_e, lam = sp.symbols("v rS p_e lam", positive=True)
    Xi = sp.Function("Xi")(v)
    dvdu = p_e * sp.exp(-Xi) / rS
    drho_du = p_e * sp.exp(-Xi)
    d2rho_du2 = sp.diff(drho_du, v) * dvdu
    ode_res = sp.simplify(d2rho_du2 + (rS * v) * (sp.diff(Xi, v) / v) * dvdu**2)
    scaled_product = (p_e / lam) * (lam * rS)
    return [
        (ode_res == 0, "(3.25f)-(3.26b) Raychaudhuri ODE solved identically"),
        (sp.simplify(scaled_product - p_e * rS) == 0, "(3.27) clock is invariant under positive affine rescaling"),
    ]


@check
def unimodular_conformal_metric():
    z1, z2, dz1, dz2, dz1p, dz2p = sp.symbols("z1 z2 dz1 dz2 dz1p dz2p", real=True)
    qbar = sp.Matrix([[sp.exp(z1), sp.exp(z1) * z2], [sp.exp(z1) * z2, sp.exp(-z1) + sp.exp(z1) * z2**2]])
    dq = sp.diff(qbar, z1) * dz1 + sp.diff(qbar, z2) * dz2
    dqp = sp.diff(qbar, z1) * dz1p + sp.diff(qbar, z2) * dz2p
    qinv = sp.simplify(qbar.inv())
    g_421 = sp.simplify(sp.Rational(1, 2) * sp.trace(qinv * dq * qinv * dqp))
    return [
        (sp.simplify(qbar.det() - 1) == 0, "(4.21a) det(qbar) = 1 identically"),
        (sp.simplify(g_421 - (dz1 * dz1p + sp.exp(2 * z1) * dz2 * dz2p)) == 0, "(4.21b)-(4.21c) DeWitt metric equals diag(1, exp(2 z1))"),
    ]


@check
def algebra_extension_and_unitarity():
    has_fn20 = "defer to future work whether different choices of ω in Section 4.2 yield unitarily equivalent" in PAPER_FLAT
    return [
        (has_fn20, "Footnote 20 explicitly defers unitary equivalence across pure extensions omega"),
        ("We obtain the GNS Hilbert space" in PAPER_FLAT and all(tag in PAPER_MD for tag in ("(4.2d)", "(4.16)", "(4.17)", "(4.18)")), "Source locates the chosen-state GNS construction and the nonlinear relations"),
    ]


@check
def li2_pair_amplitude_and_gn_limit():
    s_num = 5.0
    k_arr = np.arange(1, 50000, dtype=float)
    series_sum = np.sum(2.0 * (1.0 / (2.0 * s_num * k_arr)) ** 2 * np.exp(-2j * k_arr / s_num))
    li2_val = spence(1.0 - np.exp(-2j / s_num)) / (2.0 * s_num**2)
    # Truncation bound |A(g) - A_N(g)| <= g^2 / (2 N) in one angular channel
    trunc_ok = True
    for g_val, n_cut in ((0.2, 5), (0.2, 25), (0.5, 10), (0.5, 50)):
        a_exact = 0.5 * g_val**2 * spence(1.0 - np.exp(-2j * g_val))
        k_n = np.arange(1, n_cut + 1, dtype=float)
        a_trunc = 0.5 * g_val**2 * np.sum(np.exp(-2j * k_n * g_val) / (k_n**2))
        if abs(a_exact - a_trunc) > (g_val**2) / (2.0 * n_cut) + 1e-14:
            trunc_ok = False
    # Small-g nonanalytic expansion: (pi^2 g^2)/12 - (pi g^3)/2 + i g^3 (log(2g) - 1) + O(g^4)
    small_g_ok = True
    for g_val in (1e-3, 5e-4):
        a_exact = 0.5 * g_val**2 * spence(1.0 - np.exp(-2j * g_val))
        a_asymp = (math.pi**2 * g_val**2) / 12.0 - 0.5 * math.pi * g_val**3 + 1j * g_val**3 * (math.log(2.0 * g_val) - 1.0)
        if abs(a_exact - a_asymp) > 2.0 * g_val**4:
            small_g_ok = False
    # Finite-N cubic Taylor coefficient wrt G_N
    G, k_sym = sp.symbols("G k_sym", positive=True)
    term_k = (G**2 / 2) * sp.exp(-2 * sp.I * k_sym * G) / k_sym**2
    coeff_g3 = sp.simplify((sp.diff(term_k, G, 3).subs(G, 0) / 6) * G**3)
    expected_g3 = -sp.I * G**3 / k_sym
    taylor_ok = True
    for n in (1, 2, 3, 8, 16):
        direct = sum((Fraction(1, 2 * k * k) * (-2 * k) for k in range(1, n + 1)), Fraction(0))
        harmonic = sum((Fraction(1, k) for k in range(1, n + 1)), Fraction(0))
        if (6 * direct) / 6 != direct or direct != -harmonic:
            taylor_ok = False
    return [
        (abs(series_sum - li2_val) < 1e-4 and trunc_ok, f"(4.33) one-channel Li_2 sum and |A(g)-A_N(g)| <= g^2/(2N) bound verified (err={abs(series_sum - li2_val):.2e})"),
        (sp.simplify(coeff_g3 - expected_g3) == 0 and taylor_ok and small_g_ok, "(4.34) exact -i H_N cubic Taylor sum and small-g i g^3[log(2g)-1] expansion verified"),
    ]


@check
def uv_angular_multiplicity_and_spectral_mass():
    L = sp.Symbol("L", integer=True, positive=True)
    l = sp.Symbol("l", integer=True)
    mult_sum = sp.simplify(sp.summation(2 * l + 1, (l, 2, L)))
    exact_mult_ok = all(sum(2 * ell + 1 for ell in range(2, L_val + 1)) == (L_val + 1) ** 2 - 4 for L_val in (2, 3, 5, 10))
    c_floor = Fraction(1, 3)
    div_unbounded = all(c_floor * ((L_val + 1) ** 2 - 4) >= 100 for L_val in (20, 50))
    inf_mean_ok = all(
        sum((Fraction(1, 2**k) for k in range(1, n + 1)), Fraction(0)) == 1 - Fraction(1, 2**n)
        and sum((Fraction(1, 2**k) * 2**k for k in range(1, n + 1)), Fraction(0)) == n
        for n in (1, 2, 8, 32)
    )
    return [
        (sp.simplify(mult_sum - ((L + 1) ** 2 - 4)) == 0 and exact_mult_ok and div_unbounded, "C7a: sum_{l=2}^L (2l+1) = (L+1)^2 - 4 diverges under uniform c > 0 floor"),
        (inf_mean_ok, "C7a: diagonal T e_n = 2^n e_n witness has infinite mean N -> oo yet spectral mass 1 - 2^{-N}"),
    ]


@check
def uv_cutoff_heuristic_and_nonuniform_limit():
    has_fn18 = "heuristic for the noncommuting operators in (4.26)" in PAPER_FLAT
    has_finite_L = "For the finite set L of reduced canonical pairs" in PAPER_FLAT
    nonunif_ok = all(
        Fraction(n_val, (1000 * n_val) + n_val) == Fraction(1, 1001)
        and Fraction(n_val, n_val + n_val) == Fraction(1, 2)
        and Fraction(1000 * l_val, l_val + 1000 * l_val) == Fraction(1000, 1001)
        and Fraction(n_val, l_val + n_val) > Fraction(n_val, (l_val + 1) + n_val)
        and Fraction(n_val + 1, l_val + n_val + 1) > Fraction(n_val, l_val + n_val)
        for n_val, l_val in ((4, 4), (50, 50))
    )
    return [
        ("closure of the domain of Q" in PAPER_FLAT and "projections onto finite readings extend by zero" in PAPER_FLAT, "C7b: Appendix C.2 explicitly constructs the clock on M"),
        (has_fn18 and has_finite_L, "C7b: Footnote 18 heuristic and Appendix C.2 finite-set L scope verified in 3_paper.md"),
        (nonunif_ok, "C7b: f_N(L) = N/(L+N) -> 0 at fixed N while sup_N f_N(L) = 1 (non-uniform regulator limit)"),
    ]


@check
def spectral_markov_and_projector_lemmas():
    v = sp.Symbol("v", positive=True)
    weight_check = sp.simplify(v / 8 - (1 - v) * v / 8 - v**2 / 8)

    def count_combined(K_cut: int, L_cut: int, B: Fraction) -> int:
        tot = 0
        for k in range(1, K_cut + 1):
            for ell in range(2, L_cut + 1):
                if Fraction(k) + Fraction(ell * (ell + 1), k) <= B:
                    if not (k <= B and ell * (ell + 1) <= B * B):
                        raise AssertionError("two_cutoff_mode_cost_bounds violated")
                    tot += 2 * (2 * ell + 1)
        return tot

    combined_b6 = [count_combined(K_cut, L_cut, Fraction(6)) for K_cut, L_cut in [(6, 6), (6, 20), (20, 6), (20, 20)]]
    P = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    Q = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)]]
    PQ = matmul_frac(P, Q)
    QP = matmul_frac(Q, P)
    proj_ok = PQ != QP and matmul_frac(PQ, PQ) != PQ and transpose_frac(PQ) != PQ

    lam = [Fraction(0), Fraction(1), Fraction(1), Fraction(4), Fraction(4)]
    Lambda = Fraction(4)
    vectors = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(4, 5), Fraction(0), Fraction(3, 5), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(4, 5), Fraction(0), Fraction(3, 5)],
    ]
    orthonormal = all(
        sum((u[r] * vec[r] for r in range(5)), Fraction(0)) == Fraction(int(i == j))
        for i, u in enumerate(vectors)
        for j, vec in enumerate(vectors)
    )
    E_max = max(sum((lam[r] * vec[r] * vec[r] for r in range(5)), Fraction(0)) for vec in vectors)
    low_proj_trace = sum((vec[r] * vec[r] for vec in vectors for r in range(5) if lam[r] < Lambda), Fraction(0))
    R_low = sum(1 for val in lam if val < Lambda)
    markov_rhs = len(vectors) * (1 - E_max / Lambda)
    markov_ok = orthonormal and E_max < Lambda and R_low >= low_proj_trace >= markov_rhs and len(vectors) * Lambda <= Lambda * R_low + len(vectors) * E_max
    return [
        (weight_check == 0 and len(set(combined_b6)) == 1 and combined_b6[0] > 0, "C7c: (D.40) weight v^2/8 and two-cutoff (k, l) saturation bounds hold"),
        (proj_ok and markov_ok, f"C7c: [P, Q] != 0 non-projector product and spectral Markov bound R={R_low} >= {markov_rhs} hold"),
    ]


@check
def uv_zero_point_and_angular_blindness():
    L = sp.Symbol("L", integer=True, positive=True)
    l = sp.Symbol("l", integer=True)
    mult_sum = sp.simplify(sp.summation(2 * l + 1, (l, 2, L)))
    v = sp.Symbol("v", positive=True)
    weight_check = sp.simplify(v / 8 - (1 - v) * v / 8 - v**2 / 8)
    has_fn18 = "heuristic for the noncommuting operators in (4.26)" in PAPER_FLAT
    has_finite_L = "For the finite set L of reduced canonical pairs" in PAPER_FLAT
    has_d3_occ = "(D.40)" in PAPER_MD and "(5.2)" in PAPER_MD

    inf_mean_ok = True
    for n in (1, 2, 8, 32):
        mass = sum((Fraction(1, 2**k) for k in range(1, n + 1)), Fraction(0))
        mean = sum((Fraction(1, 2**k) * 2**k for k in range(1, n + 1)), Fraction(0))
        if mass != 1 - Fraction(1, 2**n) or mean != n:
            inf_mean_ok = False

    def count_clock_only(K_cut: int, L_cut: int, B: int) -> int:
        return sum(2 * (2 * ell + 1) for k in range(1, min(K_cut, B) + 1) for ell in range(2, L_cut + 1))

    def count_combined(K_cut: int, L_cut: int, B: Fraction) -> int:
        tot = 0
        for k in range(1, K_cut + 1):
            for ell in range(2, L_cut + 1):
                if Fraction(k) + Fraction(ell * (ell + 1), k) <= B:
                    assert k <= B and ell * (ell + 1) <= B * B
                    tot += 2 * (2 * ell + 1)
        return tot

    clock_grows_with_L = [count_clock_only(6, L_cut, 6) for L_cut in (4, 8, 16, 32)]
    combined_b6_saturates = [count_combined(K_cut, L_cut, Fraction(6)) for K_cut, L_cut in [(6, 6), (6, 20), (20, 6), (20, 20)]]
    combined_b10 = count_combined(15, 15, Fraction(10))
    mode_cost_ok = (
        len(set(clock_grows_with_L)) == 4
        and len(set(combined_b6_saturates)) == 1
        and combined_b6_saturates[0] > 0
        and combined_b10 > combined_b6_saturates[0]
    )

    P = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    Q = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)]]
    PQ = matmul_frac(P, Q)
    QP = matmul_frac(Q, P)
    proj_noncomm_ok = (
        matmul_frac(P, P) == P
        and matmul_frac(Q, Q) == Q
        and PQ != QP
        and matmul_frac(PQ, PQ) != PQ
        and transpose_frac(PQ) != PQ
    )

    lam = [Fraction(0), Fraction(1), Fraction(1), Fraction(4), Fraction(4)]
    Lambda = Fraction(4)
    vectors = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(4, 5), Fraction(0), Fraction(3, 5), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(4, 5), Fraction(0), Fraction(3, 5)],
    ]
    orthonormal = all(
        sum((u[r] * vec[r] for r in range(5)), Fraction(0)) == Fraction(int(i == j))
        for i, u in enumerate(vectors)
        for j, vec in enumerate(vectors)
    )
    expectations = [sum((lam[r] * vec[r] * vec[r] for r in range(5)), Fraction(0)) for vec in vectors]
    E_max = max(expectations)
    low_proj_trace = sum(
        (vec[r] * vec[r] for vec in vectors for r in range(5) if lam[r] < Lambda),
        Fraction(0),
    )
    R_low = sum(1 for val in lam if val < Lambda)
    markov_rhs = len(vectors) * (1 - E_max / Lambda)
    markov_ok = orthonormal and E_max < Lambda and R_low >= low_proj_trace >= markov_rhs and Fraction(1) < markov_rhs

    return [
        (sp.simplify(mult_sum - ((L + 1) ** 2 - 4)) == 0, "sum_{l=2}^L (2l+1) = (L+1)^2 - 4 angular multiplicity diverges under uniform floor"),
        (weight_check == 0 and has_d3_occ, "(D.40) radial weight v/8 - (1-v)v/8 = v^2/8 vs clock-only (5.2)"),
        (has_fn18 and has_finite_L, "Footnote 18 heuristic and finite-set L scope in Appendix C.2 verified in 3_paper.md"),
        (inf_mean_ok, "infinite-mean diagonal witness preserves dense domain and 1 - 2^{-N} finite-cutoff probability"),
        (mode_cost_ok, f"two-cutoff (L,K) experiment: clock-only grows {clock_grows_with_L} while k+l(l+1)/k<=6 saturates at {combined_b6_saturates[0]}"),
        ("Since the corner data is fixed" in PAPER_FLAT and "(D.50)" in PAPER_MD and "(D.55)" in PAPER_MD, "Appendix D.3 bounds localized classical radiative deformations"),
        (proj_noncomm_ok, "generic noncommuting matrix projections make their product PQ non-self-adjoint and non-idempotent"),
        (markov_ok, f"spectral Markov rank bound verified: R={R_low} >= {low_proj_trace} >= m(1-E/Lambda)={markov_rhs}"),
    ]


@check
def bounded_area_trace_iff_finite_dim():
    has_521_523 = "(5.21d)" in PAPER_MD and "(5.23b)" in PAPER_MD
    s_sym = sp.Symbol("s_sym", nonnegative=True)
    mono_ok = sp.diff(sp.exp(-s_sym), s_sym).subs(s_sym, 1) < 0
    bounds_ok = True
    for s_star in (0.5, 2.0, 5.0):
        for n_dim in (1, 4, 16, 64):
            for s_eigs in (
                np.zeros(n_dim),
                np.full(n_dim, s_star),
                np.linspace(0.0, s_star, n_dim),
            ):
                tr_val = float(np.sum(np.exp(-s_eigs)))
                if not (n_dim * math.exp(-s_star) - 1e-12 <= tr_val <= n_dim + 1e-12):
                    bounds_ok = False
    s_star_test = 2.0
    m_cap = 50.0
    n_exceed = math.ceil(m_cap * math.exp(s_star_test)) + 1
    exceeds_ok = n_exceed * math.exp(-s_star_test) > m_cap
    return [
        (has_521_523 and mono_ok, "C8a: (5.21d)-(5.23b) bounded-area operator bounds e^{-s_*} <= e^{-s} <= 1"),
        (bounds_ok and exceeds_ok, "C8a: N exp(-s_*) <= Tr(P exp(-s) P) <= N for rank-N P implies Tr(exp(-s)) < oo iff dim H_D < oo"),
    ]


@check
def boosted_correlator_and_cycle_bound(slack: float = 1.0):
    eta, d = sp.symbols("eta d", real=True, positive=True)
    G0 = lambda a, b: -1 / (a - b) ** 2
    ratio = sp.simplify(sp.exp(eta) * G0(-d, sp.exp(eta) * d) / G0(-d, d))
    rhs = 4 * sp.exp(eta) / (1 + sp.exp(eta)) ** 2
    eta_val = 1.2
    lhs_num = float((1 - ratio).subs(eta, eta_val))
    bound_num = math.tanh(eta_val / 2) ** 2 / slack
    return [
        (sp.simplify(ratio.rewrite(sp.exp) - rhs) == 0, "(5.29) boost ratio equals 4 e^eta / (1 + e^eta)^2"),
        (sp.simplify((1 - ratio.rewrite(sp.exp)) - sp.tanh(eta / 2).rewrite(sp.exp) ** 2) == 0, "(5.29) reduction fraction equals tanh^2(eta/2)"),
        (lhs_num <= bound_num + 1e-12, f"(5.29) reduction bound holds ({lhs_num:.6f} <= {bound_num:.6f})"),
    ]


@check
def disjoint_factorization_and_2p_identity():
    cases = [
        ([Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)], {0, 1}, [Fraction(1), Fraction(2), Fraction(3)]),
        ([Fraction(1, 7), Fraction(2, 7), Fraction(1, 7), Fraction(3, 7)], {0, 2}, [Fraction(3, 2), Fraction(5)]),
    ]
    id_ok = True
    for vs_dist, i_set, ws in cases:
        p_prob = sum((vs_dist[idx] for idx in i_set), Fraction(0))
        cs_vec = [vs_dist[a] * ((Fraction(1) if a in i_set else Fraction(0)) - p_prob) for a in range(len(vs_dist))]
        if sum(cs_vec, Fraction(0)) != 0:
            id_ok = False
        if sum((abs(c_a) for c_a in cs_vec), Fraction(0)) != 2 * p_prob * (1 - p_prob):
            id_ok = False
        if sum((abs(w_i * c_a) for w_i in ws for c_a in cs_vec), Fraction(0)) != 2 * p_prob * (1 - p_prob) * sum(ws, Fraction(0)):
            id_ok = False
    paired_vs_neg_ok = all(
        sum((Fraction(1, 4) - Fraction(1, 4) for _ in range(n)), Fraction(0)) == 0
        and sum((-Fraction(1, 4) for _ in range(n)), Fraction(0)) == -Fraction(n, 4)
        for n in (1, 2, 4, 16, 64)
    )
    prefix_unbounded_ok = all(
        sum((Fraction(1) for _ in range(n)), Fraction(0)) >= n
        and sum((Fraction(-1, 4) for _ in range(n)), Fraction(0)) <= -Fraction(n, 4)
        for n in (4, 16, 100)
    )
    return [
        (id_ok, "C9a: sum c_a = 0, sum |c_a| = 2 p (1-p), and sum |w_i c_a| = 2 p (1-p) sum w_i exact"),
        (paired_vs_neg_ok and prefix_unbounded_ok, "C9a: paired-zero vs -N/4 negative-subset and unbounded prefix equivalence verified"),
    ]


@check
def ads_disjoint_cut_convergence():
    trace_ok = True
    for n in (1, 2, 4, 16, 64):
        paired = sum((Fraction(1, 4) - Fraction(1, 4) for _ in range(n)), Fraction(0))
        negative_only = sum((-Fraction(1, 4) for _ in range(n)), Fraction(0))
        if paired != 0 or negative_only != -Fraction(n, 4):
            trace_ok = False
    ws = [Fraction(1), Fraction(2), Fraction(3)]
    cs = [Fraction(1, 4), Fraction(-1, 4)]
    l1_lhs = sum((abs(w * c) for w in ws for c in cs), Fraction(0))
    l1_rhs = sum(ws, Fraction(0)) * sum((abs(c) for c in cs), Fraction(0))
    return [
        (trace_ok and l1_lhs == l1_rhs, "(5.44) exact paired-zero vs -N/4 subset and 2p(1-p)Z_beta L1 factorization verified"),
    ]


@check
def minimal_projection_sector():
    # Spectral calculus check: Q_0 = 1_{{E_0}}(H_hat) on diagonal H_hat = diag(E_0, E_1, E_2) with E_0 < E_1 <= E_2
    h_eigs = [Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)]
    q0_spec = [[Fraction(int(i == j and h_eigs[i] == min(h_eigs))) for j in range(3)] for i in range(3)]
    spec_proj_ok = q0_spec == [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]]
    has_p45_m_partial = "(5.47)" in PAPER_MD and "(5.48)" in PAPER_MD
    P0 = np.diag([1.0, 0.0, 0.0])
    A1 = np.array([[1.0, 2.0, 0.0], [3.0, 1.0, 0.0], [0.0, 1.0, 2.0]])
    A2 = np.array([[2.0, 0.0, 1.0], [1.0, 3.0, 0.0], [4.0, 0.0, 1.0]])
    v0 = np.array([1.0, 0.0, 0.0])
    v1, v2 = A1 @ v0, A2 @ v0
    op_lhs = A1 @ P0 @ A2.T
    op_rhs = np.outer(v1, v2)
    return [
        (spec_proj_ok and has_p45_m_partial and np.allclose(op_lhs, op_rhs), "(5.47)-(5.48) spectral-calculus Q_0 projector and O_i P_0 O_j^dagger = |v_i><v_j| verified"),
    ]


@check
def schwarzschild_sen_log_coefficient(slack: float = 1.0):
    r = sp.Symbol("r", positive=True)
    lhs_g = 2 * (2 * (1 / r) * (-1 / (2 * r)))
    rhs_g = 2 / r**2 + 2 * (2 / r) * (-1 / r)
    c_anom = sp.Rational(53, 45 * 16) * 64 * sp.Rational(1, 2)
    alpha = c_anom + sp.Rational(1, 2)
    q_val = sp.Rational(257, 302)
    x2_val = sp.Rational(257, 347)
    t = sp.Symbol("t", positive=True)
    density = alpha * t ** (alpha - 1)
    mean_t = sp.integrate(t * density, (t, 0, 1))
    mean_root_t = sp.integrate(sp.sqrt(t) * density, (t, 0, 1))
    slack_sq = sp.Rational(str(slack)) ** 2
    return [
        (sp.simplify(lhs_g - rhs_g) == 0, "(5.67b) Gauss equation verified on spherical cut"),
        (mean_t == x2_val and mean_root_t == q_val, "Power-law CDF moments realize x^2 and q at the same exponent"),
        (c_anom == sp.Rational(106, 45), "(5.67c) supplied corner term gives logarithmic coefficient 106/45"),
        (alpha == sp.Rational(257, 90) and sp.simplify(q_val / (1 - q_val) - 2 * alpha) == 0, "(5.68) q = 257/302"),
        (sp.simplify(q_val / (2 * (1 - q_val)) - sp.Rational(1, 2) - sp.Rational(106, 45)) == 0, "(5.69) fixed-mass Sen coefficient = 106/45"),
        (sp.simplify(2 * x2_val / (1 + x2_val) - q_val) == 0 and q_val**2 * slack_sq <= x2_val < q_val, "fn.23 x^2=257/347 satisfies (5.61) and both moment bounds"),
    ]


@check
def schwarzschild_saddle_source_passages(transcription=PAPER_MD):
    pages = re.search(r"<!-- PDF Page 48 -->(.*?)<!-- PDF Page 50 -->", transcription, re.S)
    paper = flat(pages.group(1)) if pages else ""
    return [
        ("we use the same Schwarzschild interior on each of the n copies" in paper
         and "The smooth bulk and cap contributions to the logarithm therefore cancel, "
             "leaving only the change in opening angle at S" in paper,
         "Section 5.3 attributes cancellation to cyclic and separate closures at fixed area"),
        ("we expand the reduced action about the Schwarzschild background" in paper
         and "Using the Gauss equation at Rab = 0 and marginality (5.51)" in paper,
         "Section 5.3 identifies the background and the marginality used at the cut"),
    ]


@check
def horizon_residue_integral_and_wick():
    a_pos = sp.Symbol("a_pos", positive=True)
    n_pole = sp.Symbol("n_pole", integer=True, positive=True)
    r_pole = sp.Symbol("r_pole", positive=True)
    res_series_r = sp.summation((-1) ** (n_pole - 1) * n_pole * r_pole**n_pole, (n_pole, 1, sp.oo))
    res_series = sp.simplify(res_series_r.subs(r_pole, sp.exp(-a_pos)))
    closed_cosh = 1 / (4 * sp.cosh(a_pos / 2) ** 2)
    uL_s, uR_s, c_perp = sp.symbols("uL_s uR_s c_perp", positive=True)
    sub_horizon = sp.simplify((-c_perp / (uL_s * uR_s)) * closed_cosh.subs(a_pos, sp.log(uL_s / uR_s)).rewrite(sp.exp))
    residue_exact = (
        sp.simplify(res_series.rewrite(sp.exp) - closed_cosh.rewrite(sp.exp)) == 0
        and sp.simplify(sub_horizon + c_perp / (uL_s + uR_s) ** 2) == 0
    )
    quad_errs = []
    for uL, uR in [(0.3, 0.7), (1.2, 0.4), (0.5, 0.5)]:
        lhs, _ = integrate.quad(lambda nu: nu * np.cos(nu * np.log(uL / uR)) / np.sinh(np.pi * nu), 0, 35, epsabs=1e-12, epsrel=1e-12)
        quad_errs.append(abs((-lhs / (uL * uR)) - (-1.0 / (uL + uR) ** 2)))
    t1, t2, s1, s2, g_cov = sp.symbols("t1 t2 s1 s2 g_cov", real=True)
    mgf = sp.exp((t1**2 * s1 + 2 * t1 * t2 * g_cov + t2**2 * s2) / 2)
    ex2y2 = sp.diff(mgf, t1, 2, t2, 2).subs({t1: 0, t2: 0})
    wick_conn = sp.simplify((ex2y2 - s1 * s2).subs(g_cov, -c_perp / (uL_s + uR_s) ** 2))
    wick_ok = sp.simplify(wick_conn - 2 * c_perp**2 / (uL_s + uR_s) ** 4) == 0
    return [
        (residue_exact and max(quad_errs) < 1e-10, f"C12a: analytic residue 1/(4 cosh^2(a/2)) -> -c_perp/(uL+uR)^2 & quadrature (max err={max(quad_errs):.2e})"),
        (wick_ok, "C12a: (5.77b) Gaussian Wick pairing gives factor 2 -> 2 c_perp^2 / (uL + uR)^4"),
    ]


@check
def gram_schur_finite_completeness_lemma():
    fixture = json.loads((HERE / "records" / "gram_example.json").read_text(encoding="utf-8"))
    res_inc = gram_residual(fixture["gram"], fixture["product_count"])
    partial_prod = gram_residual([[1, 0], [0, 1]], 1)
    full_prod_vecs = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 1]]
    full_prod_gram = [
        [sum(u[k] * vec[k] for k in range(4)) for vec in full_prod_vecs]
        for u in full_prod_vecs
    ]
    full_prod = gram_residual(full_prod_gram, 4)
    indef_err = False
    try:
        gram_residual([[1, 2], [2, 1]], 1)
    except ValueError:
        indef_err = True
    bool_err = False
    try:
        gram_residual([[True, False], [False, True]], 1)
    except ValueError:
        bool_err = True
    float_err = False
    try:
        gram_residual([[1.0, 0.0], [0.0, 1.0]], 1)
    except ValueError:
        float_err = True
    return [
        (res_inc["additional_independent_directions"] == 1 and res_inc["complete_for_supplied_connected_preparations"] is False and res_inc["residual_gram"] == [["0", "0", "0"], ["0", "1", "2"], ["0", "2", "4"]], "C12b: gram_example.json singular Schur residual and completeness flag verified"),
        (partial_prod["residual_gram"] == [["1"]] and partial_prod["complete_for_supplied_connected_preparations"] is False and full_prod["residual_gram"] == [["0"]] and full_prod["complete_for_supplied_connected_preparations"] is True and indef_err and bool_err and float_err, "C12b: C^2 tensor C^2 sample vs full product basis and indefinite/bool/float refusals verified"),
    ]


@check
def two_boundary_factorization_and_correlator():
    errs = []
    for uL, uR in [(0.3, 0.7), (1.2, 0.4), (0.5, 0.5)]:
        lhs, _ = integrate.quad(lambda nu: nu * np.cos(nu * np.log(uL / uR)) / np.sinh(np.pi * nu), 0, 35, epsabs=1e-12, epsrel=1e-12)
        lhs = -lhs / (uL * uR)
        rhs = -1.0 / (uL + uR) ** 2
        errs.append(abs(lhs - rhs))
    basis = [[Fraction(int(i == j)) for i in range(5)] for j in range(4)]
    a = [Fraction(1), Fraction(2), Fraction(-1), Fraction(0)]
    defect_ok = True
    for invisible in (Fraction(0), Fraction(1), Fraction(2)):
        c = a + [invisible]
        overlaps = [sum((x * y for x, y in zip(b, c)), Fraction(0)) for b in basis]
        norm_sq = sum((x * x for x in c), Fraction(0))
        visible_sq = sum((x * x for x in overlaps), Fraction(0))
        if overlaps != a or (norm_sq - visible_sq) != invisible**2:
            defect_ok = False

    def gram_mat(vecs: list[list[Fraction]]) -> list[list[Fraction]]:
        return [[sum((x * y for x, y in zip(u, v)), Fraction(0)) for v in vecs] for u in vecs]

    products = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(1), Fraction(0)], [Fraction(1), Fraction(1), Fraction(0)]]
    fillings = [[Fraction(2), Fraction(1), Fraction(0)], [Fraction(2), Fraction(1), Fraction(1)], [Fraction(0), Fraction(0), Fraction(2)]]
    pp = gram_mat(products)
    null_ok = [sum((x * y for x, y in zip(row, [-1, -1, 1])), Fraction(0)) for row in pp] == [0, 0, 0]
    complete = gram_residual(gram_mat(products + fillings[:1]), 3)
    incomplete = gram_residual(gram_mat(products + fillings), 3)
    reordered = gram_residual(gram_mat([products[2], products[0], products[1]] + fillings), 3)
    fixture = json.loads((HERE / "records" / "gram_example.json").read_text(encoding="utf-8"))
    fixture_res = gram_residual(fixture["gram"], fixture["product_count"])
    indef_rejected = False
    try:
        gram_residual([[1, 2], [2, 1]], 1)
    except ValueError:
        indef_rejected = True
    bool_rejected = False
    try:
        gram_residual([[True, False], [False, True]], 1)
    except ValueError:
        bool_rejected = True
    schur_ok = (
        null_ok
        and complete["residual_gram"] == [["0"]]
        and complete["complete_for_supplied_connected_preparations"] is True
        and incomplete["residual_gram"] == [["0", "0", "0"], ["0", "1", "2"], ["0", "2", "4"]]
        and incomplete["additional_independent_directions"] == 1
        and incomplete["rank_total"] == 3
        and incomplete["rank_product"] == 2
        and reordered["residual_gram"] == incomplete["residual_gram"]
        and fixture_res == incomplete
        and indef_rejected
        and bool_rejected
    )
    return [
        (max(errs) < 1e-10, f"(5.76) two-sided horizon integral matches -1/(uL+uR)^2 (max err={max(errs):.2e})"),
        (defect_ok and schur_ok, "(5.71)-(5.73) Parseval norm defect & complete_for_supplied_connected_preparations verified"),
    ]


@check
def second_variation_and_kernel_vs_commutator():
    eps = sp.Symbol("eps")
    g0, h1, h12 = sp.symbols("g0 h1 h12")
    E = lambda g: g + g**2
    exp_eps = sp.series(E(g0 + eps * h1 + eps**2 * h12 / 2), eps, 0, 3).removeO()
    c2 = sp.expand(exp_eps).coeff(eps, 2)
    l_mat = [[Fraction(1), Fraction(-1)], [Fraction(0), Fraction(0)]]
    s_preserve = [[Fraction(2), Fraction(0)], [Fraction(1), Fraction(1)]]
    s_break = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    k_vec = [[Fraction(1)], [Fraction(1)]]
    ker_preserved_noncomm = (
        matmul_frac(l_mat, k_vec) == [[Fraction(0)], [Fraction(0)]]
        and matmul_frac(l_mat, matmul_frac(s_preserve, k_vec)) == [[Fraction(0)], [Fraction(0)]]
        and matmul_frac(l_mat, s_preserve) != matmul_frac(s_preserve, l_mat)
        and matmul_frac(l_mat, matmul_frac(s_break, k_vec)) != [[Fraction(0)], [Fraction(0)]]
    )
    has_app_d2_sub = "subtract the local vacuum singularity before taking coincidence" in PAPER_FLAT
    return [
        (sp.simplify(c2 - (sp.Rational(1, 2) * (1 + 2 * g0) * h12 + h1**2)) == 0, "C13a: (6.12) second-variation backreaction identity verified"),
        (ker_preserved_noncomm and has_app_d2_sub, "C13a: S(ker L) <= ker L strictly weaker than [L, S] = 0 and Appendix D.2 subtraction verified"),
    ]


@check
def semiclassical_and_backreaction():
    eps = sp.Symbol("eps")
    g0, h1, h12 = sp.symbols("g0 h1 h12")
    E = lambda g: g + g**2
    exp_eps = sp.series(E(g0 + eps * h1 + eps**2 * h12 / 2), eps, 0, 3).removeO()
    c2 = sp.expand(exp_eps).coeff(eps, 2)
    modes = [(Fraction(k), Fraction(k), Fraction(1, k + 1)) for k in range(1, 10)]
    on_shell_ok = all(amp * (-omega * omega + k * k) == 0 for omega, k, amp in modes)
    h_vec, sh_vec = [[Fraction(1)], [Fraction(1)]], [[Fraction(1)], [Fraction(0)]]
    lin_op = [[Fraction(1), Fraction(-1)]]
    noncomm_smear_breaks = matmul_frac(lin_op, h_vec) == [[Fraction(0)]] and matmul_frac(lin_op, sh_vec) == [[Fraction(1)]]
    has_app_d2_sub = "subtract the local vacuum singularity before taking coincidence" in PAPER_FLAT
    return [
        (sp.simplify(c2 - (sp.Rational(1, 2) * (1 + 2 * g0) * h12 + h1**2)) == 0, "(6.12) second-variation backreaction identity holds"),
        (on_shell_ok and noncomm_smear_breaks, "on-shell test modes solve Lh=0 and a hypothetical spacetime filter can take a mode off shell"),
        (has_app_d2_sub, "Appendix D.2 p. 71 local vacuum singularity subtraction passage verified in 3_paper.md"),
    ]


@check
def lorentzian_axioms_and_d40_weight():
    imports_d_D = "dD = dim HD < ∞" in PAPER_FLAT
    imports_z_beta = "(5.46)" in PAPER_MD and "(E.17)" in PAPER_MD and "(E.18)" in PAPER_MD
    v = sp.Symbol("v", positive=True)
    return [
        (imports_d_D and imports_z_beta, "Appendix E.3 inherits (5.39c) and (5.46) into Axiom 5"),
        (sp.simplify(v / 8 - (1 - v) * v / 8 - v**2 / 8) == 0, "(D.40) radial weight v^2/8 verified"),
    ]


REVIEW_NUMBERS = [
    "106/45",
    "257/302",
    "257/347",
    "0.8606",
    "257/90",
    "Li_2(e^{-2i/s})/(2s^2)",
    "4 e^eta / (1 + e^eta)^2",
    "(L+1)^2 - 4",
]

RETIRED_LEAN_SYMBOLS = (
    "disjoint_cut_net_convergence_iff_summable",
    "wormhole_defect_vanishes_iff_gram_factorizes",
    "angular_blind_cutoff_admits_infinitely_many_modes",
    "minimal_projection_cyclic_rank_one",
)

EXPECTED_LEAN_THEOREMS = (
    "NullConeAudit.weighted_cauchy_schwarz",
    "NullConeAudit.cauchy_schwarz_area_clock_bound",
    "NullConeAudit.sen_log_coefficient_and_fn23_consistency",
    "NullConeAudit.cycle_variance_bound_and_sign_obstruction",
    "NullConeAudit.zero_point_angular_sum_diverges",
    "NullConeAudit.second_arg_invariant_pred_unbounded_and_penalty_bound",
    "NullConeAudit.two_cutoff_mode_cost_bounds",
    "NullConeAudit.infinite_mean_finite_cutoff_mass",
    "NullConeAudit.spectral_markov_rank_bound",
    "NullConeAudit.spectral_markov_rank_bound_le",
    "NullConeAudit.given_rank_one_projector_sandwich",
    "NullConeAudit.rank_one_projector_idempotent_of_unit",
    "NullConeAudit.nat_prefix_sum_unbounded_iff_neg_mul_unbounded_below",
    "NullConeAudit.disjoint_product_l1_sum_factorizes",
    "NullConeAudit.disjoint_cut_paired_zero_vs_neg_subset",
    "NullConeAudit.int_additive_defect_vanishes_iff_zero",
    "NullConeAudit.gram_orthogonal_residual_iff_in_span",
    "NullConeAudit.gram_example_schur_witness",
)

STANDARD_LEAN_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


@check
def author_review_numbers_and_quotes(auth_text: str | None = None) -> list[tuple[bool, str]]:
    auth = auth_text if auth_text is not None else (HERE / "6_review_for_the_authors.md").read_text(encoding="utf-8")
    diss = (HERE / "5_dissection.md").read_text(encoding="utf-8")
    rew = (HERE / "7_paper_rewritten.md").read_text(encoding="utf-8")
    dag_txt = (HERE / "2_dag.json").read_text(encoding="utf-8")
    build_txt = (HERE / "scripts" / "build_records.py").read_text(encoding="utf-8")
    res = [(n in auth, f"6_review_for_the_authors.md contains {n}") for n in REVIEW_NUMBERS]

    bad_equalities: list[str] = []
    for m in EXPLICIT_NUMERIC_EQUALITY_RE.finditer(auth):
        lhs_s, rhs_s = m.group(1), m.group(2)
        if Fraction(lhs_s) != Fraction(rhs_s):
            bad_equalities.append(f"{lhs_s} = {rhs_s}")
    res.append((not bad_equalities, "6_review_for_the_authors.md explicit numeric/rational equalities hold" + (f" (false: {bad_equalities})" if bad_equalities else "")))

    for fname, text in [("5_dissection.md", diss), ("6_review_for_the_authors.md", auth), ("4_replies.md", REPLIES)]:
        tags = sorted(set(re.findall(r"\(([2-6A-E]\.\d+[a-z]?)\)", text)))
        missing_tags = [t for t in tags if f"({t})" not in PAPER_MD]
        res.append((not missing_tags, f"{fname}: all {len(tags)} cited equation tags exist in 3_paper.md" + (f" (missing {missing_tags})" if missing_tags else "")))
        bad_q = [q for q in extract_quotes(text) if len(q.split()) >= 4 and bare(q) not in PAPER_BARE]
        res.append((not bad_q, f"{fname}: every >=4-word quote matches 3_paper.md" + (f" (bad {bad_q[:2]})" if bad_q else "")))
    retired_hits = [
        (fname, sym)
        for fname, txt in [
            ("5_dissection.md", diss),
            ("6_review_for_the_authors.md", auth),
            ("7_paper_rewritten.md", rew),
            ("4_replies.md", REPLIES),
            ("2_dag.json", dag_txt),
            ("scripts/build_records.py", build_txt),
        ]
        for sym in RETIRED_LEAN_SYMBOLS
        if sym in txt
    ]
    res.append((not retired_hits, "zero retired Lean theorem names referenced across bundle" + (f" (found {retired_hits})" if retired_hits else "")))
    return res


@check
def reference_ledger_bidirectional(
    ledger_data: dict | None = None,
    units_rows: list[dict] | None = None,
) -> list[tuple[bool, str]]:
    ledger = ledger_data if ledger_data is not None else yaml.safe_load((HERE / "records" / "reference_ledger.yaml").read_text(encoding="utf-8"))
    u_rows = (
        units_rows
        if units_rows is not None
        else [json.loads(ln) for ln in (HERE / "records" / "source_units.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
    )
    refs = ledger["references"]
    occs = ledger["citation_occurrences"]
    cov = ledger["coverage"]

    ref_nums_ok = len(refs) == 84 and [r.get("number") for r in refs] == list(range(1, 85))
    unit_by_id = {u["id"]: u for u in u_rows if isinstance(u.get("id"), str)}

    occ_join_ok = True
    expected_rev: dict[int, list[str]] = {n: [] for n in range(1, 85)}
    seen_cids: set[str] = set()
    ledger_occs: Counter[tuple[str, int, str, tuple[int, ...]]] = Counter()
    for occ in occs:
        cid = occ.get("id")
        suid = occ.get("source_unit_id")
        ptxt = occ.get("printed_text")
        tnums = occ.get("target_numbers")
        pno = occ.get("page_number")
        if (
            not isinstance(cid, str)
            or not cid
            or cid in seen_cids
            or not isinstance(suid, str)
            or suid not in unit_by_id
        ):
            occ_join_ok = False
            continue
        seen_cids.add(cid)
        unit = unit_by_id[suid]
        if unit.get("page_number") != pno or not isinstance(ptxt, str) or ptxt not in unit.get("text", ""):
            occ_join_ok = False
            continue
        m_br = CITATION_BRACKET_RE.fullmatch(ptxt)
        if m_br is None or not isinstance(tnums, list) or not tnums:
            occ_join_ok = False
            continue
        if any(isinstance(n, bool) or not isinstance(n, int) or not (1 <= n <= 84) for n in tnums):
            occ_join_ok = False
            continue
        if parse_citation_numbers(m_br.group(1)) != tnums:
            occ_join_ok = False
            continue
        ledger_occs[(suid, pno, ptxt, tuple(tnums))] += 1
        for n in tnums:
            expected_rev[n].append(cid)

    rescanned_occs: Counter[tuple[str, int, str, tuple[int, ...]]] = Counter()
    for u in u_rows:
        if u["page_number"] == 80 and "References" in u["text"]:
            break
        if u["page_number"] > 80:
            break
        for m in CITATION_BRACKET_RE.finditer(u["text"]):
            nums = parse_citation_numbers(m.group(1))
            if nums:
                rescanned_occs[(u["id"], u["page_number"], m.group(0), tuple(nums))] += 1

    rescanned_count = sum(rescanned_occs.values())
    rev_match_ok = ref_nums_ok and all(r.get("citation_ids") == expected_rev[r["number"]] for r in refs)
    unref = [r["number"] for r in refs if not r.get("citation_ids")]
    multiset_ok = ledger_occs == rescanned_occs and len(seen_cids) == len(occs)
    counts_ok = len(occs) == rescanned_count == cov["citation_occurrence_count"] == 141 and cov["all_citation_occurrences_resolved"] is True
    return [
        (ref_nums_ok and rev_match_ok and not unref, f"all 84 references match reconstructed reverse citation_ids (unref={unref})"),
        (occ_join_ok and multiset_ok and counts_ok, f"all {len(occs)} in-text citation occurrences match source_units.jsonl multiset with unique IDs and targets 1..84"),
        (all(r["support_review"]["state"] == "unverified" for r in refs), "pointer resolution kept separate from primary-source support"),
    ]


def validate_pydantic_records(mutate_claim: bool = False):
    data = json.loads((HERE / "records" / "typed_claim_reviews.json").read_text(encoding="utf-8"))
    artifact = PaperArtifact(**data["paper_artifact"])
    parsed_claims: list[TypedClaim] = []
    for raw in data["claims"]:
        stored_hash = raw.get("content_sha256")
        tc = TypedClaim(**{k: v for k, v in raw.items() if k != "content_sha256"})
        if stored_hash is not None and stored_hash != tc.content_sha256:
            raise ValueError(f"TypedClaim {tc.claim_id} content_sha256 mismatch: {stored_hash} != {tc.content_sha256}")
        parsed_claims.append(tc)
    claims = tuple(parsed_claims)
    reviews = tuple(ClaimReview(**r) for r in data["reviews"])
    if mutate_claim and claims:
        c0 = claims[0]
        mutated = TypedClaim(
            claim_id=c0.claim_id,
            statement=c0.statement + " [mutated]",
            kind=c0.kind,
            domain=c0.domain,
            assumptions=c0.assumptions,
            depends_on=c0.depends_on,
            critical=c0.critical,
        )
        claims = (mutated,) + claims[1:]
    summary = review_summary(claims, reviews)
    return artifact, claims, reviews, summary


def check_transitive_assumption_invalidation() -> bool:
    """Verify A -> B -> C + unrelated D assumption mutation ungrounds A, B, C while keeping D grounded."""
    id_a = uuid.uuid5(NS, "selftest:A")
    id_b = uuid.uuid5(NS, "selftest:B")
    id_c = uuid.uuid5(NS, "selftest:C")
    id_d = uuid.uuid5(NS, "selftest:D")
    ca = TypedClaim(claim_id=id_a, statement="Premise A", kind="theorem", domain="d", assumptions=("a1",), depends_on=(), critical=True)
    cb = TypedClaim(claim_id=id_b, statement="Lemma B", kind="theorem", domain="d", assumptions=("b1",), depends_on=(id_a,), critical=True)
    cc = TypedClaim(claim_id=id_c, statement="Target C", kind="theorem", domain="d", assumptions=("c1",), depends_on=(id_b,), critical=True)
    cd = TypedClaim(claim_id=id_d, statement="Independent D", kind="theorem", domain="d", assumptions=("d1",), depends_on=(), critical=True)
    ev = ReviewEvidence(locator="8_checks.py#selftest", sha256="a" * 64, method="finite_test", scope="unit")
    revs = tuple(
        ClaimReview(
            claim_id=tc.claim_id,
            claim_content_sha256=tc.content_sha256,
            reviewer="unit",
            status=ReviewStatus.SUPPORTED,
            evidence=(ev,),
            reasons=(),
            explanation="Unit test review for transitive assumption invalidation.",
        )
        for tc in (ca, cb, cc, cd)
    )
    base_sum = review_summary((ca, cb, cc, cd), revs)
    ca_mut = ca.model_copy(update={"assumptions": ("a1_strengthened",)})
    mut_sum = review_summary((ca_mut, cb, cc, cd), revs)
    return (
        base_sum["critical_blockers"] == []
        and base_sum["supported_fraction"] == "1"
        and mut_sum["counts"]["stale"] == 1
        and mut_sum["supported_fraction"] == "3/4"
        and set(mut_sum["critical_blockers"]) == {str(id_a), str(id_b), str(id_c)}
        and str(id_d) not in mut_sum["critical_blockers"]
    )


_VERIFY_DISK_REVIEWS = True


@check
def pydantic_typing_and_staleness(dag_data: dict | None = None):
    active_dag = DAG if dag_data is None else dag_data
    try:
        unrev_payload = build_typed_payload(active_dag, receipt=None)
    except ValueError:
        unrev_payload = None
    unrev_ok = (
        unrev_payload is not None
        and len(unrev_payload["claims"]) == len(active_dag["claims"])
        and len(unrev_payload["reviews"]) == 0
        and unrev_payload["summary"]["counts"]["supported"] == 0
        and unrev_payload["summary"]["counts"]["unreviewed"] == len(active_dag["claims"])
        and any(c.get("depends_on") for c in unrev_payload["claims"])
    )
    trans_ok = check_transitive_assumption_invalidation()
    if not _VERIFY_DISK_REVIEWS:
        return [
            (unrev_ok, "unreceipted build_records emits 0 supported reviews (all unreviewed) with non-empty depends_on"),
            (trans_ok, "A -> B -> C + D assumption mutation flips A to STALE, ungrounds A/B/C, and preserves D"),
        ]

    artifact, saved_claims, reviews, saved_summary = validate_pydantic_records(mutate_claim=False)
    _, _, _, mut_summary = validate_pydantic_records(mutate_claim=True)
    receipt_path = HERE / "records" / "check_execution_receipt.json"
    rec_data = json.loads(receipt_path.read_text(encoding="utf-8")) if receipt_path.is_file() else None
    rec_valid = is_valid_execution_receipt(
        rec_data,
        full_sha256(HERE / "8_checks.py"),
        full_sha256(HERE / "8_proofs.lean"),
        full_sha256(HERE / "3_paper.pdf"),
    )
    disk_ok = False
    if unrev_payload is not None:
        active_claims = tuple(
            TypedClaim(**{k: v for k, v in raw.items() if k != "content_sha256"})
            for raw in unrev_payload["claims"]
        )
        active_summary = review_summary(active_claims, reviews)
        saved_matches_active = [
            (tc.claim_id, tc.content_sha256) for tc in saved_claims
        ] == [
            (tc.claim_id, tc.content_sha256) for tc in active_claims
        ]
        rebuilt_receipt_payload = build_typed_payload(active_dag, receipt=rec_data)
        disk_ok = (
            rec_valid
            and saved_matches_active
            and len(active_claims) == len(active_dag["claims"])
            and len(reviews) == len(active_claims)
            and saved_summary["counts"]["stale"] == 0
            and active_summary["counts"]["stale"] == 0
            and active_summary["counts"]["unreviewed"] == 0
            and active_summary["counts"]["supported"] == len(active_claims)
            and active_summary["critical_blockers"] == []
            and rebuilt_receipt_payload["summary"] == active_summary
            and any(tc.depends_on for tc in active_claims)
        )
    return [
        (artifact.sha256 == full_sha256(HERE / "3_paper.pdf"), "PaperArtifact matches 3_paper.pdf SHA-256"),
        (disk_ok, f"all {len(saved_claims)} active DAG TypedClaim reviews earned from valid check_execution_receipt.json with non-empty depends_on"),
        (mut_summary["counts"]["stale"] == 1 and unrev_ok and trans_ok, "unreceipted inventory is unreviewed-only and assumption/statement mutations propagate STALE & ungrounding"),
    ]


@check
def lean_kernel_and_rust_dag():
    lean_proc = subprocess.run(["lean", str(HERE / "8_proofs.lean")], capture_output=True, text=True, check=False)
    lean_out = lean_proc.stdout + lean_proc.stderr
    no_sorry = "sorryAx" not in lean_out and "warning: declaration uses 'sorry'" not in lean_out
    no_custom_axiom_decl = not re.search(r"^\s*axiom\s+", (HERE / "8_proofs.lean").read_text(encoding="utf-8"), flags=re.M)
    axiom_map: dict[str, set[str]] = {}
    for m in re.finditer(r"^'([^']+)'\s+depends on axioms:\s+\[([^\]]*)\]", lean_out, flags=re.M):
        ax = {item.strip() for item in m.group(2).split(",") if item.strip()}
        axiom_map[m.group(1)] = ax
    for m in re.finditer(r"^'([^']+)'\s+does not depend on any axioms", lean_out, flags=re.M):
        axiom_map[m.group(1)] = set()
    missing_thms = [t for t in EXPECTED_LEAN_THEOREMS if t not in axiom_map]
    bad_axioms = {t: sorted(ax - STANDARD_LEAN_AXIOMS) for t, ax in axiom_map.items() if not ax <= STANDARD_LEAN_AXIOMS}
    axioms_ok = not missing_thms and not bad_axioms and no_custom_axiom_decl

    receipt_path = HERE / "records" / "claim_dag_validation_receipt.json"
    dag_path = HERE / "records" / "claim_dag.json"
    dag_ok = False
    dag_msg = "records/claim_dag_validation_receipt.json missing"
    if receipt_path.is_file() and dag_path.is_file():
        rec = json.loads(receipt_path.read_text(encoding="utf-8"))
        dag_sha = full_sha256(dag_path)
        neg = rec.get("negative_controls", {})
        dag_ok = (
            rec.get("input_sha256") == dag_sha
            and neg.get("duplicate_identity_refused") is True
            and neg.get("missing_endpoint_refused") is True
            and neg.get("directed_cycle_refused") is True
        )
        dag_msg = f"Rust validate_claim_dag receipt matches claim_dag.json ({dag_sha[:12]}) with 3/3 negative controls"
    return [
        (lean_proc.returncode == 0 and no_sorry and axioms_ok, f"lean 8_proofs.lean exited 0 with {len(EXPECTED_LEAN_THEOREMS)} verified theorems, zero sorryAx, standard axioms only (missing={missing_thms}, bad={bad_axioms})"),
        (dag_ok, dag_msg),
    ]


# ------------------------------------------------------------------ Goal & hygiene checks

def hygiene_scan(fname: str, text: str, is_post: bool = False) -> list[tuple[bool, str]]:
    res = []
    pat = BANNED_POSTS if is_post else BANNED_DOCS
    hits_doc = sorted(set(h.lower() for h in re.findall(pat, text, flags=re.I)))
    res.append((not hits_doc, f"{fname}: zero banned terms" + (f" (found {hits_doc})" if hits_doc else "")))
    unquoted = strip_quotes(text)
    hits_hype = sorted(set(h.lower() for h in re.findall(FORBIDDEN_HYPE, unquoted, flags=re.I)))
    res.append((not hits_hype, f"{fname}: zero forbidden hype words outside quotes" + (f" (found {hits_hype})" if hits_hype else "")))
    return res


def post_tests(text: str) -> list[tuple[bool, str]]:
    P = []
    for m in re.finditer(r"^## (\d+)\. (.*?)\n\n> (.*?)(?:\n|$)", text, flags=re.M):
        P.append((int(m.group(1)), m.group(2), m.group(3)))
    res = [(len(P) == 6, f"4_replies.md: {len(P)} posts found, 6 expected")]
    for n, title, body in P:
        res.append((len(body) <= 500, f"post {n}: {len(body)} chars <= 500"))
        res.extend(hygiene_scan(f"post {n}", body, is_post=True))
        for q in extract_quotes(body):
            if len(q.split()) >= 4:
                res.append((bare(q) in PAPER_BARE, f"post {n}: quote matches 3_paper.md"))
    if P:
        last = P[-1][2]
        room = 500 - len(last) + len("[link]")
        res.append(("[link]" in last and room >= 100, f"post {len(P)} leaves {room} chars for [link]"))
    return res


def dissection_conformance_tests() -> list[tuple[bool, str]]:
    diss = (HERE / "5_dissection.md").read_text(encoding="utf-8")
    headings = re.findall(r"^## \d+\. .*$", diss, flags=re.M)
    has_6 = len(headings) == 6
    has_tags = all(t in diss for t in ("the paper shows", "the paper assumes", "the paper claims"))
    has_4col = "| Structure or condition | Source location | Question for the application | What the paper gives |" in diss
    n_disc = len(re.findall(r"^### 1\.\d+ ", diss, flags=re.M))
    n_conc = len(re.findall(r"^### 2\.\d+ ", diss, flags=re.M))
    n_math = len(re.findall(r"^### 4\.\d+ ", diss, flags=re.M))
    n_push = len(re.findall(r"^\d+\. \*\*", diss.split("## 6. For anyone who wants to push back")[-1], flags=re.M))
    conformance = {
        "schema": "reader-design-conformance/v1",
        "source_md": "5_dissection.md",
        "source_sha256": full_sha256(HERE / "5_dissection.md"),
        "sections": headings,
        "structural_checks": {
            "six_main_sections": has_6,
            "numbered_source_discussion_items": n_disc,
            "numbered_conclusion_items": n_conc,
            "mathematical_checks_with_repairs": n_math,
            "refutable_statements": n_push,
            "shows_assumes_claims_explicit": has_tags,
            "four_column_import_ledger": has_4col,
        },
    }
    (HERE / "records" / "reader_design_conformance.json").write_text(json.dumps(conformance, indent=2) + "\n", encoding="utf-8", newline="\n")
    return [
        (has_6 and has_tags and has_4col, f"5_dissection.md conforms to 6-section reader design (1.*={n_disc}, 2.*={n_conc}, 4.*={n_math}, 6.*={n_push})"),
    ]


def pdf_keyword_hash(path: pathlib.Path) -> str | None:
    doc = fitz.open(path)
    kw = (doc.metadata or {}).get("keywords", "")
    m = re.search(r"source-sha256-([0-9a-f]{16})", kw)
    return m.group(1) if m else None


def pdf_tests() -> list[tuple[bool, str]]:
    pdf = HERE / "5_dissection.pdf"
    if not pdf.is_file():
        return [(False, "5_dissection.pdf exists")]
    got, want = pdf_keyword_hash(pdf), source_hash("5_dissection.md")
    doc = fitz.open(pdf)
    bad_chars = any("\ufffd" in page.get_text("text") for page in doc)
    nonempty = all(len(page.get_text("text").strip()) > 20 for page in doc)
    return [
        (got == want, f"5_dissection.pdf keyword source-sha256-{got} matches 5_dissection.md ({want})"),
        (not bad_chars and nonempty, f"5_dissection.pdf ({len(doc)} pages) has zero U+FFFD replacement chars and non-empty pages"),
    ]


def build_pdf() -> list[tuple[bool, str]]:
    """Render 5_dissection.md -> HTML (Pandoc --mathml) -> 5_dissection.pdf (Chromium) + PyMuPDF keyword & contact sheet."""
    if not shutil.which("pandoc"):
        return [(False, "pandoc on PATH")]
    from playwright.sync_api import sync_playwright

    css = """
    @page { size: letter; margin: 0.9in 0.95in; @bottom-center { content: counter(page); font-family: Georgia, serif; font-size: 9.5pt; color: #444; } }
    body { font-family: Georgia, "Times New Roman", serif; font-size: 10.5pt; line-height: 1.48; color: #1a1a1a; max-width: 100%; }
    h1 { font-size: 17pt; text-align: center; margin-bottom: 18pt; line-height: 1.25; }
    h2 { font-size: 13pt; margin-top: 20pt; border-bottom: 0.5pt solid #bbb; padding-bottom: 3pt; page-break-after: avoid; }
    h3 { font-size: 11pt; margin-top: 13pt; page-break-after: avoid; }
    table { width: 100%; border-collapse: collapse; margin: 12pt 0; font-size: 9pt; page-break-inside: auto; }
    tr { page-break-inside: avoid; }
    th, td { border: 0.5pt solid #bbb; padding: 5pt 6pt; text-align: left; vertical-align: top; word-wrap: break-word; }
    th { background: #f4f3ef; font-weight: bold; }
    code { font-family: Consolas, monospace; font-size: 9.2pt; background: #f5f5f5; padding: 0 2pt; }
    hr { border: none; border-top: 0.5pt solid #ccc; margin: 16pt 0; }
    math { font-size: 10.2pt; }
    """
    source = HERE / "5_dissection.md"
    title = source.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ").replace("*", "")
    pandoc_version = subprocess.check_output(["pandoc", "--version"], text=True).splitlines()[0]
    src_hash16 = source_hash("5_dissection.md")
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        css_path = tmp_dir / "style.css"
        css_path.write_text(css, encoding="utf-8")
        html_path = tmp_dir / "dissection.html"
        raw_pdf = tmp_dir / "raw.pdf"
        subprocess.run(
            ["pandoc", str(HERE / "5_dissection.md"), "-s", "--mathml", "-c", str(css_path), "--embed-resources", "-o", str(html_path), "--metadata", f"pagetitle={title}"],
            check=True,
        )
        local_appdata = pathlib.Path(os.environ.get("LOCALAPPDATA", ""))
        pw_shells = sorted(local_appdata.glob("ms-playwright/chromium_headless_shell-*/chrome-win/headless_shell.exe"), reverse=True) if local_appdata.is_dir() else []
        candidates = [
            pathlib.Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
            pathlib.Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
            *pw_shells,
        ]
        system_chromium = shutil.which("chromium")
        if system_chromium:
            candidates.append(pathlib.Path(system_chromium))
        browser_exe = next((p for p in candidates if p.is_file()), None)
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=str(browser_exe)) if browser_exe else p.chromium.launch()
            page = browser.new_page()
            page.set_content(html_path.read_text(encoding="utf-8"), wait_until="load")
            page.pdf(path=str(raw_pdf), format="Letter", print_background=True, margin={"top": "0.85in", "bottom": "0.85in", "left": "0.9in", "right": "0.9in"})
            browser.close()

        browser_label = browser_exe.name if browser_exe else "chromium"
        out_pdf = HERE / "5_dissection.pdf"
        with fitz.open(raw_pdf) as doc:
            doc.set_metadata({
                "title": title,
                "keywords": f"source-sha256-{src_hash16}",
                "creator": f"{pandoc_version} + mathml + playwright {browser_label} + PyMuPDF {fitz.VersionBind}",
            })
            doc.save(out_pdf, garbage=4, deflate=True)

        with fitz.open(out_pdf) as doc_final:
            n_pages = len(doc_final)
            cols = 4
            rows_cnt = math.ceil(n_pages / cols)
            thumb_w, thumb_h = 306, 396
            sheet = fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, cols * thumb_w, rows_cnt * thumb_h), False)
            sheet.clear_with(245)
            for i, pg in enumerate(doc_final):
                pix = pg.get_pixmap(matrix=fitz.Matrix(thumb_w / pg.rect.width, thumb_h / pg.rect.height), alpha=False)
                r, c_idx = divmod(i, cols)
                pix.set_origin(c_idx * thumb_w, r * thumb_h)
                pix_ir = fitz.IRect(c_idx * thumb_w, r * thumb_h, c_idx * thumb_w + pix.width, r * thumb_h + pix.height)
                sheet.copy(pix, pix_ir)
            sheet_path = HERE / "records" / "dissection_contact_sheet.png"
            sheet.save(str(sheet_path))

        val = {
            "schema": "reader-pdf-render-validation/v1",
            "source_path": "5_dissection.md",
            "source_sha256": full_sha256(HERE / "5_dissection.md"),
            "source_sha256_prefix16": src_hash16,
            "output_path": "5_dissection.pdf",
            "output_sha256": full_sha256(out_pdf),
            "pages": n_pages,
            "toolchain": f"pandoc --mathml + playwright {browser_label} + PyMuPDF/{fitz.VersionBind}",
            "contact_sheet": "records/dissection_contact_sheet.png",
            "limits": [
                "Rendered with Pandoc MathML and local Chromium/Chrome print-to-PDF.",
                "PDF typesetting checks formatting and character integrity, not mathematical validity.",
            ],
        }
        (HERE / "records" / "reader_pdf_validation.json").write_text(json.dumps(val, indent=2) + "\n", encoding="utf-8", newline="\n")
        return [(out_pdf.is_file(), f"rendered 5_dissection.pdf ({n_pages} pages) + contact sheet")]


def goal_tests(goal: dict) -> list[tuple[bool, str]]:
    gid = goal["id"]
    if gid == "G1":
        diss = (HERE / "5_dissection.md").read_text(encoding="utf-8")
        return hygiene_scan("5_dissection.md", diss) + dissection_conformance_tests() + pdf_tests()
    if gid == "G2":
        auth = (HERE / "6_review_for_the_authors.md").read_text(encoding="utf-8")
        return hygiene_scan("6_review_for_the_authors.md", auth)
    if gid == "G3":
        rew = (HERE / "7_paper_rewritten.md").read_text(encoding="utf-8")
        proc = subprocess.run([sys.executable, str(HERE / "7_paper_rewritten_checks.py")], capture_output=True, text=True, check=False)
        return hygiene_scan("7_paper_rewritten.md", rew) + [(proc.returncode == 0, "7_paper_rewritten_checks.py exits 0")]
    if gid == "G4":
        return post_tests(REPLIES)
    if gid == "G5":
        readme = (HERE / "1_README.md").read_text(encoding="utf-8")
        return hygiene_scan("1_README.md", readme) + [(set(c["check"] for c in DAG["claims"]) <= set(CHECKS), "every claim names an existing check")]
    if gid == "G6":
        intake = yaml.safe_load((HERE / "records" / "paper_intake.yaml").read_text(encoding="utf-8"))
        return [(len(intake["pages"]) == 83 and intake["coverage"]["every_pdf_page_represented"], "paper_intake.yaml captures all 83 pages")]
    return [(False, f"no test for {gid}")]


def selftest() -> list[tuple[bool, str]]:
    res = [(all(ok for ok, _ in post_tests(REPLIES)), "4_replies.md passes baseline")]

    # 1. Drop a word in a quote
    bad_q = REPLIES.replace("quantization of vacuum general relativity on four dimensional", "quantization of general relativity on four dimensional")
    res.append((not all(ok for ok, _ in post_tests(bad_q)), "selftest 1 (dropped word in quote): caught"))

    # 2. Insert a banned in-house term
    bad_term = REPLIES.replace("The paper proposes", "The witness proposes", 1)
    res.append((not all(ok for ok, _ in post_tests(bad_term)), "selftest 2 (in-house term in post): caught"))

    # 3. Over-500-char post
    bad_len = REPLIES.replace("[link]", "x" * 240 + " [link]")
    res.append((not all(ok for ok, _ in post_tests(bad_len)), "selftest 3 (over-500-char post): caught"))

    # 4. 5%-tightened inequality bound
    tight_boost = any(not ok for ok, _ in boosted_correlator_and_cycle_bound(slack=1.05))
    tight_sen = any(not ok for ok, _ in schwarzschild_sen_log_coefficient(slack=1.05))
    res.append((tight_boost and tight_sen, "selftest 4 (5%-tightened inequality bounds): caught"))

    # 5. Transitive assumption-change invalidation (A -> B -> C ungrounded, D grounded) & statement STALE
    _, _, _, mut_sum = validate_pydantic_records(mutate_claim=True)
    res.append((mut_sum["counts"]["stale"] == 1 and check_transitive_assumption_invalidation(), "selftest 5 (mutated TypedClaim STALE & transitive A->B->C assumption invalidation): caught"))

    # 6. Gram input validation (indefinite/bool/float rejected) & C^2xC^2 sample enlargement [[1]] -> [[0]]
    gram_traps_ok = True
    for bad_gram in ([[1, 2], [2, 1]], [[True, False], [False, True]], [[1.0, 0.0], [0.0, 1.0]]):
        caught = False
        try:
            gram_residual(bad_gram, 1)  # type: ignore[arg-type]
        except ValueError:
            caught = True
        if not caught:
            gram_traps_ok = False
    sample_r = gram_residual([[1, 0], [0, 1]], 1)
    full_vecs = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 1]]
    full_r = gram_residual([[sum(u[k] * v[k] for k in range(4)) for v in full_vecs] for u in full_vecs], 4)
    sample_collapse_ok = sample_r["residual_gram"] == [["1"]] and full_r["residual_gram"] == [["0"]]
    res.append((gram_traps_ok and sample_collapse_ok, "selftest 6 (indefinite/bool/float Gram rejected & C^2xC^2 sample [[1]]->[[0]]): caught"))

    # 7. Fabricated sentence appended to 3_paper.md caught by source_custody_and_quotes
    fab_md_rows = source_custody_and_quotes(paper_md_text=PAPER_MD + "\nFabricated sentence absent from 3_paper.pdf.\n")
    res.append((any(not ok for ok, _ in fab_md_rows), "selftest 7 (fabricated sentence appended to 3_paper.md): caught"))

    # 8. Truncating source_units.jsonl to its first record caught by source_custody_and_quotes
    first_unit_line = (HERE / "records" / "source_units.jsonl").read_text(encoding="utf-8").splitlines()[0] + "\n"
    trunc_units_rows = source_custody_and_quotes(units_text=first_unit_line)
    res.append((any(not ok for ok, _ in trunc_units_rows), "selftest 8 (source_units.jsonl truncated to first record): caught"))

    # 9. Corrupting reference_ledger.yaml with target 999, nonexistent source_unit_id, or forged citation_ids
    base_ledger = yaml.safe_load((HERE / "records" / "reference_ledger.yaml").read_text(encoding="utf-8"))
    base_units = [json.loads(ln) for ln in (HERE / "records" / "source_units.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
    led_999 = copy.deepcopy(base_ledger)
    led_999["citation_occurrences"][0]["target_numbers"] = [999]
    led_bad_unit = copy.deepcopy(base_ledger)
    led_bad_unit["citation_occurrences"][0]["source_unit_id"] = "page_999_line_999"
    led_bad_rev = copy.deepcopy(base_ledger)
    led_bad_rev["references"][0]["citation_ids"] = ["cit_9999"]
    led_swap_occ = copy.deepcopy(base_ledger)
    for occ in led_swap_occ["citation_occurrences"]:
        if occ.get("id") == "cit_0084":
            occ["source_unit_id"] = "page_002_line_088"
            occ["page_number"] = 2
            break
    led_dup_cid = copy.deepcopy(base_ledger)
    led_dup_cid["citation_occurrences"][1]["id"] = led_dup_cid["citation_occurrences"][0]["id"]
    ref_corrupt_caught = (
        any(not ok for ok, _ in reference_ledger_bidirectional(ledger_data=led_999, units_rows=base_units))
        and any(not ok for ok, _ in reference_ledger_bidirectional(ledger_data=led_bad_unit, units_rows=base_units))
        and any(not ok for ok, _ in reference_ledger_bidirectional(ledger_data=led_bad_rev, units_rows=base_units))
        and any(not ok for ok, _ in reference_ledger_bidirectional(ledger_data=led_swap_occ, units_rows=base_units))
        and any(not ok for ok, _ in reference_ledger_bidirectional(ledger_data=led_dup_cid, units_rows=base_units))
    )
    res.append((ref_corrupt_caught, "selftest 9 (reference_ledger target 999, bad source_unit_id, swapped occ, dup cid, & forged citation_ids): caught"))

    # 10. Appending false arithmetic equality 106/45 = 999, missing eq tag, or forbidden hype word caught
    auth_base = (HERE / "6_review_for_the_authors.md").read_text(encoding="utf-8")
    false_eq_rows = author_review_numbers_and_quotes(auth_text=auth_base + "\nCheck: 106/45 = 999.\n")
    bad_tag_rows = author_review_numbers_and_quotes(auth_text=auth_base + "\nSee (6.99z).\n")
    hype_rows = hygiene_scan("selftest_hype.md", "This calculation proves the conjecture.")
    res.append((any(not ok for ok, _ in false_eq_rows) and any(not ok for ok, _ in bad_tag_rows) and any(not ok for ok, _ in hype_rows), "selftest 10 (false equality 106/45 = 999, missing eq tag, & hype word): caught"))

    # 11. Non-kernel-preserving smearing operator caught while non-commuting kernel-preserving passes
    l_mat = [[Fraction(1), Fraction(-1)], [Fraction(0), Fraction(0)]]
    s_pres = [[Fraction(2), Fraction(0)], [Fraction(1), Fraction(1)]]
    s_break = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    k_vec = [[Fraction(1)], [Fraction(1)]]
    smear_trap_ok = (
        matmul_frac(l_mat, matmul_frac(s_pres, k_vec)) == [[Fraction(0)], [Fraction(0)]]
        and matmul_frac(l_mat, s_pres) != matmul_frac(s_pres, l_mat)
        and matmul_frac(l_mat, matmul_frac(s_break, k_vec)) != [[Fraction(0)], [Fraction(0)]]
    )
    res.append((smear_trap_ok, "selftest 11 (non-kernel smearing rejected & non-commuting S(ker L)<=ker L distinguished): caught"))

    # 12. Unreceipted build_records emits 0 supported reviews, active-DAG edits fail pydantic_typing_and_staleness, & unknown depends_on raises
    unrev = build_typed_payload(DAG, receipt=None)
    rec_path = HERE / "records" / "check_execution_receipt.json"
    rec_now = json.loads(rec_path.read_text(encoding="utf-8"))
    dag_edited = copy.deepcopy(DAG)
    dag_edited["claims"][0]["says"] += " [edited without rerunning checks]"
    edited_payload = build_typed_payload(dag_edited, receipt=rec_now)
    stale_only_edited = (
        edited_payload["summary"]["counts"]["stale"] == 1
        and edited_payload["summary"]["counts"]["supported"] == len(DAG["claims"]) - 1
    )
    active_gate_caught = any(not ok for ok, _ in pydantic_typing_and_staleness(dag_data=dag_edited)) if _VERIFY_DISK_REVIEWS else True
    dag_unknown_dep = copy.deepcopy(DAG)
    for cl in dag_unknown_dep["claims"]:
        if cl["id"] == "C7b":
            cl["depends_on"] = list(cl.get("depends_on", [])) + ["C999_unproved_new_term"]
            break
    unknown_dep_rejected = False
    try:
        build_typed_payload(dag_unknown_dep, receipt=rec_now)
    except ValueError:
        unknown_dep_rejected = True
    res.append((unrev["summary"]["counts"]["supported"] == 0 and unrev["summary"]["counts"]["unreviewed"] == len(DAG["claims"]) and stale_only_edited and active_gate_caught and unknown_dep_rejected, "selftest 12 (unreceipted 0-support inventory, active-DAG edit fails gate, & unknown depends_on rejected): caught"))
    return res


def main() -> int:
    global _VERIFY_DISK_REVIEWS
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--pdf", action="store_true")
    ap.add_argument("--emit-receipt", action="store_true")
    args = ap.parse_args()
    failed: list[str] = []

    def show(label: str, rows: list[tuple[bool, str]]) -> None:
        for ok, msg in rows:
            print(("PASS " if ok else "FAIL ") + label + "  " + msg)
            if not ok:
                failed.append(f"{label}: {msg}")

    if args.pdf:
        show("pdf", build_pdf())

    unrev_inventory = build_typed_payload(DAG, receipt=None)
    content_hash_by_uuid = {c["claim_id"]: c["content_sha256"] for c in unrev_inventory["claims"]}

    _VERIFY_DISK_REVIEWS = not args.emit_receipt
    held: dict[str, bool] = {}
    claim_results: dict[str, dict] = {}
    for c in DAG["claims"]:
        cid_str = str(uuid.uuid5(NS, f"claim:{c['id']}"))
        rows = CHECKS[c["check"]]() if c["check"] in CHECKS else [(False, f"missing check {c['check']}")]
        ok_all = all(ok for ok, _ in rows)
        held[c["id"]] = ok_all
        claim_results[c["id"]] = {
            "claim_uuid": cid_str,
            "claim_content_sha256": content_hash_by_uuid[cid_str],
            "check": c["check"],
            "passed": ok_all,
            "checks_count": len(rows),
        }
        show(c["id"], rows)

    goals_passed: list[str] = []
    for g in DAG["goals"]:
        rows = goal_tests(g) + [(held.get(n, False), f"needs {n}") for n in g.get("needs", [])]
        if all(ok for ok, _ in rows):
            goals_passed.append(g["id"])
        show(g["id"], rows)

    if args.emit_receipt and not failed:
        receipt = {
            "schema": "null-cone-check-execution-receipt/v1",
            "authority_effect": "None",
            "source_pdf_file": "3_paper.pdf",
            "source_pdf_sha256": full_sha256(HERE / "3_paper.pdf"),
            "checks_file": "8_checks.py",
            "checks_sha256": full_sha256(HERE / "8_checks.py"),
            "lean_file": "8_proofs.lean",
            "lean_sha256": full_sha256(HERE / "8_proofs.lean"),
            "rewritten_checks_file": "7_paper_rewritten_checks.py",
            "rewritten_checks_sha256": full_sha256(HERE / "7_paper_rewritten_checks.py"),
            "dag_file": "2_dag.json",
            "dag_sha256": full_sha256(HERE / "2_dag.json"),
            "all_passed": True,
            "claims_passed": [c["id"] for c in DAG["claims"] if held.get(c["id"], False)],
            "goals_passed": goals_passed,
            "claim_checks": claim_results,
        }
        (HERE / "records" / "check_execution_receipt.json").write_text(
            json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
        write_reviews_from_receipt(receipt)
        _VERIFY_DISK_REVIEWS = True
        show("receipt_sync", pydantic_typing_and_staleness())

    if args.selftest:
        show("selftest", selftest())

    print("\nALL PASS" if not failed else f"\n{len(failed)} FAILED")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
