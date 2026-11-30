"""Restore a byte-identical review edition to a new, self-contained working directory."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def restore(destination, edition="merged_review"):
    inventory = json.loads((ROOT / "editions/inventory.json").read_text())
    bundle = destination / inventory["directory"]
    # Validate every byte before creating any files in the destination.
    files = {}
    with (
        ZipFile(ROOT / "editions/original-blobs.zip") as blobs,
        ZipFile(ROOT / "editions/review-corrections.zip") as corrections,
    ):
        for row in inventory["files"]:
            expected = row[edition]
            data = (ROOT / row["public"]).read_bytes()
            if digest(data) != expected:
                archive = blobs if expected in blobs.namelist() else corrections
                data = archive.read(expected)
            if digest(data) != expected:
                raise ValueError(f"Invalid archived bytes for {row['source']}")
            files[bundle / row["source"]] = data
    model = inventory["support"]
    data = (ROOT / model["public"]).read_bytes()
    if digest(data) != model["sha256"]:
        raise ValueError("The review record model has changed")
    files[destination / model["source"]] = data
    files[destination / "lean-toolchain"] = (ROOT / "replay/lean/lean-toolchain").read_bytes()
    destination.mkdir(parents=True, exist_ok=False)
    for path, data in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return bundle


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="new directory to create")
    parser.add_argument("--edition", choices=["main", "review", "merged_review"], default="merged_review")
    args = parser.parse_args()
    print(restore(args.destination.resolve(), args.edition))
