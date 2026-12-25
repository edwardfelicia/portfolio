# Milestone and dependency plan — baseline versus forecast

**Toolkit version:** 1.2 · Edward John Felicia portfolio  
**Purpose:** Expose schedule dependencies and distinguish original commitments from the current delivery forecast.

Original working template and fictional teaching example. Adapt roles, thresholds, approval authority and controls to your organization and project risk. Not a certified standard, client record or claim of an actual project outcome.

## How to use

Decompose work into deliverables with owners and testable exit conditions. Estimate with the people doing the work, including resource calendars, capacity and supplier lead time. Identify FS (finish-to-start), SS (start-to-start) or FF (finish-to-finish) dependencies, lag in working days, and constraints. Use a scheduling tool for calculated float/critical path; row order alone does not prove it. Freeze the approved baseline. Update forecast and actuals weekly and after material changes; record the approving authority for any rebaseline.

## Blank working template

### Schedule controls

| Field | Entry |
| --- | --- |
| Project / charter / baseline version | [IDs] |
| Reporting date / calendar / timezone | [date / working calendar] |
| Schedule owner / approval authority | [roles] |
| Forecast confidence / assumptions | [basis / uncertainty] |

| ID | Deliverable | Owner | Duration / baseline start–finish | Predecessor / type | Forecast finish | Actual finish | Exit evidence | State |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [M-01] | [output] | [role] | [days / dates] | [ID / FS etc.] | [date] | [date or —] | [criterion / record] | [not started / active / blocked / accepted] |

| Milestone | Baseline finish | Forecast finish | Variance (working days) | Cause / RAID or CR | Recovery / owner / due |
| --- | --- | --- | --- | --- | --- |
| [ID] | [date] | [date] | [forecast minus baseline; positive = late] | [cause / ID] | [action / role / date] |

| Work ID | Forecast start / finish | Actual start | Remaining duration | Dependency lag / constraint |
| --- | --- | --- | --- | --- |
| [ID] | [dates] | [date or not started] | [working days] | [type / lag / constraint] |

- Capacity, external commitments and scheduling assumptions: [constraint / owner].
- Critical/near-critical path and float: [tool calculation or documented assumption].
- Next review window: [work, approvals, blockers].
- Approved baseline changes: [CR ID / decision authority / date / prior and new baseline; none if unchanged].
- Escalation threshold: [variance tolerance / owner / deadline].

## Worked example — fictional B2B order intake pilot

All example figures, decisions, roles and identifiers are illustrative. D1–D42 are relative working days; amounts are in USD. Copy the blank template, not these sample values.

MP-01 v1.0, reporting at end D14. Sequential FS work packages, no planned gap; if no other constraints exist, delay propagates to release.

| ID | Deliverable | Owner | Duration / baseline | Predecessor | Forecast D14 | Actual | Exit evidence | State |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M-01 | Discovery/access | PM | 3d / D1–D3 | — | D3 | D3 | Access confirmed | Accepted |
| M-02 | Field map | Ops Lead | 3d / D4–D6 | M-01 FS | D6 | D6 | Map approval | Accepted |
| M-03 | Build/QA prep | Tech Lead | 7d / D7–D13 | M-02 FS | D13 | D13 | QA-ready build | Accepted |
| M-04 | UAT | Ops Lead | 4d / D14–D17 | M-03 FS | D19 | — | 20/20 tests and sign-off | Blocked |
| M-05 | Release and handoff | Tech Lead | 3d / D18–D20 | M-04 FS | D22 | — | Go/no-go, smoke, handoff | Not started |

| Milestone | Baseline | Forecast | Variance | Cause | Recovery |
| --- | --- | --- | --- | --- | --- |
| M-04 | D17 | D19 | +2d | I-01 approver unavailable D14–D15 | Ops Lead resumes D16; QA stages tests |
| M-05 | D20 | D22 | +2d | M-04 dependency | PM informs Sponsor D14; preserve UAT |

Sponsor acknowledges recovery forecast D22 (DEC-01) without changing D20 baseline. CR-01 extra reporting is deferred, so it is not the delay cause. Report +2 days rather than hiding variance. At D14 M-04 has not started; remaining duration 4 working days, forecast start D16 and finish D19; M-05 forecasts D20–D22. All modeled dependency lags are zero. Check approver availability and remaining capacity at D16.

## Related tools

[Charter](project-charter.md) · [RAID](raid-log.md) · [Change control](change-request.md) · [Release readiness](release-readiness.md).

## Practice references

[GovS 002: Project delivery (v2.1)](https://projectdelivery.gov.uk/library-products/government-functional-standard-govs-002-project-delivery/) — planning, resources, reporting and change control (7.2, 7.4, 7.5, 7.7).

These references inform the approach; this template is independently written and does not claim formal compliance or endorsement.
