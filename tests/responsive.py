"""Responsive regression tests against a local static server."""
import os
from urllib.parse import parse_qs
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


# Intercept the exact external endpoint before clicking. No real inquiry, quota use or email.
def check_inquiry(page, path, js_enabled=True):
    endpoint = "https://formspree.io/f/xzegygkk"
    captured = []
    def mock_post(route):
        request = route.request
        captured.append((request.method, parse_qs(request.post_data or "", keep_blank_values=True)))
        route.fulfill(status=200, content_type="text/html", body="<html><title>Mock only</title><h1>Test submission intercepted</h1></html>")
    page.route(endpoint, mock_post)
    try:
        page.goto(BASE + path + "#contact")
        form = page.locator(".inquiry-form")
        expect(form).to_have_attribute("action", endpoint)
        expect(form).to_have_attribute("method", "POST")
        expect(form.locator('[name="_gotcha"]')).to_be_hidden()
        assert form.locator('[name="_gotcha"]').input_value() == ""
        expect(form.locator('button[type="submit"]')).to_be_visible()
        assert not form.evaluate("(f) => f.checkValidity()")
        form.locator('[name="name"]').fill("Synthetic QA visitor")
        form.locator('[name="message"]').fill("Mock submission; do not send.")
        form.locator('[name="email"]').fill("invalid-email")
        assert not form.evaluate("(f) => f.checkValidity()")
        if js_enabled:
            form.locator('[name="email"]').fill("test@gmial.com")
            form.locator('[name="company"]').focus()
            expect(page.locator("#inquiry-email-warning")).to_contain_text("gmail.com")
        form.locator('[name="email"]').fill("visitor@example.com")
        form.locator('[name="linkedin"]').fill("not-a-url")
        assert not form.evaluate("(f) => f.checkValidity()")
        form.locator('[name="linkedin"]').fill("")
        assert form.evaluate("(f) => f.checkValidity()")
        if js_enabled:
            expect(page.locator("#inquiry-email-warning")).to_be_empty()
        form.locator('[name="company"]').fill("Example Co")
        form.locator('[name="inquiry_type"]').select_option("Hiring")
        form.locator('[name="linkedin"]').fill("https://www.linkedin.com/in/example")
        assert not captured
        with page.expect_navigation():
            form.locator('button[type="submit"]').click()
        expect(page.locator("h1")).to_have_text("Test submission intercepted")
        assert len(captured) == 1, captured
        method, data = captured[0]
        assert method == "POST", method
        assert data == {"name":["Synthetic QA visitor"],"email":["visitor@example.com"],"company":["Example Co"],"inquiry_type":["Hiring"],"linkedin":["https://www.linkedin.com/in/example"],"message":["Mock submission; do not send."],"_gotcha":[""]}, data
    finally:
        page.unroute(endpoint, mock_post)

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
    expect(page.locator("#frameworks .impact-card")).to_have_count(3)
    expect(page.locator("#frameworks .impact-card").first).to_be_visible()
    page.set_viewport_size({"width": 749, "height": 850})
    layout(page, "capability summaries unfolded")
    page.set_viewport_size({"width": 850, "height": 411})
    layout(page, "landscape")
    page.set_viewport_size({"width": 320, "height": 850})
    page.goto(BASE + "/index.html")
    page.keyboard.press("Tab")
    expect(page.locator(".skip-link")).to_be_focused()
    page.keyboard.press("Enter")
    expect(page.locator("main")).to_be_focused()
    page.goto(BASE + "/pm-lab.html")
    expect(page.locator("h1")).to_have_text("Operations Control Room")
    expect(page.locator("#ops-records article")).to_have_count(8)
    expect(page.locator("#ops-kpis .impact-v")).to_have_text(["8","5","2","1"])
    demo_requests = []
    def collect_demo_request(request):
        demo_requests.append(request.url)
    page.on("request", collect_demo_request)
    for scenario, period, counts in [
        ("supply","initial",[8,5,2,1]),("supply","follow",[8,6,2,0]),
        ("demand","initial",[8,3,4,1]),("demand","follow",[8,4,4,0]),
        ("quality","initial",[8,5,2,1]),("quality","follow",[8,6,2,0])]:
        page.locator("#ops-scenario").select_option(scenario)
        page.locator("#ops-period").select_option(period)
        page.locator("#ops-filter").select_option("all")
        page.locator("#ops-area").select_option("all")
        expect(page.locator("#ops-kpis .impact-v")).to_have_text([str(n) for n in counts])
        expect(page.locator("#ops-records article")).to_have_count(8)
        for status,count in zip(["On track","Watch","Critical"], counts[1:]):
            page.locator("#ops-filter").select_option(label=status)
            expect(page.locator("#ops-records article")).to_have_count(count)
        page.locator("#ops-filter").select_option("all")
        page.locator("#ops-area").select_option(label="Manufacturing")
        expect(page.locator("#ops-records article")).to_have_count(3)
        page.locator("#ops-area").select_option(label="Operations")
        page.locator("#ops-filter").select_option(label="Critical")
        expect(page.locator("#ops-empty")).to_be_visible()
        page.locator("#ops-area").select_option("all")
        page.locator("#ops-filter").select_option("all")
        for choice in ["0","1","2"]:
            page.locator("#ops-choice").select_option(choice)
            expect(page.locator("#ops-response")).not_to_have_text("Choose a direction to explore the business trade-off. No change to the sample data is implied.")
            expect(page.locator("#ops-kpis .impact-v")).to_have_text([str(n) for n in counts])
        page.locator("#ops-choice").select_option("none")
        layout(page, ("operations demo",scenario,period))
    page.locator("#ops-scenario").select_option("quality")
    page.locator("#ops-period").select_option("follow")
    page.set_viewport_size({"width":749,"height":850})
    expect(page.locator("#ops-period")).to_have_value("follow")
    layout(page, "operations demo unfolded")
    page.locator("#ops-reset").click()
    expect(page.locator("#ops-scenario")).to_have_value("supply")
    expect(page.locator("#ops-period")).to_have_value("initial")
    expect(page.locator("#ops-kpis .impact-v")).to_have_text(["8","5","2","1"])
    page.remove_listener("request", collect_demo_request)
    assert not demo_requests, demo_requests
    page.goto(BASE + "/evidence.html")
    expect(page.locator("#evidence-grid a[download]")).to_have_count(0)
    for retired in ["templates/project-charter.md","templates/blank/project-charter.md","samples/status-report-blank.md","sample-status-report.pdf","pm-lab.js","authority.js"]:
        assert page.request.get(BASE + "/" + retired).status == 404, retired
    page.locator("#evidence-filter").select_option("public")
    expect(page.locator(".evidence-item:visible")).to_have_count(2)
    page.locator("#evidence-search").fill("zz-no-match")
    expect(page.locator("#evidence-empty")).to_be_visible()
    layout(page, "evidence filter")
    page.goto(BASE + "/authority.html")
    expect(page.locator("#command-center a[href='pm-lab.html']")).to_be_visible()
    expect(page.locator("#decision-lab a[href='pm-lab.html']")).to_be_visible()
    expect(page.locator("#process-library a[href='delivery-system.html']")).to_be_visible()
    layout(page, "consolidated authority page")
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
    expect(page.locator(".executive-hero .hero-actions a[href='platform.html']")).to_be_visible()
    assert page.locator("#casestudy").evaluate("(el) => Boolean(el.compareDocumentPosition(document.querySelector('#work')) & Node.DOCUMENT_POSITION_FOLLOWING)")
    assert page.locator("#casestudy .case-card").last.get_attribute("href") == "case-studies/steward-product-delivery.html"
    page.locator(".executive-hero .hero-actions a[href='platform.html']").click()
    expect(page.locator("#capability")).to_be_visible()
    expect(page.locator("#capability .capability-proof a")).to_have_count(3)
    expect(page.locator("#privacy")).to_contain_text("not a deletion period")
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
    # The previous desktop flex layout squeezed the qualification names into tiny columns.
    for w, cols in [(411,1),(1440,2)]:
        page.set_viewport_size({"width":w,"height":850})
        expect(page.locator("#certs .cert")).to_have_count(10)
        widths=page.locator("#certs .cert").evaluate_all("els=>els.map(e=>({w:e.clientWidth,n:e.querySelector('.c-name').getBoundingClientRect().width}))")
        assert all(r["n"] >= 100 and r["w"] >= 240 for r in widths), (w,widths)
        grid=page.locator("#certs .certlist").evaluate("e=>getComputedStyle(e).gridTemplateColumns.split(' ').length")
        assert grid == cols,(w,grid)
        layout(page,("credential cards",w))
    page.set_viewport_size({"width":1280,"height":850})
    page.set_viewport_size({"width":1280,"height":850})
    page.locator("#siteNav a").filter(has_text="Business owners").click()
    expect(page.locator("h1")).to_have_text("When operations get complicated, bring decisions into focus.")
    expect(page.locator("#siteNav a[aria-current='page']")).to_have_text("Business owners")
    expect(page.locator("header a[href='index.html#contact']")).to_be_visible()
    page.set_viewport_size({"width":411,"height":850})
    page.goto(BASE + "/index.html")
    page.locator("#menuToggle").click()
    page.locator("#siteNav a").filter(has_text="Business owners").click()
    expect(page.locator("h1")).to_have_text("When operations get complicated, bring decisions into focus.")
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
    directory_labels = page.locator("#page-directory .directory-link strong").all_text_contents()
    assert len(directory) == len(set(directory)) == len(PAGES), directory
    assert {"/"+p for p in directory} == set(PAGES), directory
    for i, target in enumerate(directory):
        if i:
            page.locator(".journey-next[rel='next']").click()
        assert page.url.split("#")[0].endswith("/"+target), (i,target,page.url)
        expect(page.locator(".journey-location")).to_have_text(f"Page {i+1} of 13 · {directory_labels[i]}")
        if i:
            expect(page.locator(".page-trail [aria-current='page']")).to_have_text(directory_labels[i])
            expect(page.locator(".journey-prev strong")).to_have_text(directory_labels[i-1])
        if i < len(directory)-1:
            expect(page.locator(".journey-next strong")).to_have_text(directory_labels[i+1])
        assert page.locator("#siteNav a").count() == 6
        assert page.locator("#siteNav a").filter(has_text="Business owners").count() == 1
        assert page.locator("#siteNav a").filter(has_text="All pages").count() == 1
        if i:
            assert page.locator(".journey-prev[rel='prev']").count() == 1
            assert page.locator(".page-trail [aria-current='page']").count() == 1
    page.locator(".journey-directory").click()
    expect(page.locator("#page-directory .directory-link")).to_have_count(13)
    for inquiry_path in ["/index.html", "/recruiter.html"]:
        check_inquiry(page, inquiry_path)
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
            assert page.locator("#frameworks .impact-card:visible").count() == 3
        if path == "/pm-lab.html":
            assert page.locator("#ops-records article:visible").count() == 8
            expect(page.locator("#ops-controls")).to_be_hidden()
        if path == PAGES[0]:
            assert page.locator(".reveal").first.evaluate("(el) => getComputedStyle(el).opacity") == "1"
    check_inquiry(page, "/index.html", js_enabled=False)
    context.close()
    browser.close()
    print(browser_type.name, "passed responsive, interaction and no-JS checks")

with sync_playwright() as playwright:
    for engine in os.environ.get("BROWSERS", "chromium,firefox,webkit").split(","):
        check_browser(getattr(playwright, engine))
