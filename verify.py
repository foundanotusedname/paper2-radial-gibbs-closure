"""Run the formal checks and numerical examples from the release root."""
import argparse
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--bin", help="Lean 4.19.0 bin directory, if absent from PATH")
args = parser.parse_args()
root = Path(__file__).resolve().parent
for group in ("lean", "scripts"):
    cmd = [sys.executable, "-X", "utf8", "-B", str(root / group / "verify.py")]
    if group == "lean" and args.bin:
        cmd += ["--bin", str(Path(args.bin).resolve())]
    subprocess.run(cmd, check=True)
print("Lean and Python checks passed.")
