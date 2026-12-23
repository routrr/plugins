"""UserPromptSubmit: add the search-first directive when this turn needs it.

Precedence: message prefix (q: / v:) > account mode (~/.config/decs-web/mode) > default "on".
Never blocks a prompt; on any error it exits 0 with no output.
"""
import sys

import common


def decide(prompt, mode):
    """Return (inject, strict) for this prompt and account mode."""
    p = (prompt or "").lstrip()
    low = p.lower()
    if low.startswith("q:"):
        return False, False
    if low.startswith("v:"):
        return True, True
    if mode == "off":
        return False, False
    if common.LOCAL_ONLY.search(p):
        return False, False
    if mode == "auto":
        return bool(common.TIME_SENSITIVE.search(p)), False
    return True, mode == "strict"


def build_context(prompt, mode):
    inject, strict = decide(prompt, mode)
    if not inject:
        return ""
    parts = [common.directive(), common.time_line(), common.role_line()]
    if strict:
        parts.append("Strict this turn: use the decs-web verify skill for every claim that can change.")
    return "\n".join(p for p in parts if p)


def main():
    data = common.read_stdin_json()
    common.emit("UserPromptSubmit", build_context(data.get("prompt", ""), common.account_mode()))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
