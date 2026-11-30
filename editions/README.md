# Source editions

The public notes use the corrected review from Omega Codex PR #715. This repository contains every tracked file in the linked experiment on `main` at `b22e001fd996014edbd541f32450516130f83bb3` and at review head `cb99e5b259612dbc20867cbd98bad1114af8ea86`. Each edition has 28 files. Seventeen changed between them. The pinned paper is Chandrasekaran's arXiv v1. The dissection, claim records, checks, and Lean helpers are the reviewers' work. The imported review code carries the [upstream license](../replay/LICENSE).

The [inventory](inventory.json) pairs each historical path with its public filename and both SHA-256 values. The reader-facing notes use plain filenames. The receipts, PDFs, extracted paper and source units preserve their original bytes and historical identifiers. The reader PDF's source hash binds the restored dissection. The archive holds only original variants needed to restore the editions. The small Pydantic model included here is the original dependency of the receipt checker.

With Python 3.12 and Lean 4.33.0 on PATH, run the corrected audit from the public repository root.

```sh
python -m pip install -r notes/requirements.txt
python notes/checks.py
python notes/checks.py --selftest
python notes/paper_rewritten_checks.py
```

To inspect the originally recorded hashes or run the historical edition builders, restore either edition into a fresh directory. The command prints the path to its review.

```sh
python tools/restore_notes.py /tmp/null-cone-main --edition main
python tools/restore_notes.py /tmp/null-cone-reviewed --edition review
```

For a new execution receipt, `python notes/checks.py --workspace /tmp/null-cone-new --emit-receipt` retains the generated files. The optional PDF renderer additionally uses Pandoc, Playwright and Chromium. The archived Rust claim-DAG receipt records a historical validation in Omega Codex.
