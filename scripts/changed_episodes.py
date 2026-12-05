#!/usr/bin/env python3
"""Which episodes a change touches — used by the PR check (.github/workflows/mystery-cloud.yml).

  python3 scripts/changed_episodes.py --base origin/main            # JSON list, e.g. ["ep02-yiya-murano"]
  python3 scripts/changed_episodes.py --base <sha> --github-output  # also writes episodes=… to $GITHUB_OUTPUT

Rules:
- every existing episodes/<ep>/ folder with a changed file is checked (a deleted episode is skipped);
- a change to shared code (anything outside episodes/ that is not documentation or research data) also checks
  the reference episode ep01-somerton, because shared scripts, thumbkit and the workflow affect every episode;
- documentation-only changes check no episode (the unit tests still run).
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
REFERENCE = "ep01-somerton"
EPISODE_DIR = re.compile(r"^episodes/(ep[0-9]{2,}-[a-z0-9]+(?:-[a-z0-9]+)*)/")
# Paths that cannot change how an episode builds or renders.
NON_CODE = (
    re.compile(r"^docs/"),
    re.compile(r"^data/topics/"),
    re.compile(r"^data/benchmark/"),
    re.compile(r"^notebooks/"),
    re.compile(r"^\.agents/"),
    re.compile(r"^\.claude/"),
    re.compile(r"^[^/]+\.md$"),          # README.md, CLAUDE.md, STATUS.md, AGENTS.md
    re.compile(r"^skills-lock\.json$"),
)


def classify(paths, existing):
    """paths: changed file paths (repo-relative). existing: episode slugs present in the checkout."""
    episodes, shared = set(), False
    for p in paths:
        m = EPISODE_DIR.match(p)
        if m:
            episodes.add(m.group(1))
        elif not any(rx.match(p) for rx in NON_CODE):
            shared = True
    if shared:
        episodes.add(REFERENCE)
    return sorted(e for e in episodes if e in existing)


def changed_paths(base):
    out = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...HEAD"],
        cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout
    return [line for line in out.splitlines() if line.strip()]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True, help="git ref or sha to compare against (merge base is used)")
    ap.add_argument("--github-output", action="store_true", help="append episodes=<json> to $GITHUB_OUTPUT")
    args = ap.parse_args()
    existing = {p.name for p in (ROOT / "episodes").iterdir() if p.is_dir()}
    paths = changed_paths(args.base)
    result = classify(paths, existing)
    print(f"{len(paths)} changed files → episodes to check: {result or 'none'}", file=sys.stderr)
    print(json.dumps(result))
    if args.github_output:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
            fh.write(f"episodes={json.dumps(result)}\n")


if __name__ == "__main__":
    main()
