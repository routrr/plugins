"""SessionStart: tell Claude the current time and the user's role. Never fails the session."""
import sys

import common


def build_context(mode):
    parts = [common.time_line(), common.role_line()]
    if mode != "off":
        parts.append(
            f"decs-web is active (mode: {mode}). Messages starting with q: skip web search; v: forces verification."
        )
    return "\n".join(p for p in parts if p)


def main():
    common.read_stdin_json()
    common.emit("SessionStart", build_context(common.account_mode()))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
