<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/banner-dark.svg">
  <img alt="nonprofit-agent-kit: eight Claude Code agents and ten skills that run a small nonprofit's grants, deadlines, partners and board." src=".github/banner-light.svg" width="100%">
</picture>

<p>
  <a href="https://github.com/joshuaforwork10-sys/nonprofit-agent-kit/actions/workflows/checks.yml"><img alt="checks" src="https://github.com/joshuaforwork10-sys/nonprofit-agent-kit/actions/workflows/checks.yml/badge.svg"></a>
  <img alt="Claude Code agents" src="https://img.shields.io/badge/Claude%20Code-8%20agents-2457E6">
  <img alt="Skills" src="https://img.shields.io/badge/skills-10-047857">
  <img alt="Human approval required" src="https://img.shields.io/badge/human-approves%20everything-B23A12">
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-475569">
</p>

<h1 align="left">nonprofit-agent-kit</h1>

A drop-in operations team for a small nonprofit. Eight Claude Code agents take on the paperwork that eats a founder's week (finding grants, drafting applications, keeping deadlines, writing to the community in every language you work in, preparing the board) and ten skills hold the know-how so every draft follows the same rules.

Fill in one profile, and the kit works for your organisation. The agents **draft, check and remind. They never submit, send, sign, pay or post.** A named person approves everything that leaves.

```mermaid
flowchart LR
    P[org/PROFILE.md<br/>who you are, who approves] --> M & C & F & R
    IN[Inputs<br/>funder sites, CSV exports, notes<br/>never participants' names] --> M & C & F & R
    subgraph Agents [Agents: draft, check, remind]
        M[Find money<br/>grant-scout, grant-writer]
        C[Stay compliant<br/>compliance-clerk, finance-assistant]
        F[People and partners<br/>community-comms, partnerships-coordinator]
        R[Show results<br/>outcomes-analyst, board-secretary]
    end
    M & C & F & R --> G{A person approves}
    G -->|yes| OUT[Submitted, sent, filed]
```

## Quickstart

You need [Claude Code](https://docs.anthropic.com/en/docs/claude-code). Nothing else to install.

```bash
git clone https://github.com/joshuaforwork10-sys/nonprofit-agent-kit && cd nonprofit-agent-kit
# 1. Fill in org/PROFILE.md (see examples/PROFILE.example.md)
claude
```

Then ask for an agent by name:

```text
> Use the grant-scout agent for this week's scan.
> Use the grant-writer agent to draft a letter of inquiry for our community foundation.
> Use the compliance-clerk agent: what's due in the next 14 days?
```

Check every agent and skill is well formed with `python3 tools/validate.py`; run the tests with `python3 -m pytest -q`.

## The agents

| Agent | What it does | When |
|---|---|---|
| `grant-scout` | Scans funders and Grants.gov, keeps `ops/pipeline.md`, flags anything due in 60 days | Weekly |
| `grant-writer` | Drafts letters of inquiry and applications against each funder's rubric, citing every number | When an opportunity is chosen |
| `compliance-clerk` | Keeps legal, grant, safety and people deadlines with owners | Weekly |
| `finance-assistant` | 13-week cash forecast, revenue concentration test, grant budget checks | Weekly |
| `community-comms` | Messages and flyers in every working language, never exposing participants | As needed |
| `partnerships-coordinator` | Partner tracker, follow-ups, agreement checklist, related-party flags | After meetings |
| `outcomes-analyst` | Indicator updates and report sections from de-identified exports | Monthly |
| `board-secretary` | Board packs, minutes and the decision log, with conflict-of-interest prompts | Each board meeting |

## The skills

| Skill | Use it to |
|---|---|
| `np-router` | Start here: check the profile, route to the right skill or agent |
| `np-needs` | Build a community needs assessment and asset map |
| `np-program` | Design programs, sessions and curricula that change outcomes |
| `np-outcomes` | Keep indicators and an honest comparison, write reports |
| `np-grants` | Sequence funding and write applications |
| `np-finance` | Unit costs, revenue concentration, reserves, cash |
| `np-governance` | Board, related-party deals, formation and filings |
| `np-safeguarding` | Safety, consent, privacy and rules for AI tools |
| `np-partnerships` | Partner asks and a twelve-clause agreement checklist |
| `np-voice` | Plain, multilingual writing for every audience |

## The rules every agent follows

From [`ops/AGENT-RULES.md`](ops/AGENT-RULES.md):

1. **Read the profile first.**
2. **Nothing leaves without a human.**
3. **Protect the people you serve:** no names, photos, schools, addresses, birth dates, health details or immigration status, ever.
4. **Every number has a source and a date.** No invented funders, amounts or deadlines.
5. **Write in your voice,** and have native speakers review translations.
6. **Log every run** in `ops/agent-log.md`.

## Layout

```text
org/PROFILE.md       who you are, what you run, who approves what
.claude/agents/      eight agent definitions (Claude Code subagents)
.claude/skills/      ten np-* skills, loaded by Claude Code
ops/
  AGENT-RULES.md     the rules above
  RUNBOOK.md         a weekly rhythm and how to bring data in safely
  pipeline.md  deadlines.md  partners.md  decision-log.md  agent-log.md
  drafts/  exports/  working folders (ignored by git)
examples/            a filled-in profile for a fictional organisation
tools/validate.py    checks agents and skills are well formed
```

## Start small

Begin with `grant-scout`, `grant-writer`, `compliance-clerk` and `community-comms`: they save the most time and touch no participant data. Add the analysts once real, de-identified data exists. Nonprofits on Claude's nonprofit plans get Claude Code included, which is all this kit needs.

<sub>Built by Josh Robison, December 2026.</sub>
