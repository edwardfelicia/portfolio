"""Regression gate for current-tree public disclosure; not a history/security audit."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
assert not list((ROOT / "templates").rglob("*.md"))
for path in ["sample-status-report.pdf","samples/status-report-blank.md","pm-lab.js","authority.js"]:
    assert not (ROOT / path).exists(), path
pages = list(ROOT.rglob("*.html"))
for p in pages:
    s = p.read_text(encoding="utf-8")
    assert not re.search(r'(?:href|src)="[^"]*(?:templates/|sample-status-report\\.pdf|samples/status-report-blank\\.md|custom-orders-health-board|pm-lab\\.js|authority\\.js)',s,re.I), p
    assert "## Blank working template" not in s and "## Worked example" not in s, p
js = (ROOT / "operations-demo.js").read_text(encoding="utf-8")
for forbidden in ["fetch(", "XMLHttpRequest", "WebSocket", "localStorage", "sessionStorage", "https://", "http://", "custom-orders-health-board", "firebase", "apiKey", "promptBuilder", "riskScore"]:
    assert forbidden.lower() not in js.lower(), forbidden
page = (ROOT / "pm-lab.html").read_text(encoding="utf-8")
assert "All names, observations and statuses are invented." in page
assert "No sign-in" in page
assert "not predicted consequences" in page
assert 'src="operations-demo.js"' in page
assert 'href="pm-lab.html"' in (ROOT / "platform.html").read_text(encoding="utf-8")
print("PASS: current-tree retired resource absence, public link checks and synthetic demo boundaries")
