# Portfolio V4 design contract — Delivery Dossier × Executive Advisory

**Decision:** Approved by the owner on 28 December 2026 (Asia/Manila). Use concept **A's editorial visual system** with concept **C's business-problem-led voice and case organization**. This replaces the V4 D3 concept-selection gate, not the separate V4 D7 QA or D8 release gates. Source prototype: private V4 design review archive, 26 December 2026; no private prototype assets are published here.

**Baseline:** public V3.4.3 at `8b2e21208e991f1d6361f273e7c5b051cb97509e`. V4 is a controlled, staged migration. Preserve the 13 page URLs, existing ids/anchors, current truthful claims and qualification language, native Formspree POST (no real test messages), functioning résumé/credential links, both themes, accessibility, all synthetic Control Room interactions, and the approved public-resource withdrawal. Do not add paid services, client-sensitive material, analytics, new external account editing, or operational-repository changes. Keep V4 progress separate from the original 103-item audit.

## 1. Design intent

**Positioning:** digital project management, recovery, and operational reliability across software, commerce, and manufacturing. Speak first to the business problem and then to the *specific, attributed* work that supports it. Hiring visitors should recognize role, relevant proof, résumé, and direct inquiry route within a short scan. Do not promise independently confirmed metrics or guaranteed delivery.

**Art direction:** warm, disciplined editorial dossier. Ivory/forest-green paper and ink; large restrained serif headlines; IBM Plex Sans for functional/UI text and Plex Mono only for metadata; spacious modular rhythm; top and bottom rules in place of ubiquitous rounded dashboard cards; selected case with prominent but explicitly *reported* one-month result. Save dashboard aesthetics for the intentionally fictional Operations Control Room.

**Voice:** the approved C approach: “When delivery gets complicated, I bring clarity.” Under it, specific categories such as “Projects behind schedule,” “Unreliable handoffs,” “Complex order delivery,” and clearly labeled public/personal products. Avoid inflated seniority, invented conversion rates, implied client endorsements, or disclosing actual operating methods.

## 2. Design tokens

All tokens scope to the V4 experience; do not modify the stable V3 pages until a route has migrated and passed checks.

| Token | Dark | Light | Intent |
| --- | --- | --- | --- |
| Background | `#111817` | `#f3f1e8` | Forest charcoal / warm ivory |
| Surface | `#202b25` | `#e3e9de` | Controlled emphasis |
| Ink | `#f4f2e8` | `#142b22` | Body and main heading |
| Secondary ink | `#bac6bd` | `#43574d` | Supporting copy |
| Accent | `#9bdaba` | `#246348` | Links and primary actions |
| Rule | `#425048` | `#acb7aa` | Section dividers |
| Serif | Georgia, Cambria, serif | same | Editorial headlines only |
| Sans | IBM Plex Sans, system-ui, sans-serif | same | Body, headings, UI |
| Mono | IBM Plex Mono, monospace | same | Index/date/metadata |

Use a central content width around 1120px for editorial home, slightly narrower for dense detail, and mobile edge padding around 16–24px. Space scale: 4, 8, 12, 16, 24, 32, 48, 64. Heading size `clamp(2.5rem, 6vw, 5.4rem)` for the opening thought and `clamp(1.75rem, 3.2vw, 2.5rem)` for section openers. Body copy 16–19px with 1.5–1.7 line height; dense functional labels at least 12–13px, not the entire page.

Buttons: one primary “Recruiter overview”; a visually secondary “For business owners”; résumé and contact remain visible as lighter text links. Minimum touch target 44×44. The primary contrast must remain readable in each theme. Underline textual links. Avoid hover-only disclosures, ambient movement, parallax, video backgrounds, new font downloads, and hidden navigation.

## 3. Page sequence

- **D4 Home:** identity and personal role accessible; primary editorial promise above the fold; flagship ACPC case with the qualified *reported* one-month buffer and UAT sign-off; useful case list; four business challenges and direct inquiry; preserve all existing anchors, directory and form.
- **D4 Recruiter:** role, dates, relevant experience, credentials and links ordered for fast scanning. Keep true job chronology and owner-confirmed qualifications, no unverifiable numerical claim.
- **D4 Business owners:** problem → evidence → limits → consultation route. Preserve interactive role filters, local-only demo privacy, exact printable capability statement and direct contact.
- **D5 Five cases:** vary story cadence by context, not decoration: challenge, *my contribution*, reported observed result, explicit limits, authorized evidence and next related case.
- **D6 Supporting pages:** evidence as curated index, delivery capabilities as editorial summary, fiction-labeled Control Room left functional, PM practice as concise professional narrative, release notes as readable changelog.
- **D7:** full visual, functional and accessibility/regression gate.
- **D8:** controlled production merge/release only after D7 evidence, no marketing claim of independent recruiter testing.

## 4. Constraints and acceptance

1. All 13 original routes exist; all internal links and anchors resolve; page tour and role paths still operate.
2. Mobile widths 320, 360, 390, 411, 430, 749, 768, 1024, 1280, 1920, 2560: no horizontal overflow, header row or hidden content. Inspect foldable-state-like and portrait/landscape views.
3. Both themes and reduced-motion are respected; keyboard menus, skip link, focus states, contrast and optional content remain accessible.
4. The real inquiry action is untouched and is *mocked* for all CI tests. Never send a real form submission for QA.
5. No private client documents or previously withdrawn public toolkit downloads are added. Current 20 retired public paths remain 404/410; the public Control Room stays expressly fictional.
6. PDF résumé and credentials still link correctly, capability print stays legible and not clipped; no inappropriate font/style changes to `@media print`.
7. Run all existing CI jobs and inspect **52 full-page captures minimum** (13 routes × two representative widths × dark/light); test three browser engines and actual read-only production acceptance on release. Independent owner/device tests remain separate where unavailable.
8. Preserve the V3.4.3 release until quality gates are complete. A branch or PR is *not* a live redesign.

## 5. Release discipline

Track D4/D5/D6 in scoped PRs; retain an exact stable baseline and visible rollback point. Review actual generated screenshots before approving. Maintain true work ownership and select public detail rather than proprietary implementation. Do not mark original audit findings Done merely because of visual migration.

**Approval:** “Let's go with your reco.. the combined one” — owner, 28 December 2026. Meaning: A visual language + C executive/problem messaging. This authorizes D3 and staged design implementation; it is not evidence that D7 is satisfied.
