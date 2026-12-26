"""Capture representative viewport and section screenshots for human visual review."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

BASE = os.environ.get("PORTFOLIO_BASE", "http://127.0.0.1:8000")
OUT = Path("visual-review")
OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    for theme in ["dark", "light"]:
        ctx = browser.new_context(color_scheme=theme, reduced_motion="reduce")
        page = ctx.new_page()
        page.route("https://fonts.googleapis.com/**", lambda route: route.abort())
        page.route("https://fonts.gstatic.com/**", lambda route: route.abort())
        for width,height in [(320,800),(411,850),(749,850),(850,411),(1440,1000)]:
            page.set_viewport_size({"width":width,"height":height})
            for slug, path in [("home","/index.html"),("recruiter","/recruiter.html")]:
                page.goto(BASE+path, wait_until="load")
                expect(page.locator("html")).to_have_attribute("data-theme",theme)
                page.screenshot(path=str(OUT/f"{theme}-{width}x{height}-{slug}.png"),animations="disabled")
            page.locator("#contact-form").screenshot(path=str(OUT/f"{theme}-{width}x{height}-recruiter-form.png"),animations="disabled")
            page.goto(BASE+"/index.html",wait_until="load")
            for slug,selector in [("cases","#casestudy"),("contact","#contact"),("directory","#explore")]:
                page.locator(selector).screenshot(path=str(OUT/f"{theme}-{width}x{height}-{slug}.png"),animations="disabled")
            page.goto(BASE+"/platform.html?role=supply#relevant-work",wait_until="load")
            expect(page.locator("#role-filter")).to_have_value("supply")
            page.locator("#relevant-work").screenshot(path=str(OUT/f"{theme}-{width}x{height}-role.png"),animations="disabled")
            page.locator("#capability").screenshot(path=str(OUT/f"{theme}-{width}x{height}-capability.png"),animations="disabled")
            page.goto(BASE+"/case-studies/acpc-pimms-rescue.html",wait_until="load")
            page.locator(".case-brief").screenshot(path=str(OUT/f"{theme}-{width}x{height}-case-brief.png"),animations="disabled")
            page.goto(BASE+"/pm-lab.html",wait_until="load")
            page.locator("#ops-scenario").select_option("quality")
            page.locator("#ops-period").select_option("follow")
            page.locator("#ops-choice").select_option("1")
            page.locator("#lab").screenshot(path=str(OUT/f"{theme}-{width}x{height}-operations.png"),animations="disabled")
        ctx.close()
        # Full-page captures, unstick the navigation only in the audit images.
        full = browser.new_context(color_scheme=theme,reduced_motion="reduce")
        view = full.new_page()
        view.route("https://fonts.googleapis.com/**", lambda route: route.abort())
        view.route("https://fonts.gstatic.com/**", lambda route: route.abort())
        paths = sorted(Path.cwd().rglob("*.html"))
        for width,height in [(411,850),(1440,1000)]:
            view.set_viewport_size({"width":width,"height":height})
            for file in paths:
                rel = file.relative_to(Path.cwd()).as_posix()
                if any(part.startswith(".") for part in file.relative_to(Path.cwd()).parts):
                    continue
                view.goto(BASE+"/"+rel,wait_until="load")
                view.evaluate("async () => { for(const i of document.images) i.loading='eager'; await Promise.all(Array.from(document.images, i=>i.decode().catch(()=>{}))); }")
                assert view.locator("img").evaluate_all("els=>els.every(i=>i.complete&&i.naturalWidth>0)"),rel
                view.add_style_tag(content=".statusbar{position:relative!important;top:auto!important;}")
                view.screenshot(path=str(OUT/f"full-{theme}-{width}x{height}-{file.stem}.png"),full_page=True,animations="disabled")
        full.close()
    browser.close()
print("Captured",len(list(OUT.glob("*.png"))),"visual review screenshots; human review and physical-device testing remain separate.")
