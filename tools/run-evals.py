#!/usr/bin/env python3
"""Run the eval suite against the plugin without shipping the suite in it.

`claude plugin eval` only reads an eval dir inside the plugin root and refuses a symlink
that points out of it. The suite lives in evals/ at the repository root so that the
published package does not carry it. This script copies the plugin and the suite into a
temporary folder, runs the command there and copies the results back to evals/results/.

    python3 tools/run-evals.py --tag core --ablation with-without --judge-model haiku

Every argument is passed on to `claude plugin eval`; give paths as absolute paths, because the
command runs in the temporary folder. --no-publish and --trust-plugin are
added, because the copy is a new folder each time and holds only this repository's files.
The token a parent Claude Code session injects is removed from the environment; the child
cannot use it.
"""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "klicktipp"
EVALS = ROOT / "evals"
STRIP = ("ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL", "CLAUDE_CODE_CHILD_SESSION")

args = sys.argv[1:]
for flag in ("--no-publish", "--trust-plugin"):
    if flag not in args:
        args.append(flag)
env = {k: v for k, v in os.environ.items() if k not in STRIP}

with tempfile.TemporaryDirectory(prefix="klicktipp-evals-") as tmp:
    stage = Path(tmp).resolve() / "klicktipp"
    shutil.copytree(PLUGIN, stage, ignore=lambda d, names: ["evals"] if Path(d) == PLUGIN else [])
    shutil.copytree(EVALS, stage / "evals", ignore=shutil.ignore_patterns("results"))
    code = subprocess.run(["claude", "plugin", "eval", ".", *args], cwd=stage, env=env).returncode
    results = stage / "evals" / "results"
    if results.is_dir():
        shutil.copytree(results, EVALS / "results", dirs_exist_ok=True)
        for run in sorted(results.iterdir()):
            print(f"results: {EVALS / 'results' / run.name}", file=sys.stderr)
sys.exit(code)
