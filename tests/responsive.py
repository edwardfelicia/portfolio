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
    page.locator("#siteNav a[href='#approach']").click()
    expect(page.locator("#menuToggle")).to_have_attribute("aria-expanded", "false")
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
    page.locator("#evidence-filter").select_option("public")
    expect(page.locator(".evidence-item:visible")).to_have_count(2)
    page.locator("#evidence-search").fill("zz-no-match")
    expect(page.locator("#evidence-empty")).to_be_visible()
    layout(page, "evidence filter")
    page.goto(BASE + "/authority.html")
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
    expect(page.locator("#analytics-status")).to_contain_text("disabled")
    page.locator("#analytics-enable").click()
    expect(page.locator("#analytics-status")).to_contain_text("enabled")
    page.reload()
    expect(page.locator("#metric-visits")).to_have_text("1")
    page.locator("#analytics-clear").click()
    expect(page.locator("#metric-visits")).to_have_text("0")
    expect(page.locator("#analytics-status")).to_contain_text("disabled")
    layout(page, "platform interactive states")
    page.set_viewport_size({"width": 749, "height": 850})
    layout(page, "platform unfolded")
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
