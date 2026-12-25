# Project charter — authorize the work

**Toolkit version:** 1.2 · Edward John Felicia portfolio  
**Purpose:** Turn a business problem into a bounded, sponsor-authorized project with measurable outcomes.

Original working template and fictional teaching example. Adapt roles, thresholds, approval authority and controls to your organization and project risk. Not a certified standard, client record or claim of an actual project outcome.

## How to use

Draft with the sponsor, PM, delivery leads and receiving process owner before committing resources. Record business justification and alternatives, including doing nothing. Separate outputs from benefits; agree acceptance criteria, exclusions and decision tolerances. Keep the approved baseline intact; change it only through authorized control. In adaptive work, charter outcomes and boundaries rather than every backlog item.

## Blank working template

### Control header

| Field | Entry |
| --- | --- |
| Project ID / name | [ID / name] |
| Sponsor / decision authority | [role / name] |
| PM / delivery owner | [role / name] |
| Operational and benefits owner | [role / name] |
| Version / status / approval date | [version / draft or approved / date] |
| Business case / decision reference | [link / ID] |

- Problem, affected users and consequence of no action: [describe].
- Options considered, chosen approach and rationale: [describe].
- Objective and benefits measurement window: [outcome / period].

| Metric | Baseline / source | Target / period / method | Owner / evidence |
| --- | --- | --- | --- |
| [metric / unit] | [value / source / date] | [target / comparable sample] | [role / record] |

| Deliverable ID | In-scope output | Acceptance criteria / method | Acceptance owner |
| --- | --- | --- | --- |
| [D-01] | [output] | [observable pass criteria / test] | [role] |

- Explicit exclusions: [out of scope].
- Dependencies, assumptions and constraints: [RAID IDs].
- Delivery approach and gates: [predictive / adaptive / hybrid / checkpoints].
- Budget ceiling, approved funding source, capacity and schedule baseline: [amount / funding approval / roles / due date].
- Benefit attribution and measurement validation: [assumptions / comparison method / benefits owner approval].
- Key checkpoints: [deliverable ID / planned date / accountable owner / evidence].
- Non-negotiable controls: [security, privacy, safety, contracts as applicable].
- PM delegated authority / escalation triggers: [tolerances / decision owner].
- Benefits review: [owner / date / data source].
- Sponsor authorization: [decision / date / conditions / record].
- Operational owner agreement: [role / date / evidence].

## Worked example — fictional B2B order intake pilot

All example figures, decisions, roles and identifiers are illustrative. D1–D42 are relative working days; amounts are in USD. Copy the blank template, not these sample values.

CH-01 v1.0, approved D1. Sponsor: Sponsor; delivery owner: PM; benefits owner: Ops Lead. Reduce manual transcription delays and errors for a B2B pilot group. Doing nothing retains manual work; full order-system replacement is outside the pilot.

| Metric | Baseline / source | Target / measurement | Owner |
| --- | --- | --- | --- |
| Median intake handling time | 20 min across 20 comparable historical orders | ≤10 min, first 20 comparable live orders D23–D42 | Ops Lead |
| Correct test scenario handling | New workflow; not applicable | 20/20 scenarios pass; no open critical defects | QA Lead tests; Ops Lead accepts |

| ID | Output | Acceptance criteria | Owner |
| --- | --- | --- | --- |
| D-01 | Field map | Required fields, rules and exceptions approved | Ops Lead |
| D-02 | Intake workflow | 20/20 representative valid/exception UAT scenarios pass | Ops Lead |
| D-03 | SOP and handoff | Backup trained; access and live smoke verified | Ops Lead |

In scope: pilot intake, validation, exception routing and handoff. Out: analytics dashboard, full ERP replacement and expansion beyond pilot group. Hybrid approach: approved field map, iterative build, gated UAT/release. Baseline release D20; budget ceiling $12,000. PM may resequence within authorized boundaries, but escalates a forecast release miss, spending ceiling breach or critical control concern immediately to Sponsor. D3 access and D6 field map are required inputs. Sponsor authorizes CH-01 D1 and the illustrative pilot funding ceiling. Ops Lead validates the comparable-order measurement method and measures benefits D42. Check comparability and other changes before attributing a timing difference to the pilot. Separate business acceptance and release decisions are required.

## Related tools

[Milestone plan](milestone-plan.md) · [RAID](raid-log.md) · [RACI](raci.md) · [Change control](change-request.md).

## Practice references

[GovS 002: Project delivery (v2.1)](https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/) — governance, project lifecycle, planning and benefits (sections 4, 6, 7).

These references inform the approach; this template is independently written and does not claim formal compliance or endorsement.
