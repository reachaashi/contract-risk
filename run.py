"""One command: python run.py tests/contracts/01_master-service.pdf [more.pdf ...] [--side buyer|supplier]
   python run.py --all            # every PDF in tests/contracts (max 10)
   --auto-approve                 # skip the human review prompt (tests/demos only)"""
import argparse
from pathlib import Path

from agents import orchestrator

ap = argparse.ArgumentParser()
ap.add_argument("files", nargs="*")
ap.add_argument("--all", action="store_true")
ap.add_argument("--side", choices=["buyer", "supplier"], default="buyer")
ap.add_argument("--auto-approve", action="store_true")
a = ap.parse_args()
root = Path(__file__).resolve().parent
files = sorted((root / "tests" / "contracts").glob("*.pdf")) if a.all else [Path(f) for f in a.files]
orchestrator.run(files, a.side, "approve" if a.auto_approve else None)
