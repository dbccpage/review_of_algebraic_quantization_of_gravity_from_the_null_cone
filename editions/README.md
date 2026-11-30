# Source editions

The public notes use the merged review from Omega Codex PR #715 at `2dbbd05fda3c954099d8953aadaac5ced6e01da9`. It distinguishes the Schwarzschild coefficient identities (C11) from the cited saddle application (C11a). This repository contains every tracked file in the linked experiment on `main` at `b22e001fd996014edbd541f32450516130f83bb3` and at review head `cb99e5b259612dbc20867cbd98bad1114af8ea86`. The default edition is `merged_review`. The earlier editions are available by selecting `--edition main` or `--edition review`. All three editions have 28 files. Seventeen files changed between the first two editions. The pinned paper is Chandrasekaran's arXiv v1. The dissection, claim records, checks, and Lean helpers are the reviewers' work. The imported review code carries the [upstream license](../replay/LICENSE).

The [inventory](inventory.json) pairs each historical path with its public filename and the SHA-256 value for each edition. The reader-facing notes use plain filenames. The receipts, PDFs, extracted paper and source units preserve their original bytes and historical identifiers. The reader PDF's source hash binds the restored dissection. The archives hold original variants needed to restore the editions. The small Pydantic model included here is the original dependency of the receipt checker.

With Python 3.12 and Lean 4.33.0 on PATH, run the corrected audit from the public repository root.

```sh
python -m pip install -r notes/requirements.txt
python notes/checks.py
python notes/checks.py --selftest
python notes/paper_rewritten_checks.py
```

To inspect the originally recorded hashes or run the historical edition builders, restore any edition into a fresh directory. The command prints the path to its review.

```sh
python tools/restore_notes.py /tmp/null-cone-main --edition main
python tools/restore_notes.py /tmp/null-cone-reviewed --edition review
python tools/restore_notes.py /tmp/null-cone-merged --edition merged_review
```

For a new execution receipt, `python notes/checks.py --workspace /tmp/null-cone-new --emit-receipt` retains the generated files. The optional PDF renderer additionally uses Pandoc, Playwright and Chromium. The archived Rust claim-DAG receipt records a historical validation in Omega Codex.
