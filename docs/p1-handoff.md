# P1 — Universal compatibility and accessible foundation

Baseline: main at `3c8264f5d7b78844c8c38f761b6e41a70ae61381`.

## Scope
- Responsive disclosure navigation on all five pages, fluid grids, flexible spacing, sticky anchor offsets and 44px navigation and framework controls.
- Mobile-native text workflow alternatives at widths up to 600 CSS pixels, including case-study diagrams. Framework selection survives viewport changes.
- Semantic main and section headings, skip link, keyboard focus, reduced-motion support, visible content without JavaScript.
- Existing branding, professional claims, evidence and URLs retained.
- Browser QA configured for Chromium, Firefox and WebKit, 320–2560 CSS pixels, both themes, keyboard interaction, no-JS fallback and fold/unfold simulation.

## Release gates
1. Review the PR and pass Portfolio QA across all engines.
2. Merge only after checks pass. Confirm GitHub Pages deployment matches the merge commit.
3. On the physical Galaxy Z Fold7, verify outer and inner screens, rotation, system font scaling, Samsung Internet and Chrome, menu, case studies, PDFs and theme. Emulated widths are not device certification.
4. Run manual accessibility and performance checks. No claim of WCAG conformance is made by smoke tests.

## Local QA
Install Python Playwright (`pip install playwright==1.52.0` and `python -m playwright install chromium firefox webkit`). Start `python -m http.server 8000` from the repository root and run `python tests/responsive.py` in another terminal.

## Rollback
Revert the P1 merge in a new PR (for a merge commit, use `git revert -m 1 <merge-sha>`), review, merge and verify Pages. Do not force-push main.
