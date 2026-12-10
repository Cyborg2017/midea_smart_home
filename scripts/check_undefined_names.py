#!/usr/bin/env python3
"""
Fail on undefined names in the integration code.
- Parse every Python file under custom_components/midea_smart_home
- Report only pyflakes `UndefinedName` messages
- Exit 1 when any undefined name is found

An undefined name in an annotation is not a cosmetic problem. On Python 3.13,
the version Home Assistant ships, a function annotation is evaluated while the
class body executes, so a missing `from typing import Any` makes the whole
platform module fail to import. `async_forward_entry_setups` forwards every
platform in a single call, so one broken module takes the entire config entry
down and every entity of the integration turns unavailable.

`format_code.py` only normalises whitespace and cannot catch this, and the
integration is not type checked in CI.

Only `UndefinedName` is reported on purpose. The remaining pyflakes findings
(unused imports, star imports in device_mapping) are pre-existing noise that is
not a runtime risk, so they are ignored instead of forcing a repo-wide cleanup
in the same change.

Usage: python scripts/check_undefined_names.py
"""

import ast
import sys
from pathlib import Path

try:
    from pyflakes.checker import Checker
    from pyflakes.messages import UndefinedName
except ImportError:  # pragma: no cover - depends on the local environment
    print("[ERROR] pyflakes is not installed, cannot check for undefined names.")
    print("   Run: python -m pip install pyflakes")
    sys.exit(2)


def check_file(file_path: Path, repo_root: Path) -> list:
    """Return the undefined name messages found in a single file."""
    try:
        source = file_path.read_text(encoding="utf-8")
        tree = ast.parse(source, filename=str(file_path))
    except SyntaxError as err:
        return [f"{file_path.relative_to(repo_root)}:{err.lineno}: syntax error: {err.msg}"]

    checker = Checker(tree, filename=str(file_path))
    messages = []
    for message in checker.messages:
        if isinstance(message, UndefinedName):
            messages.append(
                "%s:%d:%d: %s"
                % (
                    file_path.relative_to(repo_root),
                    message.lineno,
                    message.col,
                    message.message % message.message_args,
                )
            )
    return messages


def main():
    repo_root = Path(__file__).parent.parent
    base_path = repo_root / "custom_components" / "midea_smart_home"

    py_files = sorted(base_path.rglob("*.py"))

    print(f"Checking {len(py_files)} Python files for undefined names...")

    found = []
    for py_file in py_files:
        found.extend(check_file(py_file, repo_root))

    if found:
        print("  The following undefined names were found:")
        for item in found:
            print(f"    {item}")
        print(f"\n[ERROR] Found {len(found)} undefined name reference(s).")
        print("   Import the name, or the module will raise NameError when imported.")
        sys.exit(1)

    print("\n[OK] No undefined names.")


if __name__ == "__main__":
    main()
