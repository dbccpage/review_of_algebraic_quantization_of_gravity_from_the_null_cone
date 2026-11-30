"""Generate unreviewed TypedClaim inventory and claim_dag.json, or bind ClaimReview records from an execution receipt.

    py -3.12 scripts/build_records.py
        Emits unreviewed records/typed_claim_reviews.json (reviews=[], supported=0) and records/claim_dag.json.

    py -3.12 scripts/build_records.py --from-receipt records/check_execution_receipt.json
        Emits ClaimReview records bound per-claim to the exact claim_content_sha256 recorded in the verified receipt.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import uuid

HERE = pathlib.Path(__file__).resolve().parent.parent
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from apps.codex_papers.domain.models.paper_typing import (
    ArtifactFormat,
    ClaimReview,
    PaperArtifact,
    ReviewEvidence,
    ReviewStatus,
    TypedClaim,
    review_summary,
)

REL_DIR = "experiments/general_relativity/algebraic_quantization_of_gravity_from_the_null_cone"
NS = uuid.UUID("7f3b8c90-9f5c-4c36-8a2b-1c82b6f4e901")
CRITICAL_CLAIM_IDS = frozenset({"C7b", "C7", "C8", "C9", "C10", "C11", "C11a", "C12", "C13", "C14"})


def sha(rel: str) -> str:
    return hashlib.sha256((HERE / rel).read_bytes()).hexdigest()


def is_valid_execution_receipt(
    receipt: dict | None,
    checks_sha: str,
    lean_sha: str,
    pdf_sha: str,
) -> bool:
    if not isinstance(receipt, dict):
        return False
    return (
        receipt.get("schema") == "null-cone-check-execution-receipt/v1"
        and receipt.get("all_passed") is True
        and receipt.get("authority_effect") == "None"
        and receipt.get("checks_sha256") == checks_sha
        and receipt.get("lean_sha256") == lean_sha
        and receipt.get("source_pdf_sha256") == pdf_sha
        and isinstance(receipt.get("claim_checks"), dict)
    )


def build_typed_payload(dag: dict, receipt: dict | None = None) -> dict:
    paper_id = uuid.uuid5(NS, "paper:chandrasekaran_2026")
    edition_id = uuid.uuid5(NS, "edition:chandrasekaran_2026_v1")
    pdf_sha = sha("3_paper.pdf")
    checks_sha = sha("8_checks.py")
    lean_sha = sha("8_proofs.lean")

    artifact = PaperArtifact(
        paper_id=paper_id,
        edition_id=edition_id,
        format=ArtifactFormat.PDF,
        sha256=pdf_sha,
        media_type="application/pdf",
        source_artifact_sha256=pdf_sha,
    )

    kind_map = {
        "number": "empirical",
        "derived": "theorem",
        "reading": "contract",
        "lean": "theorem",
    }
    id_to_uuid: dict[str, uuid.UUID] = {}
    for c in dag["claims"]:
        raw_id = c.get("id")
        if not isinstance(raw_id, str) or not raw_id:
            raise ValueError(f"Claim entry has invalid id: {raw_id!r}")
        if raw_id in id_to_uuid:
            raise ValueError(f"Duplicate claim id in DAG: {raw_id!r}")
        id_to_uuid[raw_id] = uuid.uuid5(NS, f"claim:{raw_id}")

    receipt_ok = is_valid_execution_receipt(receipt, checks_sha, lean_sha, pdf_sha)
    claim_checks = receipt["claim_checks"] if receipt_ok and isinstance(receipt, dict) else {}

    typed_claims: list[TypedClaim] = []
    claim_reviews: list[ClaimReview] = []
    for c in dag["claims"]:
        cid = id_to_uuid[c["id"]]
        raw_deps = c.get("depends_on", [])
        if not isinstance(raw_deps, list) or any(not isinstance(dep, str) for dep in raw_deps):
            raise ValueError(f"Claim {c['id']!r} must declare depends_on as a list of strings")
        unknown_deps = [dep for dep in raw_deps if dep not in id_to_uuid]
        if unknown_deps:
            raise ValueError(
                f"Claim {c['id']!r} declares unknown depends_on ID(s): {unknown_deps}"
            )
        deps = tuple(id_to_uuid[dep] for dep in raw_deps)
        raw_assumptions = c.get("assumptions")
        assumptions = (
            tuple(str(a) for a in raw_assumptions)
            if isinstance(raw_assumptions, list) and raw_assumptions
            else (c["rests_on"],)
        )
        tc = TypedClaim(
            claim_id=cid,
            statement=c["says"],
            kind=kind_map.get(c["kind"], "contract"),
            domain="quantum_gravity_null_cone",
            assumptions=assumptions,
            depends_on=deps,
            critical=c["id"] in CRITICAL_CLAIM_IDS,
        )
        typed_claims.append(tc)
        rec_entry = claim_checks.get(c["id"]) if isinstance(claim_checks, dict) else None
        if (
            receipt_ok
            and isinstance(rec_entry, dict)
            and rec_entry.get("passed") is True
            and int(rec_entry.get("checks_count", 0)) > 0
            and rec_entry.get("check") == c["check"]
            and isinstance(rec_entry.get("claim_content_sha256"), str)
        ):
            ev_sha = lean_sha if c["kind"] == "lean" else checks_sha
            ev_loc = (
                f"{REL_DIR}/8_proofs.lean#NullConeAudit"
                if c["kind"] == "lean"
                else f"{REL_DIR}/8_checks.py#{c['check']}"
            )
            method = "lean_kernel" if c["kind"] == "lean" else "finite_test"
            if c["check"] == "schwarzschild_saddle_source_passages":
                method = "citation_review"
                ev_loc = f"{REL_DIR}/3_paper.pdf#page=48"
                ev_sha = pdf_sha
            ev = ReviewEvidence(
                locator=ev_loc,
                sha256=ev_sha,
                method=method,
                scope=(
                    c["rests_on"] + ". Execution checks cited passages and diagnostics only. "
                    "Assessment of the gravitational argument is a source-based judgment."
                    if c["layer"] in {"target_audit_claim", "application_condition"}
                    else c["rests_on"]
                ),
            )
            # Bind to the exact claim_content_sha256 recorded at check execution time so
            # subsequent edits to 2_dag.json become STALE until 8_checks.py --emit-receipt reruns.
            cr = ClaimReview(
                claim_id=cid,
                claim_content_sha256=rec_entry["claim_content_sha256"],
                reviewer="null_cone_ripper_replay",
                status=ReviewStatus.SUPPORTED,
                evidence=(ev,),
                reasons=(),
                explanation=(
                    f"Executed via 8_checks.py::{c['check']} "
                    f"({rec_entry['checks_count']} assertions passed; layer={c.get('layer', 'atomic')})."
                ),
            )
            claim_reviews.append(cr)

    summary = review_summary(tuple(typed_claims), tuple(claim_reviews))
    return {
        "paper_artifact": json.loads(artifact.model_dump_json()),
        "claims": [json.loads(tc.model_dump_json()) for tc in typed_claims],
        "reviews": [json.loads(cr.model_dump_json()) for cr in claim_reviews],
        "summary": summary,
    }


def build_claim_dag_records(dag: dict) -> list[dict]:
    pdf_sha = sha("3_paper.pdf")
    checks_sha = sha("8_checks.py")
    lean_sha = sha("8_proofs.lean")
    diss_sha = sha("5_dissection.md")
    ref_sha = sha("records/reference_ledger.yaml")

    py_owner = {"path": f"{REL_DIR}/8_checks.py", "sha256": checks_sha, "anchor": "main_replay"}
    lean_oracle = {"path": f"{REL_DIR}/8_proofs.lean", "sha256": lean_sha, "anchor": "NullConeAudit"}
    pdf_art = {"path": f"{REL_DIR}/3_paper.pdf", "sha256": pdf_sha, "anchor": "pp.1-83"}
    diss_art = {"path": f"{REL_DIR}/5_dissection.md", "sha256": diss_sha, "anchor": "sections_1_to_6"}
    ref_art = {"path": f"{REL_DIR}/records/reference_ledger.yaml", "sha256": ref_sha, "anchor": "refs_1_to_84"}

    return [
        {
            "type": "node",
            "id": "paper_source",
            "title": "Chandrasekaran 2026 null-cone paper (3_paper.pdf)",
            "kind": "paper",
            "artifact": pdf_art,
            "scope": "Pinned 83-page source PDF (manuscript 2026-11-23; arXiv:2611.34924v1 2026-11-25).",
        },
        {
            "type": "node",
            "id": "paper_dissection",
            "title": "Six-section back-to-front reader dissection (5_dissection.md)",
            "kind": "paper",
            "artifact": diss_art,
            "scope": "Reader-facing dissection bound to 3_paper.md, source_units.jsonl, and 8_checks.py.",
        },
        {
            "type": "node",
            "id": "ref_ledger_node",
            "title": "Bidirectional 84-reference ledger",
            "kind": "paper",
            "artifact": ref_art,
            "scope": "Full relational pointer join against source_units.jsonl; primary-source support separate.",
        },
        {
            "type": "node",
            "id": "py_checker_owner",
            "title": "Deterministic SymPy/NumPy/SciPy/Fraction replay suite (8_checks.py)",
            "kind": "python",
            "artifact": py_owner,
            "scope": "Executable symbolic, numerical, relational-custody, and receipt-bound evaluation suite.",
        },
        {
            "type": "node",
            "id": "obl_uv_clock_domain",
            "title": "Establish Gaussian overlap with the limiting clock support as field cutoffs are removed",
            "kind": "obligation",
            "artifact": None,
            "scope": "C7b distinguishes the monotone limit (C.13) from the noncommuting state estimate in Footnote 18.",
        },
        {
            "type": "node",
            "id": "obl_angular_focusing_projector",
            "title": "Determine the spectral consequences of the independent Appendix D.3 focusing check",
            "kind": "obligation",
            "artifact": None,
            "scope": "C7 separates classical angular concentration in (D.50)-(D.55) from spectral bounds for the clock.",
        },
        {
            "type": "node",
            "id": "obl_diamond_finite_dim",
            "title": "Establish compatible gluing of projected data under a relative boost and convergence of closed cycles",
            "kind": "obligation",
            "artifact": None,
            "scope": "Addresses C8/C8a without presupposing Tr(exp(-s)) < oo (already equivalent to dim H_D < oo).",
        },
        {
            "type": "node",
            "id": "obl_ads_disjoint_and_wormhole",
            "title": "Supply independent AdS trace-class proof (5.45) and derive two-boundary pairing (5.71)",
            "kind": "obligation",
            "artifact": None,
            "scope": "Addresses C9, C10, and C12: 2p(1-p)Z_beta equivalence on AdS sqcup D and Parseval premise (5.71).",
        },
        {
            "type": "node",
            "id": "obl_hadamard_counterterms",
            "title": "Specify the conserved renormalized coincident graviton tensor in (6.13)",
            "kind": "obligation",
            "artifact": None,
            "scope": "C13 asks which finite local terms yield a conserved tensor after Appendix D.2 subtraction.",
        },
        {
            "type": "node",
            "id": "obl_appendix_e3_axiom5",
            "title": "Identify the earlier dimension, trace and closure results used in Appendix E.3",
            "kind": "obligation",
            "artifact": None,
            "scope": "Addresses C14: Appendix E.3 inherits unresolved obligations (5.39c), (5.45), and single-boundary closure.",
        },
        {
            "type": "edge",
            "id": "edge_source_to_dissection",
            "from": "paper_source",
            "to": "paper_dissection",
            "kind": "source_relationship",
            "owner": None,
            "input_contract": "Pinned 83-page PDF and 6,614 source_units.jsonl records",
            "output_contract": "6-section reader dissection and deterministic 3_paper.md",
            "oracle": None,
            "negative_control": "Fabricated 3_paper.md line or truncated source_units.jsonl caught by 8_checks.py",
            "premises": None,
            "scope": "Deterministic page reconstruction and quote-fidelity custody.",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_source_to_refs",
            "from": "paper_source",
            "to": "ref_ledger_node",
            "kind": "source_relationship",
            "owner": None,
            "input_contract": "Bibliography pp.80-83 and 141 in-text citations in source_units.jsonl",
            "output_contract": "Relational 84-entry reference_ledger.yaml",
            "oracle": None,
            "negative_control": "Target 999, missing source_unit_id, or forged reverse citation_ids caught by 8_checks.py",
            "premises": None,
            "scope": "Full relational pointer join; primary-source claim support separate.",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_dissection_to_checker",
            "from": "paper_dissection",
            "to": "py_checker_owner",
            "kind": "implemented_finite_route",
            "owner": py_owner,
            "input_contract": f"{len(dag['claims'])} layered claims + 5_dissection.md + 6_review_for_the_authors.md",
            "output_contract": "ALL PASS exit 0, check_execution_receipt.json, and Lean 4 standard-axiom check",
            "oracle": lean_oracle,
            "negative_control": "8_checks.py --selftest catches all 12 corruption, staleness, Gram, and arithmetic traps",
            "premises": {
                "question": "Do the algebraic identities, contour integrals, finite-carrier lemmas, and custody joins hold as stated?",
                "scalar": "Exact rationals (SymPy/Fraction/Lean 4 Nat-Int) and IEEE-754 quadrature cross-checks to 1e-10",
                "quotient": "Modulo pure-state extension and fixed-resolution regulator L",
                "positivity": "Cauchy-Schwarz, positive DeWitt metric (4.21c), and PSD Schur complements verified",
                "composition": f"{len(dag['claims'])} layered claims compose via depends_on into {len(dag['goals'])} goals in 2_dag.json",
                "availability": "8_checks.py, 7_paper_rewritten_checks.py, and 8_proofs.lean run locally offline",
            },
            "scope": "Finite/symbolic verification of local calculations, bounded countermodels, and custody joins.",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_obl_uv_clock",
            "from": "paper_dissection",
            "to": "obl_uv_clock_domain",
            "kind": "open_obligation",
            "owner": None,
            "input_contract": "Clock on M in (C.11)-(C.14), finite-mode Wigner estimate and Footnote 18",
            "output_contract": "Gaussian support estimate after removing angular and radial cutoffs",
            "oracle": lean_oracle,
            "negative_control": "zero_point_angular_sum_diverges, infinite_mean_finite_cutoff_mass, and f_N(L)=N/(L+N) witness",
            "premises": None,
            "scope": "Upstream operator-domain and cutoff-removal obligation (C7b).",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_obl_angular_focus",
            "from": "paper_dissection",
            "to": "obl_angular_focusing_projector",
            "kind": "open_obligation",
            "owner": None,
            "input_contract": "Independent one-loop focusing bound and nonlinear classical concentration estimates",
            "output_contract": "Quantum spectral consequences, if any, for the actual clock",
            "oracle": lean_oracle,
            "negative_control": "Model two-cutoff counts, generic noncommuting projections and conditional spectral Markov rank bound",
            "premises": None,
            "scope": "Independent diagnostic C7. The main cycle argument C8 has separate hypotheses.",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_uv_to_diamond_dim",
            "from": "obl_uv_clock_domain",
            "to": "obl_diamond_finite_dim",
            "kind": "open_obligation",
            "owner": None,
            "input_contract": "Non-trivial limiting clock space H_D in (5.19)",
            "output_contract": "Compatible projected data at the boosted cut and convergence of closed cycles (5.38)-(5.39c)",
            "oracle": lean_oracle,
            "negative_control": "cycle_variance_bound_and_sign_obstruction and C8a Tr(exp(-s)) < oo iff dim H_D < oo",
            "premises": None,
            "scope": "Mathematical dependency C7b -> C8.",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_diamond_to_ads_wormhole",
            "from": "obl_diamond_finite_dim",
            "to": "obl_ads_disjoint_and_wormhole",
            "kind": "open_obligation",
            "owner": None,
            "input_contract": "Disjoint union AdS sqcup D in (5.44) and single-boundary pairing in (5.71)",
            "output_contract": "Independent Z_beta < oo proof (enabling Q_0 in M_partial) and path-integral derivation of (5.71)",
            "oracle": lean_oracle,
            "negative_control": "disjoint_product_l1_sum_factorizes, gram_orthogonal_residual_iff_in_span, and C^2xC^2 sample control",
            "premises": None,
            "scope": "Mathematical dependencies C8 -> C9 -> C10 and C12b -> C12.",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_obl_hadamard",
            "from": "paper_dissection",
            "to": "obl_hadamard_counterterms",
            "kind": "open_obligation",
            "owner": None,
            "input_contract": "App. D.2 p. 71 local subtraction for (6.14) and tangent modes in (6.6)-(6.12)",
            "output_contract": "Full graviton tensor or reduced-phase-space prescription with finite terms satisfying Ward/Bianchi",
            "oracle": None,
            "negative_control": "Generic spacetime filter matrices illustrate kernel preservation only. They do not test gravitational conservation.",
            "premises": None,
            "scope": "Semiclassical backreaction obligation in Section 6.2 (C13).",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_diamond_to_e3",
            "from": "obl_diamond_finite_dim",
            "to": "obl_appendix_e3_axiom5",
            "kind": "open_obligation",
            "owner": None,
            "input_contract": "Imported dim H_D < oo in (E.17)",
            "output_contract": "Lorentzian Axiom 5 on causal-diamond sector in Appendix E.3",
            "oracle": None,
            "negative_control": "Unclosed upstream import from (5.39c) into (E.17)",
            "premises": None,
            "scope": "Mathematical dependency C8 -> C14.",
            "added_since_baseline": False,
        },
        {
            "type": "edge",
            "id": "edge_ads_to_e3",
            "from": "obl_ads_disjoint_and_wormhole",
            "to": "obl_appendix_e3_axiom5",
            "kind": "open_obligation",
            "owner": None,
            "input_contract": "Imported Z_beta < oo in (E.18) and trace closure (E.15a)",
            "output_contract": "Lorentzian Axiom 5 on AdS sector and single-boundary closure in Appendix E.3",
            "oracle": None,
            "negative_control": "Unclosed upstream imports from (5.45) and Section 5.4 into (E.15a)-(E.18)",
            "premises": None,
            "scope": "Mathematical dependencies C9, C12 -> C14.",
            "added_since_baseline": False,
        },
    ]


def write_reviews_from_receipt(receipt: dict) -> dict:
    dag = json.loads((HERE / "2_dag.json").read_text(encoding="utf-8"))
    typed_payload = build_typed_payload(dag, receipt=receipt)
    (HERE / "records" / "typed_claim_reviews.json").write_text(
        json.dumps(typed_payload, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    return typed_payload


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--from-receipt",
        type=pathlib.Path,
        default=None,
        help="Optional path to verified check_execution_receipt.json; without this flag, emits unreviewed inventory only.",
    )
    args = ap.parse_args(argv)

    dag = json.loads((HERE / "2_dag.json").read_text(encoding="utf-8"))
    receipt = None
    if args.from_receipt is not None:
        rec_path = args.from_receipt if args.from_receipt.is_absolute() else (HERE / args.from_receipt)
        if not rec_path.is_file():
            raise FileNotFoundError(f"Execution receipt not found: {rec_path}")
        receipt = json.loads(rec_path.read_text(encoding="utf-8"))

    typed_payload = build_typed_payload(dag, receipt=receipt)
    (HERE / "records" / "typed_claim_reviews.json").write_text(
        json.dumps(typed_payload, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    records = build_claim_dag_records(dag)
    (HERE / "records" / "claim_dag.json").write_text(
        json.dumps(records, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(
        f"Wrote typed_claim_reviews.json ({len(typed_payload['claims'])} claims, "
        f"{len(typed_payload['reviews'])} reviews, supported={typed_payload['summary']['counts']['supported']}, "
        f"unreviewed={typed_payload['summary']['counts']['unreviewed']}) and claim_dag.json ({len(records)} records)"
    )


if __name__ == "__main__":
    main()
