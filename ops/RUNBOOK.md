# Runbook

Start Claude Code in this folder (`claude`) and ask for an agent by name, for example: "Use the grant-scout agent for this week's scan."

## A weekly rhythm
| When | Agent | Output | Approver |
|---|---|---|---|
| Monday | grant-scout | Updated `ops/pipeline.md`, due in 60 days | Leadership picks what to pursue |
| Monday | compliance-clerk | Overdue, due in 14 and 60 days | Point of contact assigns owners |
| As chosen | grant-writer | A draft in `ops/drafts/` with a missing-items checklist | Grants approver |
| After meetings | partnerships-coordinator | Updated `ops/partners.md`, follow-up drafts | Whoever held the meeting |
| As needed | community-comms | Drafts in each working language | Communications approver |
| Monthly | outcomes-analyst | Indicator update from de-identified exports | Program lead |
| Weekly | finance-assistant | 13-week cash forecast, concentration test | Treasurer |
| Before each board meeting | board-secretary | Board pack, minutes, decision log | Board chair |

## Getting data in safely
Exports go in `ops/exports/` as CSV files with IDs, never names. Never share logins with an agent.

## Start small
Begin with grant-scout, grant-writer, compliance-clerk and community-comms. Add the analysts once real de-identified data exists, and schedule runs only once the routine is trusted.
