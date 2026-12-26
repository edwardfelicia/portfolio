# v3.1.0 final acceptance (P20)

Status: automated release gates are recorded in GitHub Actions; the following manual checks require the portfolio owner or a reviewer. No physical-device or recruiter acceptance is claimed in advance.

## Real-device review

Record device, browser/version, CSS viewport (if available), text scaling, orientation, theme, result and screenshot for each failure. Use sample data only.

- [ ] Galaxy Z Fold7 cover screen: Samsung Internet and Chrome, portrait, top-row header/menu/theme, recruiter CTA, case study cards, contact cards and resume download.
- [ ] Fold7 inner screen: unfold while reviewing a role-specific case list or interactive demo; check retained state, readability, scrolling and landscape rotation.
- [ ] Small Android/iPhone: 320–430 CSS px where available; text scaling and browser zoom, touch targets and long email text.
- [ ] Desktop and tablet: both themes, header row, keyboard navigation, direct role paths, page directory and next/previous tour.
- [ ] Screen reader / keyboard: skip link, meaningful heading order, visible focus, menu Escape behavior, links, form controls, diagrams and status feedback. Inspect axe manual-review findings.
- [ ] Production links: direct role URLs, five case studies, public tools, resume, credential image and fictional showcase; check credential and recommendation links as an actual visitor.
- [ ] Production performance: observe first-load and interaction on normal mobile connectivity; use browser DevTools or field Core Web Vitals if available. Local CI timings are not field metrics.

## Recruiter usability review

Invite a few willing recruiters or hiring managers to use the public site without instructions. Do not collect private candidate or employer data; obtain permission for any feedback retained.

1. After 30 seconds, what is the candidate's role, specialization and strongest supported result?
2. Find the resume, relevant case study for a hiring focus, and contact option. Record success, friction and whether assistance was needed.
3. Can they distinguish professional outcomes, personal product work and fictional demos? Which claim needs more supporting evidence?
4. Can they return to the overview or browse all pages without getting lost?
5. What single change would make the portfolio clearer or more credible?

Accept the recruiter-first release when the owner confirms the core device tasks, no blocking issues remain, and feedback has been reviewed. Log issues with severity, reproduction and owner. Prioritize clarity and evidence over adding pages. Keep the existing weekly automated maintenance and review substantive career changes periodically.

For the current selective-disclosure release, verify the synthetic scenarios and actual public routes, not retired working downloads. The historical materials are not intended for public distribution. Confirm mobile navigation, scenario controls, filters, readable status feedback, and actual contact compose without sending.

## Current release acceptance additions

Review the one-page capability print on actual desktop and mobile print/save, check the three proof links and readable contact URL. Compare professional/personal labels in navigation and case cards. Inspect actual form submission only when authorized; record provider confirmation, receipt and Reply-To without retaining personal visitor details. Confirm the current-tree retired URLs on the deployed site; no promise of removal from Git history. External user trials remain independent of automated QA.
