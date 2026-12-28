# Edward John Felicia — project delivery portfolio

[View the published portfolio](https://edwardfelicia.github.io/portfolio/) · [Recruiter overview](https://edwardfelicia.github.io/portfolio/recruiter.html) · [Business-owner overview](https://edwardfelicia.github.io/portfolio/platform.html) · [Release notes](https://edwardfelicia.github.io/portfolio/release-notes.html)

## Why this exists

This is a public, static professional portfolio for digital project delivery and operations improvement. It demonstrates how I communicate project challenges, coordination, decisions and *qualified* outcomes across software, e-commerce and manufacturing. The editorial design combines Delivery Dossier visuals with Executive Advisory problem-first messaging. The currently published release is **4.0.4**.

**Evidence is categorized rather than implied.** Professional case studies describe portfolio-reported experience and outcomes; these are not independently audited unless a source explicitly supports them. The [ACPC recovery case](https://edwardfelicia.github.io/portfolio/case-studies/acpc-pimms-rescue.html) reports a one-month buffer and UAT sign-off as a team outcome, with internal baseline and client records intentionally withheld. The [Barcode Label Generator](https://edwardfelicia.github.io/barcode-label-generator/) is a *generic public-safe demonstration*, not a copy of client data or internal operations. [Steward](https://edwardfelicia.github.io/steward/) is a **personal**, AI-assisted product, not client work. The [Operations Control Room](https://edwardfelicia.github.io/portfolio/pm-lab.html) contains **entirely fictional** data and is not connected to a client's operating system.

## Visitor routes

- **Hiring manager:** [Recruiter overview](https://edwardfelicia.github.io/portfolio/recruiter.html) → selected experience → [résumé PDF](https://edwardfelicia.github.io/portfolio/Edward_Felicia_Resume.pdf) → [contact](https://edwardfelicia.github.io/portfolio/index.html#contact).
- **Business owner:** [Delivery capabilities](https://edwardfelicia.github.io/portfolio/platform.html#capability) → real case context and evidence limitations → [direct inquiry](https://edwardfelicia.github.io/portfolio/index.html#contact).
- **Portfolio reviewer:** [Evidence Center](https://edwardfelicia.github.io/portfolio/evidence.html), five case studies, [PM practice](https://edwardfelicia.github.io/portfolio/authority.html), [public-safe fictional demonstration](https://edwardfelicia.github.io/portfolio/pm-lab.html).

This repository does **not** distribute client operating documents, source files, customer details, confidential templates or the original toolkit. Twenty previously available working-toolkit paths were intentionally withdrawn. Do not republish them from history.

## Implementation and review

The site is static HTML/CSS/JavaScript, hosted on GitHub Pages. All 13 canonical HTML routes, dark and light themes, a skip link, functional navigation, a native hosted inquiry form, role filters and the entirely local fictional demonstration are regression-tested. Release tests run in Chromium, Firefox and WebKit at representative widths, plus a static/link/metadata suite, WCAG-tagged automated scans, capability PDF print diagnostics, and a read-only production smoke test. A passing automated suite does **not** certify screen-reader usability, physical-device behavior, real Formspree delivery, independently verified career claims or recruiter comprehension.

To view locally, serve the repository root over HTTP and open `http://127.0.0.1:8000/index.html`. Example: `python -m http.server 8000`. Run `python tests/static_checks.py` for static checks. Browser tests need Python Playwright and the corresponding browser engines. The production script performs **GET/HEAD-only** read-only checks and must never submit a real inquiry or sign into an app. The latest [CI history](https://github.com/edwardfelicia/portfolio/actions) has the actual evidence and run statuses.

## Updates, review and privacy

- The `VERSION` file and [public changelog](https://edwardfelicia.github.io/portfolio/release-notes.html) identify each approved release. [Release and rollback procedure](docs/RELEASE.md) retains tested rollback and main-branch discipline.
- The [owner acceptance checklist](docs/FINAL-ACCEPTANCE.md) separates evidence that requires a real phone, credential issuer, recruiter or owner-only Formspree dashboard from work that automated tests can perform.
- The native contact form sends visitor-provided content through an external hosted provider. Treat real messages as private and follow the site's visible privacy explanation. **No live submissions** are made for automated QA.
- A quarterly content review checks professional dates, role titles, credentials, case evidence, public app versions, availability, URLs and the limitations of any claims. Only publish corrections supported by owner-approved evidence. Do not copy real inquiry or client details into a public issue or repository.

## Reuse and scope

The live portfolio and public source can be inspected. Public visibility **does not** grant permission to reuse client descriptions, testimonials, logos, private methods or employment documents. No broader software license is granted by this README; check individual project licenses or request explicit authorization before reuse.
