import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run():
    return subprocess.run([sys.executable, str(ROOT / "tools" / "validate.py")], capture_output=True, text=True)


def test_all_checks_pass():
    r = run()
    assert r.returncode == 0, r.stdout


def test_counts():
    assert "8 agents, 10 skills checked" in run().stdout


def test_rules_keep_humans_in_charge():
    rules = (ROOT / "ops" / "AGENT-RULES.md").read_text()
    assert "Nothing leaves without a human" in rules
    assert "Protect the people we serve" in rules


def test_profile_template_has_approvers():
    assert "People who approve" in (ROOT / "org" / "PROFILE.md").read_text()
