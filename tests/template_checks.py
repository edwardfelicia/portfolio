"""Structural and cross-reference checks for the public Markdown toolkit."""
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "templates"
EXPECTED = {"project-charter.md", "milestone-plan.md", "raid-log.md", "raci.md",
            "change-request.md", "release-readiness.md", "sop-handoff.md", "retrospective.md"}
assert {p.name for p in DIR.glob("*.md")} == EXPECTED
evidence = (ROOT / "evidence.html").read_text(encoding="utf-8")
sections = ["## How to use", "## Blank working template",
            "## Worked example — fictional B2B order intake pilot",
            "## Related tools", "## Practice references"]
for name in sorted(EXPECTED):
    p = DIR / name
    text = p.read_text(encoding="utf-8")
    assert text.startswith("# "), name
    assert "**Toolkit version:** 1.2" in text, name
    copy = (DIR / "blank" / name).read_text(encoding="utf-8")
    assert "## Blank working template" in copy and "## Worked example" not in copy, name
    assert copy.split("## Blank working template", 1)[1].strip() == text.split("## Blank working template", 1)[1].split("## Worked example", 1)[0].strip(), name
    assert evidence.count(f'href="templates/blank/{name}" download') == 1, name
    offsets = [text.index(section) for section in sections]
    assert offsets == sorted(offsets), name
    blank = text[offsets[1]:offsets[2]]
    example = text[offsets[2]:offsets[3]]
    assert len(blank.split()) >= 90 and len(example.split()) >= 90, name
    assert "[" in blank and "illustrative" in example, name
    assert evidence.count(f'href="templates/{name}" download') == 1, name
    assert f"/blob/main/templates/{name}" in evidence, name
    count = None
    for line in text.splitlines():
        if line.startswith("|"):
            cells = len(line.strip().strip("|").split("|"))
            if count is None:
                count = cells
            assert cells == count, (name, "table width mismatch", line)
        else:
            count = None
    for url in re.findall(r"\]\(([^)]+)\)", text):
        parsed = urlsplit(url)
        if not parsed.scheme:
            assert parsed.path in EXPECTED and (DIR / parsed.path).is_file(), (name, url)
    assert "https://projectdelivery.gov.uk/" in text, name
print(f"PASS: {len(EXPECTED)} templates — structure, tables, download paths and related links")

assert {p.name for p in (DIR / 'blank').glob('*.md')} == EXPECTED
assert (ROOT / 'sample-status-report.pdf').read_bytes().startswith(b'%PDF-')
assert (ROOT / 'samples/status-report-blank.md').is_file()
