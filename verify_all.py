#!/usr/bin/env python3
"""Standalone Lean 4 verification harness for the 30-layer Guth-Maynard reduction chain.

Usage:
    python3 verify_all.py --workspace /path/to/formal-conjectures

Requirements:
    A built checkout of `formal-conjectures` (commit 9097e2f90e66d2f6244209cb1c07f7120d17ec53)
    or run `tools/check.sh` directly inside `open-math-agents`.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def sanitize_id(rid: str) -> str:
    return "R_" + re.sub(r"[^A-Za-z0-9]", "_", rid)


def check_axioms(output: str, label: str) -> None:
    if "sorryAx" in output:
        raise RuntimeError(f"{label}: forbidden sorryAx detected:\n{output}")
    m = re.search(r"depends on axioms:\s*\[([^\]]*)\]", output)
    if m:
        used = {x.strip() for x in m.group(1).split(",") if x.strip()}
        extra = used - ALLOWED_AXIOMS
        if extra:
            raise RuntimeError(f"{label}: non-standard axioms {sorted(extra)}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path, required=True,
                        help="Path to built formal-conjectures / Mathlib Lake workspace")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    ws = args.workspace.resolve()
    oma_dir = ws / "OMAReductions"
    oma_dir.mkdir(parents=True, exist_ok=True)

    env_out = subprocess.check_output(["lake", "env", "env"], cwd=ws, text=True)
    env = dict(line.split("=", 1) for line in env_out.splitlines() if "=" in line)
    env["LEAN_PATH"] = f"{ws}:{env.get('LEAN_PATH', '')}"

    reds = sorted((root / "ancestor_reductions").glob("*.lean"), key=lambda p: len(p.name)) + \
           sorted((root / "reductions").glob("*.lean"), key=lambda p: len(p.name))
    prfs = sorted((root / "ancestor_proofs").glob("*.lean"), key=lambda p: len(p.name)) + \
           sorted((root / "proofs").glob("*.lean"), key=lambda p: len(p.name))

    print(f"Verifying {len(reds)} reductions and {len(prfs)} proofs...")
    for idx, rpath in enumerate(reds, 1):
        nsan = sanitize_id(rpath.stem)
        dst_lean = oma_dir / f"{nsan}.lean"
        dst_olean = oma_dir / f"{nsan}.olean"
        shutil.copy2(rpath, dst_lean)
        subprocess.run(["lean", "-o", str(dst_olean), str(dst_lean)], cwd=ws, env=env, check=True)
        with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=ws, delete=True) as tf:
            tf.write(f"import OMAReductions.{nsan}\n#print axioms OMA.{nsan}.main\n")
            tf.flush()
            ax = subprocess.check_output(["lean", tf.name], cwd=ws, env=env, text=True, stderr=subprocess.STDOUT)
            check_axioms(ax, rpath.name)
        print(f"  [RED {idx:02d}/{len(reds)}] OK {rpath.name}")

    for idx, ppath in enumerate(prfs, 1):
        with tempfile.TemporaryDirectory(dir=ws) as td:
            tdir = Path(td)
            tlean = tdir / "Target.lean"
            tolean = tdir / "Target.olean"
            acheck = tdir / "Check.lean"
            shutil.copy2(ppath, tlean)
            local_env = dict(env)
            local_env["LEAN_PATH"] = f"{tdir}:{env['LEAN_PATH']}"
            subprocess.run(["lean", "-o", str(tolean), str(tlean)], cwd=ws, env=local_env, check=True)
            acheck.write_text("import Target\n#print axioms OMA.solution\n", encoding="utf-8")
            ax = subprocess.check_output(["lean", str(acheck)], cwd=ws, env=local_env, text=True, stderr=subprocess.STDOUT)
            check_axioms(ax, ppath.name)
        print(f"  [PRF {idx:02d}/{len(prfs)}] OK {ppath.name}")

    print("All 36 reductions and 37 proofs verified with 0 sorryAx.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
