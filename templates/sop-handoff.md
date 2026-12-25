# SOP and operational handoff — repeatable execution

**Toolkit version:** 1.2 · Edward John Felicia portfolio  
**Purpose:** Transfer a workflow with clear inputs, validation, exception routing and trained operational ownership.

Original working template and fictional teaching example. Adapt roles, thresholds, approval authority and controls to your organization and project risk. Not a certified standard, client record or claim of an actual project outcome.

## How to use

Write for the executor. Walk through realistic permitted samples with primary and backup; a handoff is accepted, not merely sent. Define inputs, queue states, acceptance, service level, access and failure response. Do not paste credentials, customer records or secrets into public files. Agree receiving owner, support window, review trigger and version storage.

## Blank working template

### SOP controls

| Field | Entry |
| --- | --- |
| Process ID / title / version / effective date | [ID / title / version / date] |
| Purpose / scope / trigger / end state | [description] |
| Process owner / executor / backup | [roles] |
| Required access, inputs, output location | [systems / fields / permissions] |
| Service level / calendar | [SLA / hours] |
| Approver / review date / change route | [role / date / process] |

| Step | Trigger / input | Role | Action and validation | Output / next owner / acceptance | Target time / record |
| --- | --- | --- | --- | --- | --- |
| [1] | [input] | [role] | [action / pass-fail rule] | [output / owner / criteria] | [time / system] |

| Condition | Containment | Escalate / deadline | Resume condition | Evidence |
| --- | --- | --- | --- | --- |
| [exception] | [action] | [role / timing] | [verified resolution] | [record] |

- [ ] Primary and backup walkthrough and access tested.
- [ ] Representative input/output and exception drill reviewed.
- [ ] Queue ownership, support hours, recovery and escalation agreed.
- [ ] Known limitations assigned and accepted; handoff version retained.

| Metric | Definition / data source | Target / cadence | Owner / action if missed |
| --- | --- | --- | --- |
| [measure] | [formula / source / period] | [target / frequency] | [role / action] |

| Hypercare exit measure | Threshold | Owner / evidence | Status |
| --- | --- | --- | --- |
| [reconciliation / critical issue / coverage] | [agreed threshold] | [role / record] | [pending / pass / fail] |

Handoff decision: [accept / conditional / reject; receiving owner, date, evidence, conditions].

## Worked example — fictional B2B order intake pilot

All example figures, decisions, roles and identifiers are illustrative. D1–D42 are relative working days; amounts are in USD. Copy the blank template, not these sample values.

SOP-01 v1.0 effective D22. Ops Lead owns; Order Coordinator executes, Backup Coordinator covers; Support Lead supports. Trigger: pilot order in authorized queue. End: exactly one validated order or tracked exception. Illustrative SLA: triage within one working day, subject to business agreement.

| Step | Input | Role | Action / decision | Output |
| --- | --- | --- | --- | --- |
| 1 | New pilot order | Order Coordinator | Check source, ID, required fields, duplicates | Eligible input or exception |
| 2 | Eligible input | Order Coordinator | Submit; confirm exactly one matching output | Confirmed or blocked |
| 3 | Blocked item | Order Coordinator | Assign reason/owner; do not silently change source | Tracked exception |
| 4 | Validated record | Order Coordinator | Confirm production fields; receiver acknowledges | Ready downstream |
| 5 | Daily review | Support Lead / Ops Lead | Reconcile intake with confirmed/unresolved items | Every exception has owner/due |

| Exception | Containment | Escalate | Resume |
| --- | --- | --- | --- |
| Missing field | Hold, request correction | Ops Lead same day | Validated correction |
| Duplicate/uncertain submission | Stop retry; reconcile ID | Tech Lead immediately | One confirmed record |
| Outage/loss/privacy concern | Stop affected flow; authorized manual route | Tech and Ops Leads immediately | Verified recovery/reconciliation |

D21 primary and backup demonstrate access and exception drill; HO-01 recorded. Ops Lead accepts D22 after smoke tests. Hypercare daily for first five working days (D23–D27). Exit requires reconciled intake IDs, no unresolved critical issues, every exception assigned with a due date, primary/backup coverage confirmed and Ops Lead acceptance. If unmet, extend hypercare by recorded decision; do not infer exit from elapsed time. D42 benefits review: median handling time for 20 comparable live orders vs baseline 20 min, target ≤10 min. Record timestamps/exclusions; review SOP at D42 or material workflow change.

## Related tools

[RACI](raci.md) · [Release readiness](release-readiness.md) · [Closure](retrospective.md).

## Practice references

[GovS 002: Project delivery (v2.1)](https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/) — organizational change, transition, use and learning (8.7–8.10).

These references inform the approach; this template is independently written and does not claim formal compliance or endorsement.
