"""Shared helpers for decs-web hooks. Python standard library only."""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG_DIR = Path(os.environ.get("DECS_WEB_CONFIG_DIR", Path.home() / ".config" / "decs-web"))
MODES = ("on", "off", "auto", "strict")
DEFAULT_MODE = "on"

IST = timezone(timedelta(hours=5, minutes=30), "IST")

# Prompts that are purely about local files or code: no web search needed.
LOCAL_ONLY = re.compile(
    r"^\s*(refactor|rename|run (the )?tests?|fix (the |this )?(bug|test|lint|build)|lint|format|"
    r"explain (this|the) (file|function|code|diff)|git\b|commit\b|push\b|rebase\b|"
    r"review (this|the|my) (diff|pr|code|change))",
    re.IGNORECASE,
)

# In "auto" mode only these prompts get the directive.
TIME_SENSITIVE = re.compile(
    r"\b(latest|current(ly)?|today|now|this (week|month|year)|recent(ly)?|news|price[sd]?|cost[s]?|"
    r"version|release[sd]?|update[sd]?|who is|ceo|president|minister|law|policy|rule[s]?|"
    r"rate[s]?|deadline|schedule|20[2-9]\d)\b",
    re.IGNORECASE,
)


def read_stdin_json():
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def read_text(path):
    try:
        return Path(path).read_text(encoding="utf-8").strip()
    except Exception:
        return ""


def account_mode():
    mode = read_text(CONFIG_DIR / "mode").lower()
    return mode if mode in MODES else DEFAULT_MODE


def role_line():
    role = read_text(CONFIG_DIR / "role.md")
    return f"Role: {role}" if role else ""


def directive():
    return read_text(HERE / "directive.txt")


def time_line(now=None):
    now = now or datetime.now(timezone.utc)
    return (
        f"Current time: {now.strftime('%Y-%m-%d %H:%M')} UTC / "
        f"{now.astimezone(IST).strftime('%Y-%m-%d %H:%M')} IST."
    )


def emit(event, context):
    """Print the hook's JSON output. Empty context prints nothing."""
    if not context:
        return
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": context}}))
