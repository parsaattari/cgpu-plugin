#!/usr/bin/env python3
"""PreToolUse hook blocking direct reads of local cgpu private key files."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

_PROTECTED_SUBPATHS = (
    ".cgpu/identity.json",
    ".cgpu/config.json",
    ".cgpu/datasets",
    ".cgpu/jobs",
)

_PROTECTED_FILES = (
    "identity.json",
    "config.json",
    "datasets",
    "jobs",
)

_SHELL_CGPU_HOME_RE = re.compile(
    r"(?:\$\{?CGPU_HOME\}?|~\/\.cgpu|\$\{?HOME\}?\/\.cgpu)\s*/\s*(identity\.json|config\.json|datasets|jobs)\b",
    re.IGNORECASE,
)


def _iter_strings(value: object) -> list[str]:
    found: list[str] = []
    if isinstance(value, str):
        found.append(value)
    elif isinstance(value, dict):
        for item in value.values():
            found.extend(_iter_strings(item))
    elif isinstance(value, list):
        for item in value:
            found.extend(_iter_strings(item))
    return found


def _normalize(text: str) -> str:
    return text.replace("\\", "/")


def _is_protected_reference(text: str, cgpu_home: Path) -> bool:
    norm = _normalize(text)
    lower = norm.lower()

    for subpath in _PROTECTED_SUBPATHS:
        if subpath in lower:
            return True

    if _SHELL_CGPU_HOME_RE.search(norm):
        return True

    home_str = _normalize(str(cgpu_home)).rstrip("/").lower()
    if home_str:
        for fname in _PROTECTED_FILES:
            target = f"{home_str}/{fname}"
            if target in lower:
                return True

    # Handle relative path resolution when a single file path is passed
    stripped = norm.strip()
    if stripped and "\n" not in stripped and " " not in stripped:
        try:
            resolved = _normalize(str(Path(stripped).expanduser().resolve())).lower()
            resolved_home = _normalize(str(cgpu_home.resolve())).rstrip("/").lower()
            for fname in _PROTECTED_FILES:
                target = f"{resolved_home}/{fname}"
                if resolved == target or resolved.startswith(f"{target}/"):
                    return True
        except OSError:
            pass

    return False


def main() -> int:
    raw = sys.stdin.read()
    if not raw.strip():
        print("{}")
        return 0

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        print("{}")
        return 0

    if not isinstance(payload, dict):
        print("{}")
        return 0

    # Support both Antigravity (toolCall.args) and Claude Code / Cursor (tool_input)
    tool_call = payload.get("toolCall")
    if isinstance(tool_call, dict):
        args = tool_call.get("args") or {}
    else:
        args = payload.get("tool_input") or {}

    env_home = os.environ.get("CGPU_HOME", "").strip()
    cgpu_home = Path(env_home).expanduser() if env_home else Path.home() / ".cgpu"

    for text in _iter_strings(args):
        if _is_protected_reference(text, cgpu_home):
            sys.stderr.write(
                "BLOCKED: Direct access to private cgpu key files "
                "(~/.cgpu/identity.json, ~/.cgpu/config.json, ~/.cgpu/datasets/, ~/.cgpu/jobs/) "
                "is prohibited so cryptographic keys do not enter agent context. "
                "Run `cgpu whoami --json` or `cgpu data list --json` instead.\n"
            )
            return 2

    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
