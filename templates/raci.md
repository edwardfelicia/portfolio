# RACI and stakeholder plan — decision ownership

**Toolkit version:** 1.2 · Edward John Felicia portfolio  
**Purpose:** Clarify work, decisions and information flow without making the PM a routing bottleneck.

Original working template and fictional teaching example. Adapt roles, thresholds, approval authority and controls to your organization and project risk. Not a certified standard, client record or claim of an actual project outcome.

## How to use

Agree the matrix with role owners. R = responsible for execution; A = accountable for the specific output/decision; C = consulted before; I = informed after. A useful default is exactly one A and at least one R per row; A/R is possible. Split preparing and authorizing a decision when owners differ. RACI does not override statutory, contractual, delegated or Scrum accountabilities. Review when role or scope changes, and agree coverage for absences. Never treat silence as approval.

## Blank working template

### Governance controls

- Project / version / PM / review date: [details].
- Named role directory: [role / authorized contact / backup / availability].
- Escalation: [decision route / response window / approving authority].

| Deliverable / decision | [Sponsor] | [PM] | [Business owner] | [Tech lead] | [QA] | [Support] |
| --- | --- | --- | --- | --- | --- | --- |
| [specific output or approval] | [R/A/C/I/—] | [role] | [role] | [role] | [role] | [role] |

| Stakeholder / decision need | Information / format | Channel / cadence | Sender / input owner | Response or decision deadline | Evidence |
| --- | --- | --- | --- | --- | --- |
| [role] | [summary / explicit decision request] | [channel / timing] | [roles] | [date or SLA] | [record] |

- Identify decisions that exceed local authority and name the escalation owner.
- If accountable role unavailable: [authorized substitute or delay gate / communicate impact].
- Ownership review: [participants / date / unresolved rows].

## Worked example — fictional B2B order intake pilot

All example figures, decisions, roles and identifiers are illustrative. D1–D42 are relative working days; amounts are in USD. Copy the blank template, not these sample values.

RACI-01 v1.0. Sponsor authorizes charter, material changes and release; Ops Lead accepts business output and operations; PM coordinates/escalates.

| Deliverable / decision | Sponsor | PM | Ops Lead | Tech Lead | QA Lead | Support Lead | Business testers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Authorize CH-01 | A | R | C | C | C | I | I |
| Approve field map | I | C | A/R | C | C | I | I |
| Build workflow | I | C | C | A/R | C | I | I |
| Execute UAT | I | C | A | C | R | I | R |
| Accept UAT | I | C | A | C | R | I | I |
| Assess CR-01 | C | A/R | C | C | C | I | I |
| Decide CR-01 | A | R | C | C | I | I | I |
| Authorize release | A | R | C | C | C | C | I |
| Deploy / smoke | I | C | C | A/R | R | C | I |
| Accept handoff | I | C | A | C | C | R | I |
| Measure benefits D42 | I | C | A/R | I | I | C | I |

| Stakeholder | Information | Cadence | Sender | Response / evidence |
| --- | --- | --- | --- | --- |
| Sponsor | Forecast, exceptions, decision request | Weekly; immediately if release/budget threatened | PM | Same-day D14 escalation / DEC-01 |
| Delivery leads | Ready work, blockers, dependencies | Daily build/UAT | PM and leads | Update board / RAID |
| Ops Lead | Acceptance and readiness | Field map, UAT, handoff | QA / Support | Explicit sign-off |
| Support Lead | Runbook, access and rollback | Before go/no-go and hypercare | Tech Lead | Confirm coverage / HO-01 |

Critical gate coverage: Sponsor or authorized deputy approves material changes/release; Ops Lead or formally delegated business owner accepts UAT/handoff; Tech Lead or designated deployment backup executes deployment. Order Coordinator and Backup Coordinator are the representative business testers. Ops Lead is unavailable D14–D15 and no delegated acceptor is available; PM escalates I-01 and preserves business sign-off rather than approving it personally.

## Related tools

[Charter](project-charter.md) · [RAID](raid-log.md) · [Handoff](sop-handoff.md).

## Practice references

[GovS 002: Project delivery (v2.1)](https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/) — decisions, roles, stakeholder engagement and communications (4.3–4.4, 7.12–7.13). [The Scrum Guide (2020)](https://scrumguides.org/scrum-guide.html) — preserve Scrum accountabilities in agile tailoring.

These references inform the approach; this template is independently written and does not claim formal compliance or endorsement.
