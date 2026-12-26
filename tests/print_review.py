"""Render the public capability statement to actual PDFs for inspection; no network submission."""
from pathlib import Path
import os
from pypdf import PdfReader
from playwright.sync_api import sync_playwright, expect
BASE = os.environ.get("PORTFOLIO_BASE","http://127.0.0.1:8000")
VERSION = Path("VERSION").read_text().strip()
OUT = Path("print-review")
OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    for size in ["A4","Letter"]:
        for theme in ["dark","light"]:
            context = browser.new_context(color_scheme=theme,viewport={"width":411,"height":850})
            page = context.new_page()
            page.route("https://fonts.googleapis.com/**",lambda route:route.abort())
            page.route("https://fonts.gstatic.com/**",lambda route:route.abort())
            page.goto(BASE+"/platform.html",wait_until="load")
            page.evaluate("window.print = () => {window.printInvoked = true;}")
            page.locator("#capability-print").click()
            assert page.evaluate("window.printInvoked === true")
            page.emulate_media(media="print")
            expect(page.locator("#capability")).to_be_visible()
            expect(page.locator("#privacy")).to_be_hidden()
            expect(page.locator("#operations-preview")).to_be_hidden()
            path = OUT / f"capability-{size}-{theme}.pdf"
            page.pdf(path=str(path),format=size,print_background=False)
            pdf = PdfReader(path)
            assert len(pdf.pages)==1, (size,theme,len(pdf.pages))
            text = " ".join(pdf.pages[0].extract_text().split())
            for phrase in ["Edward John Felicia","Executive capability statement","ACPC project rescue","Ozarke launch system","Custom order pipeline","edwardfelicia.github.io/portfolio/",f"Portfolio v{VERSION}"]:
                assert phrase in text,(size,theme,phrase,text)
            assert "Search portfolio topics" not in text and "optional local counters" not in text
            uris = [a.get_object().get("/A",{}).get("/URI","") for a in pdf.pages[0].get("/Annots",[])]
            for suffix in ["acpc-pimms-rescue.html","ozarke-launch-system.html","custom-order-pipeline.html"]:
                assert any(str(u).endswith(suffix) for u in uris),(suffix,uris)
            context.close()
    browser.close()
print("PASS: four actual one-page capability PDF outputs, text and three proof hyperlinks")
