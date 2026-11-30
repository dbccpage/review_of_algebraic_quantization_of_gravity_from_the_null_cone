"""Run the standalone replay's deliberate-error checks from the audit directory."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[1] / "replay/verification/mutations.py"), run_name="__main__")
