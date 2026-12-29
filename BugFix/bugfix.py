#!/usr/bin/env python3
"""Fix harmless, common Python source issues.

Repairs trailing whitespace and ensures a final newline. Pass paths or directories:
    python bugfix.py src tests
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable


def python_files(paths: Iterable[Path]) -> Iterable[Path]:
    """Yield Python files from files or directories."""
    seen: set[Path] = set()
    for path in paths:
        candidates = [path] if path.is_file() else path.rglob("*.py")
        for candidate in candidates:
            candidate = candidate.resolve()
            if candidate.suffix == ".py" and candidate not in seen:
                seen.add(candidate)
                yield candidate


def fix_file(path: Path) -> bool:
    """Clean a Python file and report whether it changed."""
    original = path.read_text(encoding="utf-8")
    fixed = "\n".join(line.rstrip() for line in original.splitlines())
    if original:
        fixed = fixed.rstrip("\n") + "\n"

    if fixed == original:
        return False

    path.write_text(fixed, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Fix common formatting bugs in Python files")
    parser.add_argument("paths", nargs="*", default=[Path(".")], type=Path)
    args = parser.parse_args()

    changed = 0
    for path in python_files(args.paths):
        try:
            if fix_file(path):
                print(f"Fixed: {path}")
                changed += 1
        except (OSError, UnicodeDecodeError) as exc:
            print(f"Skipped {path}: {exc}")

    print(f"Done — fixed {changed} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
