# RAID register — actionable uncertainty and decisions

**Toolkit version:** 1.2 · Edward John Felicia portfolio  
**Purpose:** Maintain one concise view of risks, assumptions, current issues and dependencies with owners and escalation.

Original working template and fictional teaching example. Adapt roles, thresholds, approval authority and controls to your organization and project risk. Not a certified standard, client record or claim of an actual project outcome.

## How to use

Here RAID means Risks (uncertain future events), Assumptions (unverified premises), Issues (events already occurring), Dependencies (required inputs or decisions). Other conventions exist. For risks only, use an agreed illustrative 1–3 likelihood scale (unlikely, possible, likely) and 1–3 impact scale (minor, material, threatens commitment/control). Multiply: high ≥6, medium 3–4, low 1–2. Critical safety, security, privacy or committed milestone threats override scoring. Do not assign probabilities to current issues. Review at team cadence and immediately after escalation triggers; convert a materialized risk to a linked issue without deleting history.

## Blank working template

### Register controls

- Project / report date / owner: [ID / date / PM].
- Risk scale / tolerance / review cadence: [rules].
- Escalation authority / response time: [role / agreed window].
- Status: Open, In progress, Monitoring, Blocked, Closed, Accepted (record authority).

| ID/type | Event, impact or premise | Trigger / validation / required date | Owner | L / I / score (risk only) | Response / action / due | Status / residual or evidence | Link / escalation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [R-01] | [cause, event, consequence] | [trigger / date] | [role] | [L / I / product] | [avoid/reduce/transfer/accept; action / date] | [status / residual] | [decision / issue ID] |
| [A-01] | [assumption / effect if false] | [validation / date] | [role] | — | [validate / contingency] | [status / evidence] | [record] |
| [I-01] | [actual blocker / impact] | [occurred date] | [role] | — | [contain / resolve / date] | [status / evidence] | [escalation] |
| [DEP-01] | [input / provider / impact] | [required-by date] | [receiving owner] | — | [confirm commitment / date] | [status / evidence] | [milestone ID] |

| RAID ID | Last review | Next review | Escalation trigger / authority |
| --- | --- | --- | --- |
| [ID] | [date] | [date] | [threshold / role] |

| Decision ID / date | RAID link | Decision / authority / conditions | Owner / next review |
| --- | --- | --- | --- |
| [DEC-01 / date] | [ID] | [decision / approver / rationale] | [role / date] |

Close items only with resolution/validation evidence or authorized acceptance of remaining exposure. Update linked schedules, changes and status reports.

## Worked example — fictional B2B order intake pilot

All example figures, decisions, roles and identifiers are illustrative. D1–D42 are relative working days; amounts are in USD. Copy the blank template, not these sample values.

RAID-01 as of D14. Escalate release threats immediately; high risk ≥6. Scores are example judgments, not calibrated probabilities.

| ID | Description / impact | Trigger / due | Owner | L / I / score | Action | State / evidence | Link |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | Supplier CSV format may vary; import rework | Invalid header at QA | Tech Lead | 2 / 3 / 6 | Validate and reject invalid input by D8 | Monitoring; residual 1×2=2 after validator | M-03 |
| A-01 | Pilot test access available D3 | Verify D3 | PM | — | Check permissions | Closed; access confirmed D3 | M-01 |
| I-01 | UAT approver absent D14–D15; release +2d | Occurred D14 | Ops Lead | — | Stage tests; resume D16; retain coverage | Open D14; forecast D22 | M-04 / DEC-01 |
| DEP-01 | Approved field map required for build | D6 | Tech Lead | — | Obtain Ops Lead sign-off | Closed; approved D6 | M-02 |

DEC-01, D14: Sponsor acknowledges D22 forecast and directs full UAT coverage. D20 baseline remains unchanged. PM reports variance and follows up D16. Review R-01 and I-01 at D16, or immediately if the supplier format or approver availability changes. Do not close I-01 until approval capacity and UAT execution are confirmed.

## Related tools

[Milestone plan](milestone-plan.md) · [RACI](raci.md) · [Change request](change-request.md).

## Practice references

[GovS 002: Project delivery (v2.1)](https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/) — decision making, reporting, risk/issue management (4.3, 7.5, 7.6). [ProjectManagement.com: RAID register](https://www.projectmanagement.com/deliverables/834600/raid-register--risks--assumptions--issues-and-dependencies-) — public description of the consolidated RAID convention; its separate downloadable resource requires membership.

These references inform the approach; this template is independently written and does not claim formal compliance or endorsement.
