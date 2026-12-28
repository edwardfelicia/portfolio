# Portfolio release & rollback procedure

## v4.0.5: PMI KICKOFF badge (29 Dec 2026)

Added the owner-confirmed Fundamentals of Predictive Project Management badge (PMI KICKOFF, issued 10 June 2026) to home and recruiter credentials and the résumé PDF, with its Credly badge record link. Static checks now expect 15 résumé link annotations and responsive checks expect ten credential cards. v4.0.4 is the immediately previous rollback point.

## v4.0.4: New credential and supplier wording (29 Dec 2026)

Added the owner-confirmed Career Essentials in Generative AI certificate (Microsoft and LinkedIn, December 2026) to home and recruiter credentials and the résumé PDF, with its certificate record link. Replaced wording that implied direct factory coordination with work through the supplier relations lead. Static checks now expect 14 résumé link annotations. v4.0.3 is the immediately previous rollback point.

## v4.0.3 — Search and social description consistency (28 Dec 2026)

Aligned the homepage `og:description` with the existing approved meta description. Added a static assertion that future home search and social copy remains identical; page meaning, career claims, contact, account behavior, URLs and client disclosure policy are unchanged. Real Search Console indexing and actual third-party share previews are separate owner observations in the private Closure Queue; this release does not assert them.


## v4.0.2 — Audit follow-through and public-evidence review (28 Dec 2026)

The original hiring audit is independent of the completed eight-step V4 design and engineering release. This patch keeps the public site unchanged in its recruiter and contact flows while correcting all 13 sitemap modification dates (latest V4 page edit), clarifying the repo's public-safe scope, and extending strictly read-only external-app diagnostics. These browser checks run with invented Barcode product data and a new signed-out Steward session, block all POST and account-service hosts, inspect only page state, and report incompleteness rather than pretending an external CDN is always available. See `tests/external_public_readonly.py` and the `portfolio-external-apps-readonly` CI artifact.

The remaining checks requiring real people/devices/permissions—independent résumé ATS parse, PRC/issuer proof, Formspree Reply-To, physical Fold7, screen-reader/zoom, client permission, real recruiter and PM peer feedback, actual label printer/scanner, Search Console and field performance—stay open until dated evidence exists. Private employer materials and previously withdrawn templates stay private. For the human checklist see `docs/FINAL-ACCEPTANCE.md`; for claims policy see `docs/EVIDENCE-REVIEW.md`.

A separate quarterly owner reminder was set up in ChatGPT for 28 March 2027 (Asia/Manila) and every three months thereafter. This is a review trigger, **not** proof of future accuracy. Maintenance updates must be evidence-backed and versioned.


## v4.0.1 — Home markup correctness (28 Dec 2026)

Fixed duplicate HTML `class` attributes on the homepage body, retaining `portfolio-home v4-home` in a single attribute. Static checks now fail when any HTML tag repeats an attribute name, catching similar browser-dependent markup errors before release. No form, analytics, career, resource, or interaction changes. V4.0.0 is the immediately previous rollback point; the pre-V4 stable point remains v3.4.3 SHA `8b2e21208e991f1d6361f273e7c5b051cb97509e`.

## v4.0.0 — Delivery Dossier × Executive Advisory (28 Dec 2026)

Owner-selected A (warm ivory/forest-green editorial dossier) plus C (business-problem-first advisory copy). The 13 public routes retain their URL and navigation; home, recruiter, business-owner, five case-study and five supporting pages share the thematic design. Outcomes are identified as project-reported, with individual contribution separated from team results and private records withheld. The Operations Control Room is synthetic, and neither a client workstream nor an automated external data connection.

### Release-specific quality evidence
- Draft PR #21 and automated pre-merge CI: https://github.com/edwardfelicia/portfolio/pull/21
- Tested Chromium, Firefox and WebKit, 11 viewport sizes, both themes and reduced motion in CI; 52 full-page route captures plus 100 representative-section captures examined for obvious overflow and design hierarchy. The CI artifacts and owner-facing review notes document test scope. Local runner images do not substitute for physical phone and foldable testing.
- Automated WCAG-tagged scans detected zero violations, with inconclusive automated contrast results on decorative arrows and one unfilled form control. Color token pairings were manually checked (base/accent and body on paper/surface), but manual screen reader and touch-device testing are still distinct owner acceptance.
- Capability print A4/Letter and light/dark stayed one page with linked citations. Real paper/phone print and third-party résumé ATS checks remain owner tasks.
- The native contact form is left unchanged and is never submitted by CI. Live production read-only checks are required after deployment, not inferred from local CI. External app entry load alone does not establish private-app functionality.

### Rollback
Main at baseline 8b2e21208e991f1d6361f273e7c5b051cb97509e is the previous stable production point. To roll back V4 without force-pushing history, revert the merged PR with a reviewed rollback PR (for a merge commit, `git revert -m 1 <merge-sha>`), run quality checks, merge and verify Pages.


## Release sequence
1. V1 (P1–P5) → V2 (P6–P10) → V3 (P11–P15). Each stacked PR is reviewed and tested against its base. Merge only when QA passes; retarget dependent PR to main if needed, and re-run against final base. Use merge commits to preserve ancestry until stacked branches are integrated.
2. Keep production deploys limited to main. Do not force-push main or bypass failed checks.
3. Verify the merged SHA in GitHub Pages deployment history and confirm live site, every new page, assets and resume download. Do not report live deployment if the build is pending or failed.
4. Manually verify the physical Fold7 folded/unfolded, landscape, Chrome and Samsung Internet, text scaling, both themes and keyboard/screen reader. Check narrow phones and desktop. Automated viewport emulation is not physical-device certification.
5. Review axe incomplete rules and manual contrast, zoom/reflow, focus order and meaningful diagram alternatives. Local timings and resource budgets are diagnostic only; separately measure production performance and Core Web Vitals when field data exists.
6. Update CHANGELOG and version when scope changes. Link public release notes to actual CI history; never publish client secrets or invented project results.

## Quality gates
- Python static checks: unique IDs, semantic landmarks, local assets and fragments, sitemap and local size budgets.
- Browser regression: Chromium, Firefox, WebKit, both themes, eleven widths, resize/orientation, controls, no-JS fallback.
- Automated axe scans: 320/1280 CSS pixels, both themes; fail on detected WCAG-tag violations. Review report artifact for incomplete/manual rules. Accessibility conformance is not certified.
- PM Lab scenario/change and evidence filter checks. Verify exports and downloads manually.

## Rollback
Identify last good main SHA and affected merge commit. Revert the specific merge via a new PR (git revert -m 1 <merge-sha> for merge commits); where later releases depend on the change, revert dependent changes in reverse order or prepare a fix-forward PR. Review and run QA, merge, then confirm Pages deployment and live smoke checks. Never reset public history.

## Ownership and follow-up
Owner: portfolio maintainer. External links, résumé content, credential status, career claims and device testing must be confirmed by the owner. No client materials are exposed without approval.

## Recurring maintenance
- Weekly: scheduled GitHub Actions checks for static links, responsive layouts and automated accessibility. Review workflow failures and confirm live Pages availability separately.
- Monthly: confirm career claims, credentials, public source links and résumé freshness; update only with owner-approved evidence.
- Quarterly: review case-study usefulness, publish an approved insight and check real-device behavior.
- Engagement: local counters are opt-in and browser-only; no central dashboard, personal tracking, generative AI endpoint or booking provider is connected. Configure an approved provider separately if needed; do not embed secrets in static assets.

## Navigation maintenance

Keep the homepage `#page-directory` in sync with every public HTML page. All pages use the compact header, an all-pages directory link, and the ordered footer tour. Preserve existing URLs and local section anchors. Test the header/theme on a 320px viewport, Fold7 cover/inner widths and desktop; verify cards fill each row and use a full-width final contact availability cell.

## v3.1.0 acceptance and maintenance

Treat the 13-page feature scope as stable. Use `docs/FINAL-ACCEPTANCE.md` for real-device and recruiter review and `docs/EVIDENCE-REVIEW.md` for authorized business metrics and credential updates. Do not report owner acceptance or independent validation until evidence exists. Review the visual-review Actions artifact at representative widths in both themes; screenshots supplement automated assertions, not physical-device testing.

## PM toolkit maintenance

Review each template for content, example consistency and reference links after material changes. Keep blank working sections separate from fictional examples. Never represent example metrics as client outcomes or claim PMI/other certification. Run `python tests/template_checks.py` and download tests; independent peer review and project-specific governance remain manual. See `docs/TEMPLATE-REVIEW.md`.

## Hiring-focused audit follow-up

Maintain the private audit tracker as the source of implementation and acceptance status. Mark findings complete only after their actual acceptance criteria pass. Do not conflate HTML copy corrections, a passing CI run or the existence of a public implementation with validation of credentials, client outcomes, external profile visibility, PDF ATS behavior or permission to publish confidential records.

## Résumé and public profile alignment

Use the latest owner-approved master résumé as the source for dates and roles. Review draft copy and actual PDF rendering, selectable text, hyperlink annotations and public-safe disclosure before publication. Keep the portfolio résumé filename stable. Do not change other public profiles without their own preview and appropriate approval. Record actual signed-out destination checks separately from link annotation tests.

## 26 December 2026 content review

Review career dates, qualifications and claim evidence with the owner at material changes and at least quarterly. Distinguish source-visible functionality, personal product work, reported professional outcomes and fictional examples. Do not publish client internals, unsupported metrics or endorsements. Keep the native audit tracker and owner acceptance separate from release notes. Public generic templates have blank and example copies; any new distribution license and alternate Office format require owner direction. Record external signed-out checks, test device/browser, actual URL and issue, not just source link presence.

## Contact routes and canonical entry

The canonical project site is https://edwardfelicia.github.io/portfolio/. Owner signed-out check on 26 Dec 2026 confirmed that path opens, while the account root returned 404. A separate account-level Pages redirect is needed to change root behavior; do not move or rename the portfolio project. Check root and canonical independently after provisioning. Native mailto requires a configured handler, so provide browser Gmail and a selectable/copyable address. Automated tests do not send messages or verify external sign-in. Credential evidence may be held privately; do not expose private HR records or assert active license status without confirmation.

Owner supplied the PMI certificate and expressly requested a public clickable copy on 26 Dec 2026. Publish only that supplied image; keep PRC ID and registration number private. Owner confirmed existing credential details and PRC validity through 2029; independent issuer checks are separate. Business owners links to platform.html from every shared menu; retain recruiter routes and existing anchors.

## Selective disclosure (current policy)

Supersedes earlier public-toolkit instructions. Publish outcomes, authorized professional accounts, credentials and independently authored synthetic display examples. Keep detailed working resources, real workflow configurations, scoring methods, prompts, internal data and proprietary implementations out of the public site and bundles. Review the entire current tree and public assets before release. Retired resource URLs are deliberately unavailable; no history rewrite or third-party repo visibility change is part of this release. Do not imply that current-tree removal erases previous public copies.

Reviewed existing barcode and personal-product screenshots; they show generic sample input and a signed-out landing screen, not internal operational records. Refreshed all five social preview PNGs to remove stale version and workflow claims. External application code and cached previews remain outside the current release.

26 December 2026: v3.3.1 résumé credential alignment. Career text retained; page two records current registration through 2029 and six credential hyperlinks. Both pages rendered and thirteen URI annotations verified; no private license ID or number included. Preserve previous dated master; external live issuer checks and real-device PDF opening remain separate.

## Direct inquiry form

Use the owner-configured free Formspree form. Native HTML POST is intentional to preserve its hosted anti-spam challenge and confirmation/error navigation. Retain direct email and profile alternatives. No secrets, form field data in local storage, external submission analytics, or JavaScript submit interception. Browser QA intercepts the exact endpoint with a mock response and checks the submitted payload; never send real CI submissions. Verify a real signed-out submission from the canonical live site, recipient receipt, spam folder, Reply-To and dashboard record; check email typos are advisory, not proof of ownership. The free dashboard shows 30 days of submissions, not a promise of deletion. Monitor the 50 monthly free quota and avoid confidential or sensitive submissions. No paid plan or auto-response without owner approval.

## Maintenance checkpoint (26 December 2026)

Review the career timeline, credential dates, actual availability, evidence limitations and third-party contact/privacy links quarterly with the owner; inspect free Formspree quota and pending inquiries monthly. Weekly scheduled automated QA remains active. Record the review date, authorized source, claim changes and actual live acceptance in the private audit and handoff. Do not infer a new review date from CI. No private inquiry contents, employer documents or new performance claims in public repository. After contact changes test one authorized live inquiry, receipt and Reply-To; never send in CI. Capability print regression produces A4 and Letter PDFs, both themes, as workflow artifacts for review; validate actual mobile print separately.

## Read-only production acceptance diagnostics

The CI evidence step probes the public canonical portfolio, all 13 routes, current assets and retired resource paths, sitemap and two external app entry URLs. It makes bounded GET requests and a signed-out browser session with GET/HEAD only. No live form submissions, credentials, messages or private data. Report exact observed version because PR/push runs may inspect the preceding deployment. Public network or HTTP errors are recorded, not mistaken for successful acceptance. Full-page visual captures at two representative widths and both themes suppress the sticky navigation overlay for inspection only. Physical-device testing stays separate.

26 December 2026: full-page visual inspection of all 13 pages at 411 and 1440 CSS px, both themes (52 captures), identified narrow desktop credential text, incomplete card rows and stale release footer. v3.4.3 corrects these and labeled group semantics. Retain actual-device and third-party acceptance separately. Owner reported the live contact form worked; do not infer unconfirmed Reply-To or other fallback behavior.
