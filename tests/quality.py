"""Automated accessibility scan + local diagnostics (not field Web Vitals)."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

BASE = os.environ.get("PORTFOLIO_BASE", "http://127.0.0.1:8000")
AXE = os.environ.get("AXE_PATH", "/tmp/portfolio-qa/node_modules/axe-core/axe.min.js")
PAGES = sorted("/" + p.relative_to(Path.cwd()).as_posix() for p in Path.cwd().rglob("*.html")
               if not any(part.startswith(".") for part in p.relative_to(Path.cwd()).parts))
report = []
failures = []

def scan(page, path, width, theme, state):
    result = page.evaluate("""async () => {
      const a=await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
      return {violations:a.violations.map(v=>({id:v.id,impact:v.impact,description:v.description,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))})),incomplete:a.incomplete.map(v=>({id:v.id,impact:v.impact,targets:v.nodes.map(n=>n.target)})),passes:a.passes.length};
    }""")
    metrics = page.evaluate("""() => {
      const n=performance.getEntriesByType('navigation')[0];
      const r=performance.getEntriesByType('resource');
      return {domContentLoadedMs:Math.round(n.domContentLoadedEventEnd),loadMs:Math.round(n.loadEventEnd),localResourceCount:r.filter(x=>x.name.startsWith(location.origin)).length,decodedLocalBytes:(n.decodedBodySize||0)+r.filter(x=>x.name.startsWith(location.origin)).reduce((a,x)=>a+x.decodedBodySize,0)};
    }""")
    record = {"page":path,"width":width,"theme":theme,"state":state,"accessibility":result,"localDiagnostics":metrics}
    report.append(record)
    if result["violations"]:
        failures.append((path,width,theme,state,[v["id"] for v in result["violations"]]))
    print(path,width,theme,state,"violations",len(result["violations"]),"manual-review rules",len(result["incomplete"]),"load ms (local)",metrics["loadMs"])

with sync_playwright() as p:
    browser = p.chromium.launch()
    for theme in ["dark", "light"]:
        context = browser.new_context(color_scheme=theme, reduced_motion="reduce")
        page = context.new_page()
        # Local/fallback-font diagnostic only: external network timing is excluded.
        page.route("https://fonts.googleapis.com/**", lambda route: route.abort())
        page.route("https://fonts.gstatic.com/**", lambda route: route.abort())
        for path in PAGES:
            for width in [320, 1280]:
                page.set_viewport_size({"width":width,"height":850})
                page.goto(BASE+path,wait_until="load")
                expect(page.locator("html")).to_have_attribute("data-theme",theme)
                page.add_script_tag(path=AXE)
                scan(page,path,width,theme,"default")
                if width == 320 and path == "/index.html":
                    page.locator("#menuToggle").click()
                    scan(page,path,width,theme,"open menu")
                    page.keyboard.press("Escape")
                if width == 320 and path in ["/index.html","/recruiter.html"]:
                    page.locator("#inquiry-email").fill("test@gmial.com")
                    page.locator("#inquiry-company").focus()
                    expect(page.locator("#inquiry-email-warning")).to_contain_text("gmail.com")
                    scan(page,path,width,theme,"email typo advisory")
                if width == 320 and path == "/platform.html":
                    page.locator("#role-filter").select_option("supply")
                    scan(page,path,width,theme,"supply chain role")
                if width == 320 and path == "/pm-lab.html":
                    page.locator("#ops-scenario").select_option("quality")
                    page.locator("#ops-period").select_option("follow")
                    page.locator("#ops-choice").select_option("1")
                    scan(page,path,width,theme,"quality follow-up")
        context.close()
    browser.close()
Path("quality-report.json").write_text(json.dumps({"method":"axe-core WCAG-tag scan; local diagnostics exclude remote fonts; incomplete rules require manual review","scans":report},indent=2),encoding="utf-8")
for failure in failures: print("FAIL", failure)
assert not failures, f"{len(failures)} accessibility scan(s) reported violations; inspect quality-report.json"
print("PASS",len(report),"automated accessibility scans; manual checks still required")
