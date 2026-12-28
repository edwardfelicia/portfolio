"""Read-only public production observations. No form submissions or private data."""
import json
import re
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
BASE="https://edwardfelicia.github.io/portfolio/"
HOST="edwardfelicia.github.io"
PAGES=sorted(p.relative_to(Path.cwd()).as_posix() for p in Path.cwd().rglob("*.html") if not any(x.startswith(".") for x in p.relative_to(Path.cwd()).parts))
names=["project-charter","milestone-plan","raid-log","raci","change-request","release-readiness","sop-handoff","retrospective"]
retired=[f"templates/{p}.md" for p in names]+[f"templates/blank/{p}.md" for p in names]+["samples/status-report-blank.md","sample-status-report.pdf","pm-lab.js","authority.js"]
targets=[("page",BASE if p=="index.html" else BASE+p) for p in PAGES]
targets += [("asset",BASE+p) for p in ["Edward_Felicia_Resume.pdf","credentials/pmi-basics-of-scrum.webp","sitemap.xml","og.png","og-case-barcode.png"]]
targets += [("retired",BASE+p) for p in retired]
targets += [("entry","https://edwardfelicia.github.io/"),("app","https://edwardfelicia.github.io/barcode-label-generator/"),("app","https://edwardfelicia.github.io/steward/")]
targets += [("robots","https://edwardfelicia.github.io/robots.txt")]
# Public issuer URLs and professional profile entrypoints: HTTP reachability only.
# A 200 response does not verify identity, license standing, certificate status or matching role title.
targets += [("issuer",u) for u in [
    "https://www.linkedin.com/learning/certificates/e7ed7ed694c291868dca1e35ad1173f1a7624fd5a515f5b5f791c393607edc1c",
    "https://www.linkedin.com/learning/certificates/ca208e9d2611e527c1d3432ea64b40fa6312d06de795ddf9198528ec9e83644c",
    "https://www.credly.com/badges/9c57744e-c4bd-4206-accf-2ef4157ff8ab",
    "https://www.credly.com/badges/f054a2f6-9955-48cc-a81d-baaef7a26086",
    "https://verify.skilljar.com/c/jqcvxneruhhi",
]]
targets += [("profile",u) for u in [
    "https://www.linkedin.com/in/edward-felicia",
    "https://www.upwork.com/freelancers/~015906ec03463ba331",
    "https://v2.onlinejobs.ph/jobseekers/info/1131939",
]]
def probe(item):
    kind,url=item
    rec={"kind":kind,"url":url}
    started=time.monotonic()
    try:
        with urlopen(Request(url,headers={"User-Agent":"PortfolioReadOnlyQA/1.0"},method="GET"),timeout=10) as r:
            rec.update(status=r.status,final_url=r.url.split("?")[0],content_type=r.headers.get("Content-Type"))
            sample=r.read(128*1024)
            if kind=="page":
                text=sample.decode("utf-8","replace")
                versions=re.findall(r"Portfolio v(\d+\.\d+\.\d+)",text)
                rec["version"]=versions[-1] if versions else None
                canon=re.search(r'<link rel="canonical" href="([^"]+)">',text)
                rec["canonical"]=canon.group(1) if canon else None
            if kind=="robots":
                rec["portfolio_sitemap_listed"]=b"Sitemap: https://edwardfelicia.github.io/portfolio/sitemap.xml" in sample
                rec["allows_public_sites"]=b"Allow: /" in sample
            if kind=="asset":
                rec["valid_signature"]=sample.startswith(b"%PDF-") if url.endswith(".pdf") else (sample[:4]==b"RIFF" and sample[8:12]==b"WEBP") if url.endswith(".webp") else sample.startswith(b"\x89PNG\r\n\x1a\n") if url.endswith(".png") else b"<urlset" in sample
    except HTTPError as e: rec.update(status=e.code,final_url=e.url.split("?")[0],error="HTTP "+str(e.code))
    except Exception as e: rec["error"]=str(e)[:300]
    rec["elapsed_ms"]=round((time.monotonic()-started)*1000)
    return rec
with ThreadPoolExecutor(max_workers=6) as pool:
    results=list(pool.map(probe,targets))
report={"expected_checkout_version":Path("VERSION").read_text().strip(),"observations":results,"browser":{},"limits":"Read-only runner network, no actual inquiry, no independent identity or physical device, app entry load and issuer/profile HTTP reachability only; not issuer/person verified."}
browser_report=report["browser"]
canonical=next(r for r in results if r["url"]==BASE)
if canonical.get("status")==200:
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            ctx=browser.new_context(viewport={"width":411,"height":850},reduced_motion="reduce")
            page=ctx.new_page()
            requests=[]
            def guard(route):
                req=route.request
                h=urlsplit(req.url).hostname
                requests.append({"method":req.method,"host":h,"type":req.resource_type})
                if req.method not in ["GET","HEAD"] or h not in [HOST,"fonts.googleapis.com","fonts.gstatic.com"]:
                    route.abort()
                else: route.continue_()
            ctx.route("**/*",guard)
            page.goto(BASE,wait_until="load",timeout=20000)
            browser_report["canonical_url"]=page.url
            browser_report["version"]=canonical.get("version")
            browser_report["home_h1"]=page.locator("h1").inner_text()
            browser_report["form_action"]=page.locator(".inquiry-form").get_attribute("action") if page.locator(".inquiry-form").count() else None
            browser_report["counts_default_off"]=page.evaluate("localStorage.getItem('portfolio-local-counts-v1')===null")
            browser_report["initial_requests"]=list(requests)
            browser_report["initial_external_hosts"]=sorted(set(r["host"] for r in requests if r["host"] and r["host"]!=HOST))
            page.locator("#menuToggle").click(timeout=5000)
            page.locator("#siteNav a").filter(has_text="Business owners").click(timeout=5000)
            browser_report["business_route"]=page.url
            page.goto(BASE+"pm-lab.html",wait_until="load",timeout=20000)
            browser_report["demo_h1"]=page.locator("h1").inner_text()
            try: page.wait_for_load_state("networkidle",timeout=5000)
            except Exception: pass
            requests.clear()
            page.locator("#ops-scenario").select_option("demand",timeout=5000)
            page.locator("#ops-period").select_option("follow",timeout=5000)
            page.locator("#ops-filter").select_option(label="Watch",timeout=5000)
            page.locator("#ops-choice").select_option("1",timeout=5000)
            browser_report["demo_filtered_count"]=page.locator("#ops-records article").count()
            browser_report["demo_decision"]=page.locator("#ops-response").inner_text(timeout=5000)
            browser_report["demo_interaction_requests"]=list(requests)
            page.goto(BASE+"recruiter.html#contact",wait_until="load",timeout=20000)
            browser_report["recruiter_form_action"]=page.locator(".inquiry-form").get_attribute("action",timeout=5000)
            browser_report["form_method"]=page.locator(".inquiry-form").get_attribute("method",timeout=5000)
            browser_report["recruiter_navigation_ms"]=page.evaluate("Math.round(performance.getEntriesByType('navigation')[0].loadEventEnd)")
            # Production-only, read-only acceptance: follow every public page-tour route.
            # All requests are still intercepted above; no form is submitted.
            page.goto(BASE+"index.html",wait_until="load",timeout=20000)
            directory=page.locator("#page-directory .directory-link").evaluate_all(
                "els => els.map(a => a.getAttribute('href'))")
            if len(directory)!=13 or len(set(directory))!=13:
                raise AssertionError("Unexpected public directory: "+str(directory))
            tour=[]
            for i,target in enumerate(directory):
                if i:
                    page.locator(".journey-next[rel='next']").click(timeout=10000)
                if not page.url.split("#")[0].endswith("/"+target):
                    raise AssertionError("Tour mismatch "+str((i,target,page.url)))
                label=page.locator(".journey-location").inner_text(timeout=5000)
                if not label.startswith("Page "+str(i+1)+" of 13"):
                    raise AssertionError("Tour numbering mismatch "+str((i,label)))
                tour.append({"index":i+1,"page":target,"label":label})
            browser_report["tour"]=tour
            browser_report["tour_passed"]=len(tour)==13

            # Follow every hiring role route from recruiter to public business-owner work.
            role_counts={"software":2,"commerce":1,"operations":3,"supply":2,"program":4}
            roles={}
            for role,count in role_counts.items():
                page.goto(BASE+"recruiter.html",wait_until="load",timeout=20000)
                page.locator(f"#role-paths a[href='platform.html?role={role}#relevant-work']").click(timeout=10000)
                actual=page.locator("#role-filter").input_value(timeout=5000)
                visible=page.locator("#role-projects article:visible").count()
                if (actual,visible)!=(role,count):
                    raise AssertionError("Live recruiter role-path mismatch "+str((role,actual,visible,count)))
                roles[role]=visible
            browser_report["role_paths"]=roles
            page.goto(BASE+"evidence.html",wait_until="load",timeout=20000)
            page.locator("#evidence-filter").select_option("public",timeout=5000)
            visible=page.locator(".evidence-item:visible").count()
            if visible!=2:
                raise AssertionError("Public evidence count changed: "+str(visible))
            page.locator("#evidence-search").fill("zz-no-match",timeout=5000)
            if not page.locator("#evidence-empty").is_visible(timeout=5000):
                raise AssertionError("Evidence empty state not announced")
            browser_report["public_evidence_filter_count"]=visible
            # Controlled mobile-shaped network profile against *live production*.
            # This is laboratory emulation, NOT field Core Web Vitals or a physical phone.
            slow=ctx.new_page()
            slow.set_viewport_size({"width":411,"height":850})
            cdp=ctx.new_cdp_session(slow)
            cdp.send("Network.enable")
            cdp.send("Network.setCacheDisabled",{"cacheDisabled":True})
            cdp.send("Network.emulateNetworkConditions",{
                "offline":False, "latency":150,
                "downloadThroughput":1.6*1024*1024/8,
                "uploadThroughput":750*1024/8,
                "connectionType":"cellular4g",
            })
            slow.goto(BASE,wait_until="load",timeout=60000)
            browser_report["synthetic_mobile_profile"] = slow.evaluate("""() => {
              const nav=performance.getEntriesByType('navigation')[0], paint=performance.getEntriesByType('paint');
              return {emulated:true,viewport:document.documentElement.clientWidth,
                horizontalOverflow:document.documentElement.scrollWidth>document.documentElement.clientWidth+1,
                dclMs:Math.round(nav.domContentLoadedEventEnd),
                loadMs:Math.round(nav.loadEventEnd),
                fcpMs:Math.round((paint.find(e=>e.name==='first-contentful-paint')||{}).startTime||0),
                fontStatus:document.fonts.status,
                caveat:'one simulated 4G profile, not field CWV or real-device network'};
            }""")
            if browser_report["synthetic_mobile_profile"]["horizontalOverflow"]:
                raise AssertionError("Production mobile throttle revealed horizontal overflow")
            slow.close()
            browser_report["completed"]=True
            ctx.close();browser.close()
    except Exception as e: browser_report["error"]=str(e)[:600]
else: browser_report["error"]="Canonical unavailable to runner; skipped browser tasks"
Path("production-readonly-report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print("Production read-only observed version",canonical.get("version"),"checkout",report["expected_checkout_version"])
print("HTTP observations",len(results),"pages 200",sum(r.get("status")==200 for r in results if r["kind"]=="page"),"retired 404/410",sum(r.get("status") in [404,410] for r in results if r["kind"]=="retired"))
print("Browser diagnostics",json.dumps(browser_report))
