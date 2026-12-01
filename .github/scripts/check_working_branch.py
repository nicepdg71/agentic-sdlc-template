#!/usr/bin/env python3
"""
Agentic SDLC Fail-Closed Working Branch Guard (v1.1.0)
Prevents direct implementation or commits on protected branches (e.g. main, master, release/*).
Reads protected branch rules from project.yaml and validates the current Git working branch.
"""

import sys
import re
import fnmatch
import argparse
import subprocess
from pathlib import Path

# Ensure UTF-8 output even on Windows consoles
if sys.stdout.encoding != "utf-8" and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO_ROOT = Path(__file__).resolve().parent.parent.parent

DEFAULT_PROTECTED_BRANCHES = ["main", "master", "release/*"]
ALLOWED_BRANCH_PREFIXES = (
    "feat/",
    "change/",
    "fix/",
    "hotfix/",
    "docs/",
    "refactor/",
    "test/",
    "chore/",
    "ci/",
    "infra/",
)


def load_protected_branches(root_dir: Path) -> list[str]:
    project_yaml = root_dir / "project.yaml"
    if not project_yaml.is_file():
        return list(DEFAULT_PROTECTED_BRANCHES)

    try:
        import yaml

        with open(project_yaml, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        git_cfg = data.get("git", {})
        protected = git_cfg.get("protected_branches")
        if isinstance(protected, list) and protected:
            return [str(b).strip() for b in protected if str(b).strip()]
    except ImportError:
        with open(project_yaml, "r", encoding="utf-8") as f:
            content = f.read()
        match = re.search(r"protected_branches:\s*\[([^\]]+)\]", content)
        if match:
            items = [
                item.strip().strip('"').strip("'")
                for item in match.group(1).split(",")
                if item.strip()
            ]
            if items:
                return items
    except Exception:
        pass

    return list(DEFAULT_PROTECTED_BRANCHES)


def get_current_branch(root_dir: Path) -> str:
    res = subprocess.run(
        ["git", "-C", str(root_dir), "rev-parse", "--abbrev-ref", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    )
    return res.stdout.strip()


def is_protected(branch: str, patterns: list[str]) -> bool:
    for pattern in patterns:
        if fnmatch.fnmatch(branch, pattern):
            return True
    return False


def suggest_branch_name(cycle_id: str | None) -> str:
    if cycle_id and cycle_id.upper().startswith("CR-"):
        return f"change/{cycle_id.upper()}-<short-slug>"
    if cycle_id:
        return f"feat/{cycle_id}-<short-slug>"
    return "change/CR-XXXX-<short-slug> (or feat/INIT-001-<short-slug>)"


def main():
    parser = argparse.ArgumentParser(
        description="Verify current Git branch is a valid non-protected working branch."
    )
    parser.add_argument(
        "--cycle",
        default=None,
        help="Active SDLC Cycle ID (e.g. INIT-001, CR-0001)",
    )
    parser.add_argument(
        "--root",
        default=str(REPO_ROOT),
        help="Repository root path",
    )
    parser.add_argument(
        "--strict-naming",
        action="store_true",
        help="Also fail if branch does not match standard prefix naming convention",
    )

    args = parser.parse_args()
    root_dir = Path(args.root)
    protected_patterns = load_protected_branches(root_dir)

    print("=" * 65)
    print(" Agentic SDLC Working Branch Guard (Fail-Closed)")
    print("=" * 65)

    try:
        current_branch = get_current_branch(root_dir)
    except Exception as e:
        print(f"[BLOCKED] Failed to determine current Git branch: {e}")
        print("Ensure this directory is a valid Git repository before implementation.")
        sys.exit(1)

    print(f"Current Branch:     {current_branch}")
    print(f"Protected Patterns: {', '.join(protected_patterns)}")
    if args.cycle:
        print(f"Active Cycle ID:    {args.cycle}")
    print("-" * 65)

    if current_branch == "HEAD":
        print("[BLOCKED] PROTECTED BRANCH GUARD TRIGGERED")
        print("Reason: Repository is in DETACHED HEAD state.")
        print(f"Action: Create and switch to a working branch first:")
        print(f"        git checkout -b {suggest_branch_name(args.cycle)}")
        sys.exit(1)

    if is_protected(current_branch, protected_patterns):
        print("[BLOCKED] PROTECTED BRANCH GUARD TRIGGERED")
        print(
            f"Reason: Direct implementation or commits on protected branch '{current_branch}' are strictly prohibited (Rule 05)."
        )
        print("Action: Create and switch to a dedicated working branch before modifying any files:")
        print(f"        git checkout -b {suggest_branch_name(args.cycle)}")
        sys.exit(1)

    warnings = []
    if not current_branch.startswith(ALLOWED_BRANCH_PREFIXES):
        msg = (
            f"Branch '{current_branch}' does not start with a standard prefix "
            f"({', '.join(ALLOWED_BRANCH_PREFIXES)})."
        )
        if args.strict_naming:
            print(f"[BLOCKED] {msg}")
            sys.exit(1)
        warnings.append(msg)

    if args.cycle and args.cycle.upper().startswith("CR-"):
        if args.cycle.lower() not in current_branch.lower():
            msg = (
                f"Active change cycle '{args.cycle}' is not referenced in branch name '{current_branch}'. "
                f"Recommended: change/{args.cycle.upper()}-<short-slug>"
            )
            if args.strict_naming:
                print(f"[BLOCKED] {msg}")
                sys.exit(1)
            warnings.append(msg)

    for w in warnings:
        print(f"[WARN]  {w}")

    print(f"[PASSED] Working branch '{current_branch}' is authorized for implementation.")
    sys.exit(0)


if __name__ == "__main__":
    main()
