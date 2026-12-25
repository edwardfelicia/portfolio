# Milestone and dependency plan — baseline versus forecast

**Toolkit version:** 1.2 · Edward John Felicia portfolio  
**Purpose:** Expose schedule dependencies and distinguish original commitments from the current delivery forecast.

Blank working copy; no filled example values. Adapt roles, thresholds, approval authority and controls to your organization and project risk. Not a certified standard, client record or claim of an actual project outcome.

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
