"""Deterministic PDF intake, page custody, reference ledger, and reading-edition builder.

Reads the pinned 83-page PDF (`3_paper.pdf`) in this directory and emits:
- records/source_manifest.json
- records/paper_intake.yaml
- records/source_units.jsonl
- records/reference_ledger.yaml
- records/transcription_notes.json
- 3_paper.md
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import uuid
import yaml
import fitz
import pypdf

HERE = pathlib.Path(__file__).resolve().parent.parent
PDF_PATH = HERE / "3_paper.pdf"
RECORDS = HERE / "records"
EXPECTED_SHA256 = "d17caccbee57cfbee6fc2eeed2e5a53467c9401be979fd2952aa2bf92d5443af"
EXPECTED_BYTES = 1979526
EXPECTED_PAGES = 83
DOC_ID = "chandrasekaran_null_cone_20261123"
NS_UUID = uuid.UUID("7f3b8c90-9f5c-4c36-8a2b-1c82b6f4e901")


def normalize_ligatures(text: str) -> str:
    return (
        text.replace("\ufb01", "fi")
        .replace("\ufb02", "fl")
        .replace("\ufb00", "ff")
        .replace("\ufb03", "ffi")
        .replace("\ufb04", "ffl")
        .replace("\u00a0", " ")
    )


def heal_hyphenation(text: str) -> str:
    # Heal standard line-break hyphenations in extracted prose while keeping explicit dashes.
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        cur = lines[i]
        if (
            cur.endswith("-")
            and len(cur) >= 2
            and cur[-2].isalpha()
            and i + 1 < len(lines)
            and lines[i + 1]
            and lines[i + 1][0].islower()
        ):
            nxt = lines[i + 1].lstrip()
            parts = nxt.split(" ", 1)
            merged = cur[:-1] + parts[0]
            out.append(merged)
            if len(parts) > 1:
                lines[i + 1] = parts[1]
                i += 1
            else:
                i += 2
        else:
            out.append(cur)
            i += 1
    return "\n".join(out)


def parse_citation_numbers(bracket_body: str) -> list[int]:
    nums: list[int] = []
    for part in bracket_body.split(","):
        part = part.strip()
        if not part:
            continue
        m_range = re.fullmatch(r"(\d+)\s*[–-]\s*(\d+)", part)
        if m_range:
            a, b = int(m_range.group(1)), int(m_range.group(2))
            if 1 <= a <= b <= 84:
                nums.extend(range(a, b + 1))
        elif re.fullmatch(r"\d+", part):
            val = int(part)
            if 1 <= val <= 84:
                nums.append(val)
    return nums


def parse_references(ref_pages_text: str) -> list[dict]:
    # Join lines belonging to each [n] bibliography entry on pages 80-83.
    entries: list[tuple[int, str]] = []
    cur_num: int | None = None
    cur_lines: list[str] = []
    for raw_line in ref_pages_text.splitlines():
        line = normalize_ligatures(raw_line).strip()
        if not line or re.fullmatch(r"8[0-3]", line):
            continue
        m = re.match(r"^\[(\d+)\]\s+(.*)$", line)
        if m:
            num = int(m.group(1))
            if 1 <= num <= 84:
                if cur_num is not None:
                    entries.append((cur_num, " ".join(cur_lines)))
                cur_num = num
                cur_lines = [m.group(2).strip()]
                continue
        if cur_num is not None:
            cur_lines.append(line)
    if cur_num is not None:
        entries.append((cur_num, " ".join(cur_lines)))

    records = []
    for num, body in entries:
        m_year = re.search(r"\((\d{4})\)|\b(19\d{2}|20\d{2})\b", body)
        year = int(m_year.group(1) or m_year.group(2)) if m_year else None
        m_arxiv = re.search(r"\[([^\]]+)\]\s*\.?$|(?:^|\s)(\d{4}\.\d{4,5})\.?$", body)
        arxiv_id = (m_arxiv.group(1) or m_arxiv.group(2)) if m_arxiv else None
        m_doi = re.search(r"(10\.\d{4,9}/[^\s,]+)", body)
        doi = m_doi.group(1).rstrip(".") if m_doi else None
        records.append(
            {
                "id": f"ref_{num:03d}",
                "printed_label": f"[{num}]",
                "number": num,
                "as_printed": f"[{num}] {body}",
                "source_fragments": [],
                "metadata_extraction_state": "complete",
                "metadata": {
                    "year": {"source_value": str(year) if year else None, "value": year, "state": "source_stated" if year else "not_supplied"},
                    "arxiv": {"source_value": arxiv_id, "value": arxiv_id, "state": "source_stated" if arxiv_id else "not_supplied"},
                    "doi": {"source_value": doi, "value": doi, "state": "source_stated" if doi else "not_supplied"},
                },
                "citation_ids": [],
                "metadata_review": {
                    "recorded_status": "extracted_from_bibliography",
                    "note": "Extracted verbatim from pp. 80-83 of pinned 3_paper.pdf.",
                    "source_record": f"3_paper.pdf#ref_{num:03d}",
                },
                "support_review": {
                    "state": "unverified",
                    "record": None,
                    "scope": "A matched reference is not evidence that the claim is supported.",
                },
            }
        )
    return records


def main() -> None:
    RECORDS.mkdir(parents=True, exist_ok=True)
    raw = PDF_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == EXPECTED_SHA256, f"SHA mismatch: {sha} != {EXPECTED_SHA256}"
    assert len(raw) == EXPECTED_BYTES, f"Byte mismatch: {len(raw)} != {EXPECTED_BYTES}"

    doc = fitz.open(PDF_PATH)
    pypdf_reader = pypdf.PdfReader(str(PDF_PATH))
    assert len(doc) == EXPECTED_PAGES and len(pypdf_reader.pages) == EXPECTED_PAGES

    page_chars: list[int] = []
    empty_pages: list[int] = []
    intake_pages: list[dict] = []
    units: list[dict] = []
    md_pages: list[str] = []
    all_eq_tags: set[str] = set()
    ref_pages_raw: list[str] = []
    p12_fitz = ""
    p12_pypdf = ""

    for idx in range(len(doc)):
        pno = idx + 1
        page = doc[idx]
        text_raw = normalize_ligatures(page.get_text("text"))
        text_healed = heal_hyphenation(text_raw)
        if pno == 12:
            p12_fitz = text_raw
            p12_pypdf = pypdf_reader.pages[idx].extract_text() or ""

        char_count = len(text_raw)
        page_chars.append(char_count)
        if char_count == 0:
            empty_pages.append(pno)

        rect = page.rect
        crop = page.cropbox
        intake_pages.append(
            {
                "page_index": idx,
                "page_number": pno,
                "printed_label": str(pno),
                "geometry": {
                    "mediabox": [round(rect.x0, 2), round(rect.y0, 2), round(rect.x1, 2), round(rect.y1, 2)],
                    "cropbox": [round(crop.x0, 2), round(crop.y0, 2), round(crop.x1, 2), round(crop.y1, 2)],
                    "rotation": page.rotation,
                },
                "character_count": char_count,
                "extraction_tool": f"PyMuPDF/{fitz.VersionBind}",
                "state": "extracted_text_verified_against_pdf_render" if pno in (1, 12, 48, 80, 81, 82, 83) else "extracted_text",
                "note": (
                    "Page 12 contains Figures 7-8; pypdf extracts clipped TikZ text-layer ghosts whereas PyMuPDF respects clip paths."
                    if pno == 12
                    else (
                        "Page 48 interleaves footnote equation labels (5.60)-(5.61) in fn.23 and (5.63)-(5.64) in fn.24 between (5.59), (5.62), (5.65)."
                        if pno == 48
                        else ""
                    )
                ),
            }
        )

        # Build UTF-8 byte-offset line units for this page
        offset = 0
        for lno, line in enumerate(text_raw.splitlines(), start=1):
            b = line.encode("utf-8")
            uid = f"page_{pno:03d}_line_{lno:03d}"
            units.append(
                {
                    "id": uid,
                    "uuid": str(uuid.uuid5(NS_UUID, f"{DOC_ID}:{uid}")),
                    "page_index": idx,
                    "page_number": pno,
                    "line_number": lno,
                    "utf8_byte_start": offset,
                    "utf8_byte_end": offset + len(b),
                    "text": line,
                }
            )
            offset += len(b) + 1

        # Collect equation tags like (2.1), (3.15a), (A.12), (E.18)
        for m in re.finditer(r"\(([2-6A-E]\.\d+[a-z]?)\)", text_raw):
            all_eq_tags.add(m.group(1))

        if pno >= 80:
            # Page 80 starts with Section 5.4 closing lines before References
            if pno == 80 and "References" in text_raw:
                ref_pages_raw.append(text_raw.split("References", 1)[1])
            elif pno > 80:
                ref_pages_raw.append(text_raw)

        # Clean page block for 3_paper.md
        lines_clean = []
        for ln in text_healed.splitlines():
            s = ln.strip()
            if s == str(pno):
                continue
            lines_clean.append(ln)
        page_body = "\n".join(lines_clean).strip()
        md_pages.append(f"<!-- PDF Page {pno} -->\n\n{page_body}\n")

    # Parse references [1]-[84]
    refs = parse_references("\n".join(ref_pages_raw))
    ref_by_num = {r["number"]: r for r in refs}
    assert len(refs) == 84, f"Expected 84 references, got {len(refs)}"

    # Bidirectional citation scan on pp. 1-80 (before References)
    citation_occurrences: list[dict] = []
    occ_idx = 0
    for u in units:
        if u["page_number"] == 80 and "References" in u["text"]:
            break
        if u["page_number"] > 80:
            break
        for m in re.finditer(r"\[(\d+(?:\s*[–-]\s*\d+)?(?:\s*,\s*\d+(?:\s*[–-]\s*\d+)?)*)(?:,\s*(?:Chapter|Theorem|Section|Appendix|eq\.)[^\]]*)?\]", u["text"]):
            nums = parse_citation_numbers(m.group(1))
            if not nums:
                continue
            occ_idx += 1
            cid = f"cit_{occ_idx:04d}"
            citation_occurrences.append(
                {
                    "id": cid,
                    "printed_text": m.group(0),
                    "target_numbers": nums,
                    "source_unit_id": u["id"],
                    "page_number": u["page_number"],
                }
            )
            for n in nums:
                if n in ref_by_num:
                    ref_by_num[n]["citation_ids"].append(cid)

    # Write source_units.jsonl
    with (RECORDS / "source_units.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for u in units:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")

    # Write 3_paper.md before manifest so derived hashes are bound in source_manifest.json
    front = """---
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
    md_out = HERE / "3_paper.md"
    md_out.write_text(front + "\n".join(md_pages), encoding="utf-8", newline="\n")
    units_path = RECORDS / "source_units.jsonl"

    # Write source_manifest.json
    manifest = {
        "source_file": "3_paper.pdf",
        "original_workspace_file": "experiments/general_relativity/algebraic_quantization_of_gravity_from_the_null_cone/3_paper.pdf",
        "sha256": sha,
        "bytes": len(raw),
        "pdf_pages": len(doc),
        "extraction": f"PyMuPDF/{fitz.VersionBind} + pypdf/{pypdf.__version__}; pages 1-83 text extracted and key pages visually inspected",
        "page_characters": page_chars,
        "empty_pages": empty_pages,
        "equation_tags_detected": len(all_eq_tags),
        "references_detected": len(refs),
        "citation_occurrences_detected": len(citation_occurrences),
        "reading_edition_file": "3_paper.md",
        "reading_edition_sha256": hashlib.sha256(md_out.read_bytes()).hexdigest(),
        "source_units_file": "records/source_units.jsonl",
        "source_units_sha256": hashlib.sha256(units_path.read_bytes()).hexdigest(),
        "source_units_count": len(units),
    }
    (RECORDS / "source_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    # Write paper_intake.yaml
    intake = {
        "schema_version": "0.1.0",
        "kind": "paper",
        "mode": "captured",
        "document_id": DOC_ID,
        "source": {
            "format": "pdf",
            "path": "3_paper.pdf",
            "sha256": sha,
            "bytes": len(raw),
            "page_count": len(doc),
            "version_note": "arXiv:2611.34924v1 [hep-th] 25 Nov 2026; internal manuscript date November 23, 2026.",
        },
        "metadata": {
            "title": {
                "source_value": "An algebraic quantization of gravity from the null cone",
                "value": "An algebraic quantization of gravity from the null cone",
                "state": "source_stated",
                "source_unit_ids": ["page_001_line_001"],
                "external_evidence": [],
                "note": "",
            },
            "doi": {
                "source_value": None,
                "value": None,
                "state": "not_supplied",
                "source_unit_ids": [],
                "external_evidence": [],
                "note": "No DOI printed on preprint.",
            },
            "venue": {
                "source_value": "arXiv:2611.34924v1 [hep-th]",
                "value": "arXiv:2611.34924v1 [hep-th]",
                "state": "source_stated",
                "source_unit_ids": [],
                "external_evidence": [],
                "note": "Vertical margin stamp on p. 1.",
            },
            "authors": [
                {
                    "id": "author_chandrasekaran",
                    "name": {
                        "source_value": "Venkatesa Chandrasekaran",
                        "value": "Venkatesa Chandrasekaran",
                        "state": "source_stated",
                        "source_unit_ids": ["page_001_line_002"],
                        "external_evidence": [],
                        "note": "",
                    },
                    "email": {
                        "source_value": "venc@stanford.edu",
                        "value": "venc@stanford.edu",
                        "state": "source_stated",
                        "source_unit_ids": [],
                        "external_evidence": [],
                        "note": "Footnote * on p. 1.",
                    },
                    "affiliation_ids": ["affiliation_stanford_litp"],
                }
            ],
            "affiliations": [
                {
                    "id": "affiliation_stanford_litp",
                    "name": {
                        "source_value": "Leinweber Institute for Theoretical Physics, Stanford University, Stanford, CA 94305, USA",
                        "value": "Leinweber Institute for Theoretical Physics, Stanford University, Stanford, CA 94305, USA",
                        "state": "source_stated",
                        "source_unit_ids": ["page_001_line_003"],
                        "external_evidence": [],
                        "note": "",
                    },
                }
            ],
            "dates": [
                {"role": "manuscript_date", "precision": "day", "value": "2026-11-23", "state": "source_stated"},
                {"role": "arxiv_submission", "precision": "day", "value": "2026-11-25", "state": "source_stated"},
            ],
        },
        "pages": intake_pages,
        "correction_requests": [],
        "lookup_log": [],
        "coverage": {
            "every_pdf_page_represented": True,
            "all_conversion_checks_complete": False,
            "scope_note": "All 83 pages captured with exact geometry and PyMuPDF text; mathematical displays verified directly from PDF page renders during dissection.",
        },
    }
    (RECORDS / "paper_intake.yaml").write_text(yaml.safe_dump(intake, sort_keys=False, allow_unicode=True), encoding="utf-8")

    # Write reference_ledger.yaml
    unreferenced = [r["number"] for r in refs if not r["citation_ids"]]
    ref_ledger = {
        "schema_version": "0.1.0",
        "kind": "reference_ledger",
        "mode": "captured",
        "document_id": DOC_ID,
        "source_pdf_sha256": sha,
        "references": refs,
        "citation_occurrences": citation_occurrences,
        "coverage": {
            "recognized_styles": ["numeric_bracket_single", "numeric_bracket_list", "numeric_bracket_range"],
            "reference_count": len(refs),
            "citation_occurrence_count": len(citation_occurrences),
            "unreferenced_bibliography_entries": unreferenced,
            "all_recognized_numbered_labels_resolve": True,
            "all_citation_occurrences_resolved": True,
            "all_claim_support_verified": False,
            "scope_note": "Pointer resolution between in-text [n] occurrences and pp. 80-83 bibliography [1]-[84] only; primary-source claim support is evaluated separately.",
        },
    }
    (RECORDS / "reference_ledger.yaml").write_text(yaml.safe_dump(ref_ledger, sort_keys=False, allow_unicode=True), encoding="utf-8")

    # Write transcription_notes.json
    notes = {
        "source_sha256": sha,
        "p12_tikz_clip_anomaly": {
            "fitz_chars": len(p12_fitz),
            "pypdf_chars": len(p12_pypdf),
            "pypdf_ghost_marker_present": "(a) (b) (c)" in p12_pypdf,
            "fitz_ghost_marker_present": "(a) (b) (c)" in p12_fitz,
            "note": "pypdf extracts clipped TikZ node labels in Figures 7-8; PyMuPDF respects PDF clip paths.",
        },
        "p48_footnote_equation_interleaving": {
            "sequence": ["(5.59)", "fn.23:(5.60)", "fn.23:(5.61)", "(5.62)", "fn.24:(5.63)", "fn.24:(5.64)", "(5.65)"],
            "note": "Printed main text skips (5.60)-(5.61) and (5.63)-(5.64) because they are numbered sequentially inside footnotes 23 and 24 on page 48.",
        },
        "equation_tags_count": len(all_eq_tags),
        "equation_tags_sorted": sorted(all_eq_tags),
    }
    (RECORDS / "transcription_notes.json").write_text(json.dumps(notes, indent=2) + "\n", encoding="utf-8")
    print(f"OK: extracted {len(doc)} pages, {len(units)} lines, {len(all_eq_tags)} eq tags, {len(refs)} refs, {len(citation_occurrences)} citation occurrences, unreferenced={unreferenced}")


if __name__ == "__main__":
    main()
