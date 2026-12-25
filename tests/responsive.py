"""Responsive regression tests against a local static server."""
import os
from playwright.sync_api import sync_playwright, expect

BASE = os.environ.get("PORTFOLIO_BASE", "http://127.0.0.1:8000")
PAGES = ["/index.html", "/recruiter.html", "/pm-lab.html", "/evidence.html", "/delivery-system.html", "/case-studies/barcode-automation.html", "/release-notes.html", "/authority.html", "/platform.html", "/case-studies/acpc-pimms-rescue.html",
         "/case-studies/custom-order-pipeline.html",
         "/case-studies/ozarke-launch-system.html",
         "/case-studies/steward-product-delivery.html"]
WIDTHS = [320, 360, 390, 411, 430, 749, 768, 1024, 1280, 1920, 2560]

def layout(page, label):
    result = page.evaluate("""() => ({
      viewport: document.documentElement.clientWidth,
      document: document.documentElement.scrollWidth,
      body: document.body.scrollWidth
    })""")
    assert max(result["document"], result["body"]) <= result["viewport"] + 1, (label, result)
    assert page.locator("main#main-content").count() == 1, label
    assert page.locator("h1").count() == 1, label
    assert page.locator("h2").count() > 0, label

def header_alignment(page, label):
    r = page.evaluate("""() => {
        const box = el => {const b = el.getBoundingClientRect(); return {x:b.x,y:b.y,w:b.width,h:b.height,cy:b.y+b.height/2};};
        const brand=box(document.querySelector('.brand-link'));
        const theme=box(document.querySelector('#themeToggle'));
        const menu=box(document.querySelector('#menuToggle'));
        const nav=box(document.querySelector('#siteNav'));
        return {brand,theme,menu,nav,viewport:document.documentElement.clientWidth};
    }""")
    assert abs(r["brand"]["cy"] - r["theme"]["cy"]) <= 2, (label, "theme on second row", r)
    assert r["theme"]["x"] + r["theme"]["w"] <= r["viewport"] + 1, (label, r)
    if r["menu"]["w"] > 0:
        assert abs(r["menu"]["cy"] - r["theme"]["cy"]) <= 2, (label, "menu alignment", r)
    else:
        assert abs(r["nav"]["cy"] - r["theme"]["cy"]) <= 2, (label, "desktop nav alignment", r)

def full_rows(page, selector, expected, label):
    rows = page.locator(selector).evaluate("""el => {
        const bounds=el.getBoundingClientRect();
        const rects=Array.from(el.children).map(c=>c.getBoundingClientRect());
        const rows=[];
        for (const r of rects) {
            let row=rows.find(x=>Math.abs(x.y-r.y)<2);
            if(!row){row={y:r.y,left:r.left,right:r.right,count:0};rows.push(row);}
            row.left=Math.min(row.left,r.left);row.right=Math.max(row.right,r.right);row.count++;
        }
        return {counts:rows.map(r=>r.count),filled:rows.every(r=>Math.abs(r.left-bounds.left)<2&&Math.abs(r.right-bounds.right)<2)};
    }""")
    assert rows["counts"] == expected and rows["filled"], (label, selector, rows)

def check_browser(browser_type):
    browser = browser_type.launch()
    context = browser.new_context(viewport={"width": 320, "height": 850}, reduced_motion="reduce")
    page = context.new_page()
    page.route("https://fonts.googleapis.com/**", lambda route: route.abort())
    page.route("https://fonts.gstatic.com/**", lambda route: route.abort())
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    for path in PAGES:
        page.goto(BASE + path, wait_until="load")
        for theme in ["dark", "light"]:
            if page.locator("html").get_attribute("data-theme") != theme:
                page.locator("#themeToggle").click()
            expect(page.locator("html")).to_have_attribute("data-theme", theme)
            for width in WIDTHS:
                page.set_viewport_size({"width": width, "height": 850})
                layout(page, (browser_type.name, path, theme, width))
                header_alignment(page, (browser_type.name, path, theme, width))
                menu = page.locator("#menuToggle")
                if width < 1040:
                    expect(menu).to_be_visible()
                    expect(page.locator("#siteNav")).to_be_hidden()
                    menu.click()
                    expect(page.locator("#siteNav")).to_be_visible()
                    layout(page, ("open navigation", path, width))
                    page.keyboard.press("Escape")
                    expect(menu).to_have_attribute("aria-expanded", "false")
                    expect(menu).to_be_focused()
                else:
                    expect(menu).to_be_hidden()
                    expect(page.locator("#siteNav")).to_be_visible()
        page.reload(wait_until="load")
        expect(page.locator("html")).to_have_attribute("data-theme", "light")
    page.set_viewport_size({"width": 411, "height": 850})
    page.goto(BASE + "/index.html", wait_until="load")
    page.locator("#menuToggle").click()
    page.locator("#siteNav a[href='#explore']").click()
    expect(page.locator("#menuToggle")).to_have_attribute("aria-expanded", "false")
    expect(page.locator("#page-directory .directory-link")).to_have_count(13)
    expect(page.locator("#casestudy .case-grid")).to_have_count(1)
    expect(page.locator("#casestudy .case-card")).to_have_count(5)
    for width, cases, contacts in [(320,[1,1,1,1,1],[1,1,1,1,1]),(411,[1,1,1,1,1],[1,1,1,1,1]),(749,[2,2,1],[2,2,1]),(1024,[3,2],[2,2,1]),(1440,[3,2],[2,2,1])]:
        page.set_viewport_size({"width":width,"height":850})
        full_rows(page, "#casestudy .case-grid", cases, width)
        full_rows(page, "#contact .contact-grid", contacts, width)
    page.set_viewport_size({"width":411,"height":850})
    page.locator("#page-jumps summary").click()
    page.locator("#page-jumps a[href='#approach']").click()
    expect(page.locator("#fwPrev")).to_be_disabled()
    page.locator("#fwNext").click()
    assert page.locator("#fwHint").inner_text().startswith("Framework 2 of 3")
    assert page.locator("#frameworks .slide:visible").count() == 1
    assert page.locator("#frameworks .fw-list:visible").count() == 1
    assert page.locator("#frameworks .study-svg:visible").count() == 0
    page.set_viewport_size({"width": 749, "height": 850})
    assert page.locator("#fwHint").inner_text().startswith("Framework 2 of 3")
    page.set_viewport_size({"width": 850, "height": 411})
    assert page.locator("#fwHint").inner_text().startswith("Framework 2 of 3")
    layout(page, "landscape")
    page.locator("#fwNext").click()
    expect(page.locator("#fwNext")).to_be_disabled()
    page.locator("#frameworks .cdot[data-i='0']").click()
    expect(page.locator("#fwPrev")).to_be_disabled()
    page.set_viewport_size({"width": 320, "height": 850})
    page.goto(BASE + "/index.html")
    page.keyboard.press("Tab")
    expect(page.locator(".skip-link")).to_be_focused()
    page.keyboard.press("Enter")
    expect(page.locator("main")).to_be_focused()
    page.goto(BASE + "/pm-lab.html")
    expect(page.locator("#lab-raid article")).to_have_count(3)
    expect(page.locator("#lab-metrics")).to_contain_text("3 total RAID entries")
    for scenario_name, forecast, estimate, variance, risk_count, raid_count in [
        ("normal",30,9600,0,1,3),("delayed",36,11500,6,2,4),("recovery",32,10400,2,1,2)]:
        page.locator("#scenario").select_option(scenario_name)
        for decision in ["review","approve","defer","reject"]:
            page.locator("#change-decision").select_option(decision)
            days = 3 if decision == "approve" else 0
            cost = 750 if decision == "approve" else 0
            expect(page.locator("#lab-report")).to_contain_text("Original baseline: day 30; $10,000")
            expect(page.locator("#lab-report")).to_contain_text(f"day {forecast+days} forecast vs day {30+days} current baseline; variance {variance} days")
            expect(page.locator("#lab-report")).to_contain_text(f"${estimate+cost:,} forecast vs ${10000+cost:,} current baseline")
            expect(page.locator("#lab-metrics")).to_contain_text(f"{raid_count} total RAID entries")
            expect(page.locator("#lab-raid article")).to_have_count(raid_count)
            expect(page.locator("#lab-metrics .impact-card").last.locator(".impact-v")).to_have_text(str(risk_count))
    page.locator("#change-decision").select_option("review")
    page.locator("#scenario").select_option("delayed")
    expect(page.locator("#lab-metrics")).to_contain_text("At risk")
    expect(page.locator("#lab-report")).to_contain_text("day 36")
    page.locator("#change-decision").select_option("approve")
    expect(page.locator("#lab-report")).to_contain_text("day 39")
    expect(page.locator("#lab-gantt")).to_be_visible()
    expect(page.locator("#lab-gantt .gantt-bar")).to_have_count(4)
    expect(page.locator("#lab-report")).to_contain_text("$10,750")
    layout(page, "PM lab delayed and approved")
    page.locator("#reset-lab").click()
    expect(page.locator("#scenario")).to_have_value("normal")
    expect(page.locator("#change-decision")).to_have_value("review")
    page.goto(BASE + "/evidence.html")
    links = page.locator("#evidence-grid a[download][href^='templates/']")
    expect(links).to_have_count(16)
    paths = links.evaluate_all("els => els.map(a => a.getAttribute('href'))")
    for path in paths:
        # Treat each download as a fresh visitor action; Chromium limits bursts
        # of repeated automatic downloads in a single document.
        print("Checking download", path, flush=True)
        download_page = context.new_page()
        download_page.route("https://fonts.googleapis.com/**", lambda route: route.abort())
        download_page.route("https://fonts.gstatic.com/**", lambda route: route.abort())
        download_page.goto(BASE + "/evidence.html", wait_until="load")
        link = download_page.locator(f'a[download][href="{path}"]')
        expected_name = link.get_attribute("download") or path.split("/")[-1]
        with download_page.expect_download() as download_info:
            link.click()
        download = download_info.value
        assert download.suggested_filename == expected_name, path
        assert download.failure() is None, path
        with open(download.path(), encoding="utf-8") as artifact:
            content = artifact.read()
        assert "## Blank working template" in content, path
        assert ("## Worked example" in content) == ("/blank/" not in path), path
        download_page.close()
    sample = page.request.get(BASE + "/sample-status-report.pdf")
    assert sample.ok and sample.body().startswith(b"%PDF-")
    with page.expect_download() as blank_info:
        page.locator("a[download][href='samples/status-report-blank.md']").click()
    assert blank_info.value.suggested_filename == "status-report-blank.md"
    assert blank_info.value.failure() is None
    page.locator("#evidence-filter").select_option("public")
    expect(page.locator(".evidence-item:visible")).to_have_count(2)
    page.locator("#evidence-search").fill("zz-no-match")
    expect(page.locator("#evidence-empty")).to_be_visible()
    layout(page, "evidence filter")
    page.goto(BASE + "/authority.html")
    for state,ontrack,critical,variance in [("baseline","2 / 3","1","+5%"),("supplier","1 / 3","3","+15%"),("recovery","2 / 3","1","+8.8%")]:
        page.locator("#command-scenario").select_option(state)
        expect(page.locator("#cmd-ontrack")).to_have_text(ontrack)
        expect(page.locator("#cmd-critical")).to_have_text(critical)
        expect(page.locator("#cmd-variance")).to_have_text(variance)
        expect(page.locator("#command-decision")).to_contain_text("Reporting D")
    page.locator("#command-scenario").select_option("supplier")
    expect(page.locator("#cmd-ontrack")).to_have_text("1 / 3")
    expect(page.locator("#cmd-critical")).to_have_text("3")
    expect(page.locator("#cmd-variance")).to_have_text("+15%")
    page.locator("#decision-scenario").select_option("budget")
    page.locator("#decision-choice").select_option("commit")
    expect(page.locator("#decision-result")).to_contain_text("unapproved")
    page.locator("#process-library details").nth(1).locator("summary").click()
    expect(page.locator("#process-library details").nth(1)).to_have_attribute("open", "")
    layout(page, "authority interactive states")
    page.set_viewport_size({"width": 749, "height": 850})
    expect(page.locator("#command-scenario")).to_have_value("supplier")
    layout(page, "authority unfolded")
    page.goto(BASE + "/platform.html")
    page.set_viewport_size({"width": 320, "height": 850})
    page.locator("#role-filter").select_option("software")
    expect(page.locator("#role-projects article:visible")).to_have_count(2)
    page.locator("#ask-query").fill("project rescue")
    page.locator("#ask-form button").click()
    expect(page.locator("#ask-answer")).to_contain_text("one-month")
    page.locator("#ask-query").fill("zzunknown")
    page.locator("#ask-form button").click()
    expect(page.locator("#ask-answer")).to_contain_text("No supported answer")
    page.locator("#ask-query").fill("supply chain")
    page.locator("#ask-form button").click()
    expect(page.locator("#ask-answer")).to_contain_text("custom-order")
    page.locator("#counter-details summary").click()
    expect(page.locator("#analytics-status")).to_contain_text("disabled")
    page.locator("#analytics-enable").click()
    expect(page.locator("#analytics-status")).to_contain_text("enabled")
    page.reload()
    page.locator("#counter-details summary").click()
    expect(page.locator("#metric-visits")).to_have_text("1")
    page.locator("#analytics-clear").click()
    expect(page.locator("#metric-visits")).to_have_text("0")
    expect(page.locator("#analytics-status")).to_contain_text("disabled")
    layout(page, "platform interactive states")
    page.set_viewport_size({"width": 749, "height": 850})
    layout(page, "platform unfolded")
    # Recruiter-first path: outcomes precede the optional full directory.
    page.goto(BASE + "/index.html")
    assert page.locator("#highlights").evaluate("(el) => Boolean(el.compareDocumentPosition(document.querySelector('#explore')) & Node.DOCUMENT_POSITION_FOLLOWING)")
    expect(page.locator(".executive-hero .hero-actions a[href='recruiter.html']")).to_be_visible()
    expect(page.locator(".executive-hero .hero-actions a[download]")).to_be_visible()
    expect(page.locator("#help .help-proof")).to_have_count(4)
    with page.expect_download() as resume_info:
        page.locator(".executive-hero .hero-actions a[download]").click()
    resume_download = resume_info.value
    assert resume_download.suggested_filename == "Edward_Felicia_Resume.pdf"
    assert resume_download.failure() is None
    with open(resume_download.path(), "rb") as resume_file:
        assert resume_file.read(5) == b"%PDF-"
    expect(page.locator(".executive-hero .hero-actions a[href='platform.html#capability']")).to_be_visible()
    assert page.locator("#casestudy").evaluate("(el) => Boolean(el.compareDocumentPosition(document.querySelector('#work')) & Node.DOCUMENT_POSITION_FOLLOWING)")
    assert page.locator("#casestudy .case-card").last.get_attribute("href") == "case-studies/steward-product-delivery.html"
    page.locator(".executive-hero .hero-actions a[href='platform.html#capability']").click()
    expect(page.locator("#capability")).to_be_visible()
    expect(page.locator("#capability a[href='index.html#contact']")).to_be_visible()
    expect(page.locator("#capability a[href^='https://mail.google.com/']")).to_be_visible()
    page.goto(BASE + "/index.html")
    page.locator(".executive-hero .hero-actions a[href='recruiter.html']").click()
    expect(page.locator(".recruiter-actions a[download]")).to_be_visible()
    expect(page.locator(".recruiter-actions a[href='#contact']")).to_be_visible()
    page.locator(".recruiter-actions a[href='#contact']").click()
    expect(page.locator("#contact a[href^='https://mail.google.com/']")).to_be_visible()
    expect(page.locator("#contact a[href='mailto:edwardjohnfelicia@gmail.com']").first).to_be_visible()
    page.evaluate("Object.defineProperty(navigator, 'clipboard', {configurable:true, value:{writeText: async (s) => {window.testCopiedEmail=s;}}})")
    page.locator("#contact [data-copy-email]").click()
    expect(page.locator("#contact .email-copy-status")).to_have_text("Email address copied.")
    assert page.evaluate("window.testCopiedEmail") == "edwardjohnfelicia@gmail.com"
    page.evaluate("Object.defineProperty(navigator, 'clipboard', {configurable:true, value:{writeText: async () => {throw new Error('blocked');}}})")
    page.locator("#contact [data-copy-email]").click()
    expect(page.locator("#contact .email-copy-status")).to_have_text("Copy the email address shown above manually.")
    page.goto(BASE + "/index.html#contact")
    expect(page.locator("#contact-email a[href^='https://mail.google.com/']")).to_have_attribute("href", "https://mail.google.com/mail/?view=cm&fs=1&to=edwardjohnfelicia%40gmail.com")
    expect(page.locator("#certs a[href='https://verify.skilljar.com/c/jqcvxneruhhi']")).to_have_count(1)
    expect(page.locator("#certs a[href='credentials/pmi-basics-of-scrum.webp']")).to_have_count(1)
    certificate = page.request.get(BASE + "/credentials/pmi-basics-of-scrum.webp")
    assert certificate.ok and certificate.body()[:4] == b"RIFF" and certificate.body()[8:12] == b"WEBP"
    expect(page.locator("#certs")).to_contain_text("registration valid through 2029")
    page.set_viewport_size({"width":1280,"height":850})
    page.locator("#siteNav a").filter(has_text="Business owners").click()
    expect(page.locator("h1")).to_have_text("Reliable delivery. Stronger operations.")
    expect(page.locator("#siteNav a[aria-current='page']")).to_have_text("Business owners")
    expect(page.locator("header a[href='index.html#contact']")).to_be_visible()
    page.set_viewport_size({"width":411,"height":850})
    page.goto(BASE + "/index.html")
    page.locator("#menuToggle").click()
    page.locator("#siteNav a").filter(has_text="Business owners").click()
    expect(page.locator("h1")).to_have_text("Reliable delivery. Stronger operations.")
    page.goto(BASE + "/recruiter.html")
    expect(page.locator("#role-paths .role-path")).to_have_count(5)
    for role, count in [("software",2),("commerce",1),("operations",3),("supply",2),("program",4)]:
        page.goto(BASE + "/recruiter.html")
        page.locator(f"#role-paths a[href='platform.html?role={role}#relevant-work']").click()
        expect(page.locator("#role-filter")).to_have_value(role)
        expect(page.locator("#role-projects article:visible")).to_have_count(count)
        expect(page.locator("#role-prompt")).not_to_be_empty()
        layout(page, ("role path",role))
        page.locator("#role-filter").select_option("all")
        expect(page.locator("#role-projects article:visible")).to_have_count(5)
    page.goto(BASE + "/platform.html?role=unknown#relevant-work")
    expect(page.locator("#role-filter")).to_have_value("all")
    expect(page.locator("#role-projects article:visible")).to_have_count(5)
    # Follow the numbered tour through all 13 pages, checking shared navigation.
    page.goto(BASE + "/index.html")
    directory = page.locator("#page-directory .directory-link").evaluate_all("els => els.map(a => a.getAttribute('href'))")
    assert len(directory) == len(set(directory)) == len(PAGES), directory
    assert {"/"+p for p in directory} == set(PAGES), directory
    for i, target in enumerate(directory):
        if i:
            page.locator(".journey-next[rel='next']").click()
        assert page.url.split("#")[0].endswith("/"+target), (i,target,page.url)
        expect(page.locator(".journey-location")).to_contain_text(f"Page {i+1} of 13")
        assert page.locator("#siteNav a").count() == 6
        assert page.locator("#siteNav a").filter(has_text="Business owners").count() == 1
        assert page.locator("#siteNav a").filter(has_text="All pages").count() == 1
        if i:
            assert page.locator(".journey-prev[rel='prev']").count() == 1
            assert page.locator(".page-trail [aria-current='page']").count() == 1
    page.locator(".journey-directory").click()
    expect(page.locator("#page-directory .directory-link")).to_have_count(13)
    assert not errors, errors
    context.close()
    context = browser.new_context(java_script_enabled=False, viewport={"width": 320, "height": 850})
    page = context.new_page()
    page.route("https://fonts.googleapis.com/**", lambda route: route.abort())
    page.route("https://fonts.gstatic.com/**", lambda route: route.abort())
    for path in PAGES:
        page.goto(BASE + path, wait_until="load")
        layout(page, ("no JS", path))
        expect(page.locator("#siteNav")).to_be_visible()
        expect(page.locator("#siteNav a").filter(has_text="All pages")).to_be_visible()
        expect(page.locator("#siteNav a").filter(has_text="Business owners")).to_be_visible()
        expect(page.locator("main h1")).to_be_visible()
        if path == PAGES[0]:
            assert page.locator("#frameworks .slide:visible").count() == 3
            assert page.locator(".reveal").first.evaluate("(el) => getComputedStyle(el).opacity") == "1"
    context.close()
    browser.close()
    print(browser_type.name, "passed responsive, interaction and no-JS checks")

with sync_playwright() as playwright:
    for engine in os.environ.get("BROWSERS", "chromium,firefox,webkit").split(","):
        check_browser(getattr(playwright, engine))
