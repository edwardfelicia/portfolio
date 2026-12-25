# UAT and release readiness — evidence-based go/no-go

**Toolkit version:** 1.2 · Edward John Felicia portfolio  
**Purpose:** Trace acceptance to tests, separate business acceptance from deployment authorization, and plan recovery.

Original working template and fictional teaching example. Adapt roles, thresholds, approval authority and controls to your organization and project risk. Not a certified standard, client record or claim of an actual project outcome.

## How to use

Begin before UAT. Agree severity, mandatory tests, exception authority and stop/rollback thresholds. Record build, environment, test data and expected/actual behavior. QA verification is not business acceptance. Block release for open critical defects or unmet mandatory controls. Lower-severity exceptions need documented disposition by authorized owners. Confirm rollback feasibility, data reconciliation and post-release smoke tests. Adapt the gates to a software or operational rollout.

## Blank working template

### Release record

| Field | Entry |
| --- | --- |
| Project / release / target version | [IDs] |
| Baseline / forecast / release window / timezone | [dates] |
| UAT environment / build / approved test data | [details] |
| Business acceptor / release authority / deployment owner | [roles] |

| Requirement ID | Test ID / scenario | Expected result | Actual / evidence | Severity / defect | Tester / date | Business acceptance |
| --- | --- | --- | --- | --- | --- | --- |
| [ID] | [scenario] | [observable result] | [pass/fail/blocked / record] | [severity / ID] | [role / date] | [accepted / pending] |

| Gate | Required evidence | Owner | Status / reference |
| --- | --- | --- | --- |
| Scope | Authorized baseline/changes/version | [role] | [pass/fail/pending] |
| UAT and regression | Coverage, disposition, business sign-off | [role] | [status / link] |
| Applicable controls | Security/privacy and other approvals | [role] | [status / link] |
| Operational readiness | SOP, backup, access, support | [role] | [status / link] |
| Deployment/recovery | Runbook, recovery rehearsal, stop trigger | [role] | [status / link] |
| Communication | Notice and escalation route | [role] | [status / link] |

- Representative business testers: [roles / test coverage / date]; QA facilitator: [role].
- Evidence register: [test/build ID / record / reviewer / date].
- Exceptions: [defect ID / severity / impact / workaround / owner / due / authorized acceptance].
- Go/no-go: [decision / authority / date / record].
- Rollback sequence: [owner / last known good / data reconciliation / stop criteria].
- Smoke window: [critical paths / expected behavior / owner / time limit].
- Live outcome: [version / tests / incident / rollback / timestamp].
- Handoff and hypercare exit: [owner / acceptance / evidence].

## Worked example — fictional B2B order intake pilot

All example figures, decisions, roles and identifiers are illustrative. D1–D42 are relative working days; amounts are in USD. Copy the blank template, not these sample values.

REL-01, fictional build 1.0.0. Baseline D20; forecast and actual D22 after I-01. Synthetic test data only.

| Criterion | Test set | Expected | Actual |
| --- | --- | --- | --- |
| D-02 valid intake | UAT-01–12 | Correct mapping and confirmation | 12/12 pass D19 |
| D-02 exception intake | UAT-13–20 | Blocked invalid data or routed exception | 8/8 pass D19 |
| D-03 operations | HO-01 | Access, SOP, backup walkthrough | Passed D21 |

Representative Order Coordinator and Backup Coordinator execute the business scenarios with QA Lead facilitating and recording 20/20 pass (UAT-01–20). Ops Lead accepts UAT D19 in REL-01. Critical = threatens mandatory control or reliable order handling (no-go); major = material function impaired (resolve or obtain authorized permitted disposition); minor = limited impact with agreed follow-up. Zero critical defects remain. Tech Lead records control checks and recovery rehearsal. Support Lead confirms queue and backup access D21. Sponsor authorizes go D22 after mandatory gates pass. Rollback trigger: lost/duplicate valid order, critical privacy issue or failed essential smoke path. Stop intake, notify Sponsor/Ops Lead, restore tested manual route, quarantine/reconcile affected IDs before replay; Tech Lead owns recovery, Ops Lead verifies reconciliation. Never blindly replay. D22 smoke: valid order produces one record, invalid input routes exception, support sees queue; all pass in this example. Ops Lead accepts handoff; Support Lead monitors first five working days. Benefits measured D42, not inferred from UAT.

## Related tools

[Charter](project-charter.md) · [Milestone plan](milestone-plan.md) · [Handoff](sop-handoff.md) · [Closure](retrospective.md).

## Practice references

[GovS 002: Project delivery (v2.1)](https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/) — quality, verification/validation and transition (8.2, 8.6, 8.8). [GOV.UK Service Manual: Deploying software regularly](https://www.gov.uk/service-manual/technology/deploying-software-regularly) — auditable deployments, smoke tests and rollback.

These references inform the approach; this template is independently written and does not claim formal compliance or endorsement.
