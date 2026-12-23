"""Tests for the decs-web hook scripts. Run: python3 -m unittest discover tests"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "decs-web" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import on_prompt_submit as ops  # noqa: E402


def run_hook(script, payload, config_dir):
    env = dict(os.environ, DECS_WEB_CONFIG_DIR=str(config_dir))
    p = subprocess.run(
        [sys.executable, str(SCRIPTS / script)],
        input=json.dumps(payload) if payload is not None else "not json",
        capture_output=True, text=True, env=env, timeout=10,
    )
    return p.returncode, p.stdout


class Decide(unittest.TestCase):
    def test_default_on_injects(self):
        self.assertEqual(ops.decide("What is the repo rate?", "on"), (True, False))

    def test_q_prefix_skips(self):
        self.assertEqual(ops.decide("q: what is 2+2", "strict"), (False, False))

    def test_v_prefix_is_strict_even_when_off(self):
        self.assertEqual(ops.decide("v: who is the CEO of X", "off"), (True, True))

    def test_local_only_skips(self):
        for p in ["refactor this function", "run tests", "git status please", "explain this file"]:
            self.assertEqual(ops.decide(p, "on"), (False, False), p)

    def test_off_skips(self):
        self.assertEqual(ops.decide("latest news", "off"), (False, False))

    def test_auto_only_time_sensitive(self):
        self.assertEqual(ops.decide("latest Python version?", "auto"), (True, False))
        self.assertEqual(ops.decide("write a haiku about rain", "auto"), (False, False))

    def test_strict_mode(self):
        self.assertEqual(ops.decide("price of gold", "strict"), (True, True))


class Scripts(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cfg = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_prompt_hook_outputs_context_json(self):
        code, out = run_hook("on_prompt_submit.py", {"prompt": "current gold price"}, self.cfg)
        self.assertEqual(code, 0)
        data = json.loads(out)
        ctx = data["hookSpecificOutput"]["additionalContext"]
        self.assertEqual(data["hookSpecificOutput"]["hookEventName"], "UserPromptSubmit")
        self.assertIn("Search the web", ctx)
        self.assertIn("IST", ctx)

    def test_prompt_hook_q_prints_nothing(self):
        code, out = run_hook("on_prompt_submit.py", {"prompt": "q: hi"}, self.cfg)
        self.assertEqual((code, out), (0, ""))

    def test_role_and_mode_files(self):
        (self.cfg / "mode").write_text("strict")
        (self.cfg / "role.md").write_text("You are an expert in Indian tax law.")
        code, out = run_hook("on_prompt_submit.py", {"prompt": "GST rate on gold"}, self.cfg)
        ctx = json.loads(out)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Role: You are an expert in Indian tax law.", ctx)
        self.assertIn("Strict this turn", ctx)

    def test_bad_stdin_never_fails(self):
        for script in ["on_prompt_submit.py", "on_session_start.py"]:
            code, _ = run_hook(script, None, self.cfg)
            self.assertEqual(code, 0, script)

    def test_session_start(self):
        code, out = run_hook("on_session_start.py", {"source": "startup"}, self.cfg)
        data = json.loads(out)
        self.assertEqual(data["hookSpecificOutput"]["hookEventName"], "SessionStart")
        self.assertIn("UTC", data["hookSpecificOutput"]["additionalContext"])


if __name__ == "__main__":
    unittest.main()
