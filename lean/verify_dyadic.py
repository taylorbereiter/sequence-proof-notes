"""Verify DyadicThreshold against pinned formal-conjectures and a local Hao Li source.

Usage: from the pinned formal-conjectures checkout, after installing its Lean
and mathlib, run `python PATH/verify_dyadic.py PATH/TO/HaoLi-A215926.lean`.
The supplied Hao Li file must be the exact bytes at the URL below. The script
does not download, modify or redistribute that file. The locally generated
support module combines its helper declarations with the original pinned
definition of OeisA215926.a imported from formal-conjectures.
"""

import argparse
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

FC_REV = "9097e2f90e66d2f6244209cb1c07f7120d17ec53"
SOURCE_URL = "https://raw.githubusercontent.com/Leo309/lean-open-problems/b9574732725ecd12aad97a4024f856b78321504b/a215926/A215926.lean"
SHA256 = "a556a3d3473e4d4d3304c95f31ea9d10a9502e2eb9cce7b5ea85ce3952092b8a"
FC_MODULE = "FormalConjectures.OEIS.«215926»"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="local copy of the pinned Hao Li source")
    parser.add_argument("--local-packages", type=Path, help="optional pinned Lake overrides for a local build cache")
    args = parser.parse_args()
    lake = ["lake"]
    if args.local_packages:
        lake.append("--packages=" + str(args.local_packages.resolve()))
    current_revision = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if current_revision != FC_REV:
        raise SystemExit(f"Run in formal-conjectures at {FC_REV}; found {current_revision}.")
    source = args.source.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(source).hexdigest() != SHA256:
        raise SystemExit(f"Hao Li source digest mismatch. Use {SOURCE_URL}.")
    original = source.decode("utf-8")
    start = original.index("/-- A number is almost perfect")
    end = original.index("lemma a_le_self", start)
    header = f"import {FC_MODULE}\nimport Mathlib.Tactic\nopen scoped ArithmeticFunction.sigma\nnamespace OeisA215926\n"
    support = header + original[start:end] + "\nend OeisA215926\n"
    cache = Path(".lake/build/lib/lean")
    if not (cache / "FormalConjecturesUtil.olean").is_file():
        subprocess.run([*lake, "build", "FormalConjecturesUtil"], check=True)
    module_path = Path("FormalConjectures/OEIS/215926")
    target = (cache / module_path).with_suffix(".olean")
    if not target.is_file():
        target.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([*lake, "env", "lean", "-o", target, module_path.with_suffix(".lean")], check=True)
    base_path = subprocess.check_output([*lake, "env", "lean", "--print-prefix"], text=True).strip()
    # Lake prints the complete project search path through `lake env`.
    lean_path = subprocess.check_output([*lake, "env", sys.executable, "-c", "import os; print(os.environ.get('LEAN_PATH',''))"], text=True).strip()
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        module = root / "HaoA215926Support.lean"
        module.write_text(support, encoding="utf-8")
        env = os.environ.copy()
        env["LEAN_PATH"] = str(root) + os.pathsep + lean_path
        compiler = Path(base_path) / "bin" / ("lean.exe" if os.name == "nt" else "lean")
        subprocess.run([compiler, "-R", root, "-o", root/"HaoA215926Support.olean", module], env=env, check=True)
        theorem = Path(__file__).resolve().with_name("DyadicThreshold.lean")
        subprocess.run([compiler, theorem], env=env, check=True)


if __name__ == "__main__":
    main()
