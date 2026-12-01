#!/usr/bin/env python3
"""Check every agent and skill is well formed and follows the shared rules.

Run: python3 tools/validate.py   (exit 0 when everything passes)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def check_agents():
    errs, names = [], []
    for p in sorted((ROOT / ".claude" / "agents").glob("*.md")):
        t = p.read_text()
        fm = frontmatter(t)
        if not fm:
            errs.append(f"{p.name}: missing frontmatter")
            continue
        for k in ("name", "description", "tools"):
            if not fm.get(k):
                errs.append(f"{p.name}: missing '{k}'")
        if fm.get("name") != p.stem:
            errs.append(f"{p.name}: name should match the file name")
        for ref in ("ops/AGENT-RULES.md", "org/PROFILE.md"):
            if ref not in t:
                errs.append(f"{p.name}: must point to {ref}")
        names.append(fm.get("name"))
    return errs, names


def check_skills():
    errs, names = [], []
    for p in sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md")):
        fm = frontmatter(p.read_text())
        if not fm:
            errs.append(f"{p.parent.name}: missing frontmatter")
            continue
        if fm.get("name") != p.parent.name:
            errs.append(f"{p.parent.name}: name should match the folder")
        if not p.parent.name.startswith("np-"):
            errs.append(f"{p.parent.name}: skill folders start with np-")
        if len(fm.get("description", "")) < 40:
            errs.append(f"{p.parent.name}: description too short to route on")
        names.append(fm.get("name"))
    return errs, names


def check_references(skills):
    errs = []
    for p in (ROOT / ".claude" / "agents").glob("*.md"):
        for ref in re.findall(r"\bnp-[a-z]+\b", p.read_text()):
            if ref not in skills:
                errs.append(f"{p.name}: refers to unknown skill {ref}")
    return errs


def main():
    a_err, agents = check_agents()
    s_err, skills = check_skills()
    errs = a_err + s_err + check_references(set(skills))
    print(f"{len(agents)} agents, {len(skills)} skills checked")
    for e in errs:
        print("FAIL", e)
    if not errs:
        print("all checks passed")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
