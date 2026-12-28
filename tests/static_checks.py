"""Check public HTML assets, fragments, metadata and local size budgets."""
from html.parser import HTMLParser
import re
import struct
from pathlib import Path
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://edwardfelicia.github.io/portfolio/"
PAGES = sorted(p for p in ROOT.rglob("*.html") if not any(x.startswith(".") for x in p.relative_to(ROOT).parts))
ERRORS = []

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.refs = []
        self.canonical = None
        self.h1 = self.h2 = self.main = 0
        self.title = self.desc = self.viewport = False
        self.errors = []
    def handle_starttag(self, tag, attrs):
        # HTMLParser preserves duplicate attributes here, but dict(attrs) drops them.
        names = [name for name, _ in attrs]
        duplicates = sorted({name for name in names if names.count(name) > 1})
        if duplicates:
            self.errors.append("duplicate HTML attributes on <" + tag + ">: " + ", ".join(duplicates))
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids: self.errors.append("duplicate id " + a["id"])
            self.ids.add(a["id"])
        if tag == "h1": self.h1 += 1
        if tag == "h2": self.h2 += 1
        if tag == "main": self.main += 1
        if tag == "title": self.title = True
        if tag == "meta" and a.get("name") == "description": self.desc = bool(a.get("content"))
        if tag == "meta" and a.get("name") == "viewport": self.viewport = bool(a.get("content"))
        if tag == "link" and a.get("rel") == "canonical": self.canonical = a.get("href")
        if tag == "img" and "alt" not in a: self.errors.append("image missing alt: " + str(a.get("src")))
        for key in ("href", "src"):
            if a.get(key): self.refs.append(a[key])
    handle_startendtag = handle_starttag

docs = {}
for p in PAGES:
    doc = Page()
    doc.feed(p.read_text(encoding="utf-8"))
    docs[p.resolve()] = doc
    rel = p.relative_to(ROOT).as_posix()
    expected = BASE if rel == "index.html" else BASE + rel
    if doc.canonical != expected: ERRORS.append((rel, "canonical", doc.canonical, expected))
    if not (doc.main == doc.h1 == 1 and doc.h2 >= 1 and doc.title and doc.desc and doc.viewport):
        ERRORS.append((rel, "missing main/heading/metadata"))
    ERRORS.extend((rel, e) for e in doc.errors)
    source = p.read_text(encoding="utf-8")
    meta = dict(re.findall(r'<meta property="(og:[^"]+)" content="([^"]*)">', source))
    if meta.get("og:url") != expected or not meta.get("og:image:alt"):
        ERRORS.append((rel,"invalid OG canonical or missing image alt"))
    image_url = meta.get("og:image","")
    if not image_url.startswith(BASE):
        ERRORS.append((rel,"invalid OG image URL",image_url))
    else:
        image_path = ROOT / image_url[len(BASE):]
        if not image_path.is_file():
            ERRORS.append((rel,"missing OG image",image_url))
        else:
            data = image_path.read_bytes()
            if data[:8] != b"\x89PNG\r\n\x1a\n":
                ERRORS.append((rel,"non-PNG OG image"))
            else:
                w,h = struct.unpack(">II",data[16:24])
                if (str(w),str(h)) != (meta.get("og:image:width"),meta.get("og:image:height")):
                    ERRORS.append((rel,"OG size mismatch",w,h))
    if p.stat().st_size > 96 * 1024: ERRORS.append((rel, "HTML exceeds 96 KiB budget"))

references = 0
for p, doc in docs.items():
    assets = set()
    for ref in doc.refs:
        u = urlsplit(ref)
        if u.scheme or u.netloc: continue
        references += 1
        if u.path.startswith("/"):
            ERRORS.append((str(p.relative_to(ROOT)), "avoid absolute path on project Pages", ref))
            continue
        target = (p.parent / unquote(u.path)).resolve() if u.path else p
        if target.is_dir(): target = target / "index.html"
        if not target.is_relative_to(ROOT) or not target.is_file():
            ERRORS.append((str(p.relative_to(ROOT)), "missing local resource", ref))
            continue
        if u.fragment and target in docs and unquote(u.fragment) not in docs[target].ids:
            ERRORS.append((str(p.relative_to(ROOT)), "missing anchor", ref))
        if target.suffix.lower() in (".css", ".js", ".jpg", ".jpeg", ".png", ".svg", ".webp"):
            assets.add(target)
    size = p.stat().st_size + sum(a.stat().st_size for a in assets)
    if size > 1024 * 1024: ERRORS.append((str(p.relative_to(ROOT)), "local initial asset budget exceeded", size))

ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
actual = [e.text for e in ET.parse(ROOT / "sitemap.xml").findall(".//s:loc", ns)]
expected = {doc.canonical for doc in docs.values()}
if len(actual) != len(set(actual)) or set(actual) != expected:
    ERRORS.append(("sitemap", "coverage mismatch", sorted(expected-set(actual)), sorted(set(actual)-expected)))
if (ROOT / "site.css").stat().st_size > 64 * 1024: ERRORS.append(("site.css", "64 KiB budget"))
for p in ROOT.glob("*.js"):
    if p.stat().st_size > 40 * 1024: ERRORS.append((p.name, "40 KiB per-script budget"))
version = (ROOT / "VERSION").read_text().strip()
assert f"Portfolio v{version}" in (ROOT / "index.html").read_text(encoding="utf-8")
assert f"Portfolio v{version}" in (ROOT / "release-notes.html").read_text(encoding="utf-8")
assert f"Edward John Felicia · Portfolio v{version}</div></footer>" in (ROOT / "release-notes.html").read_text(encoding="utf-8")
assert 'role="group" aria-label="Career progression highlights"' in (ROOT / "index.html").read_text(encoding="utf-8")
assert 'role="group" aria-label="Workstream status distribution"' in (ROOT / "pm-lab.html").read_text(encoding="utf-8")
# Content hygiene: narrow regression checks for reviewed source language.
home = (ROOT / "index.html").read_text(encoding="utf-8")
recruiter = (ROOT / "recruiter.html").read_text(encoding="utf-8")
acpc = (ROOT / "case-studies/acpc-pimms-rescue.html").read_text(encoding="utf-8")
steward = (ROOT / "case-studies/steward-product-delivery.html").read_text(encoding="utf-8")
method = (ROOT / "delivery-system.html").read_text(encoding="utf-8")
assert home.index('<section id="casestudy"') < home.index('<section id="help"') < home.index('<section id="highlights"') < home.index('<section id="work"') < home.index('<section id="built"')
assert 'Steward product delivery (personal)' in home
assert 'class="case-brief"' in acpc
assert f'Portfolio v{version}' in (ROOT / "platform.html").read_text(encoding="utf-8")
assert "Licensed Mechanical Engineer" not in home
assert "350% ROI" not in home
assert "In progress / planned (not earned)" not in home
assert "7+ years" not in home and "7+ years" not in recruiter
assert "Full Scrum:" not in acpc
assert "People use it every day" not in steward
assert "version 1.3.0" not in steward
assert "Lead PM and Scrum Master" not in acpc
assert "ClickUp Novice Certificate" in home
custom = (ROOT / "case-studies/custom-order-pipeline.html").read_text(encoding="utf-8")
assert "substantially shortened" not in custom
assert "much sooner" not in custom
assert home.count('class="evidence-link help-proof"') == 4
assert home.count('class="entry career-summary"') == 8
assert recruiter.count('class="evidence-link role-proof"') == 5
assert "Founder and General Manager" in home and "Production Supervisor" in home
for path in (ROOT / "case-studies").glob("*.html"):
    case = path.read_text(encoding="utf-8")
    assert 'href="../recruiter.html"' in case
    assert 'href="../index.html#contact"' in case
for page_html in [home, recruiter]:
    assert 'href="mailto:edwardjohnfelicia@gmail.com"' in page_html
    assert 'https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=edwardjohnfelicia%40gmail.com' in page_html
    assert 'data-copy-email="edwardjohnfelicia@gmail.com"' in page_html
for page_html in [home, recruiter]:
    assert page_html.count('action="https://formspree.io/f/xzegygkk" method="POST"') == 1
    for field in ["name","email","company","inquiry_type","linkedin","message","_gotcha"]:
        assert f'name="{field}"' in page_html
    assert 'name="email" type="email"' in page_html and 'name="linkedin" type="url"' in page_html
    assert 'name="_gotcha" class="inquiry-honeypot"' in page_html
    assert 'Formspree privacy policy' in page_html
assert 'https://verify.skilljar.com/c/jqcvxneruhhi' in home
assert '28 September 2024' in home and '28 September 2024' in recruiter
assert "registration valid through 2029" in home and "registration valid through 2029" in recruiter
assert 'href="credentials/pmi-basics-of-scrum.webp"' in home and 'href="credentials/pmi-basics-of-scrum.webp"' in recruiter
cert = (ROOT / "credentials/pmi-basics-of-scrum.webp").read_bytes()
assert cert[:4] == b"RIFF" and cert[8:12] == b"WEBP" and len(cert) == 22326
for path in PAGES:
    assert '>Business owners</a>' in path.read_text(encoding="utf-8"), path
resume = (ROOT / "Edward_Felicia_Resume.pdf").read_bytes()
assert resume.startswith(b"%PDF-")
assert len(re.findall(rb"/Subtype\s*/Link\b", resume)) == 14
for url in [b"mailto:edwardjohnfelicia@gmail.com", b"https://www.linkedin.com/in/edward-felicia", b"https://edwardfelicia.github.io/portfolio/",
    b"https://www.linkedin.com/learning/certificates/e7ed7ed694c291868dca1e35ad1173f1a7624fd5a515f5b5f791c393607edc1c",
    b"https://www.linkedin.com/learning/certificates/ca208e9d2611e527c1d3432ea64b40fa6312d06de795ddf9198528ec9e83644c",
    b"https://www.credly.com/badges/9c57744e-c4bd-4206-accf-2ef4157ff8ab", b"https://www.credly.com/badges/f054a2f6-9955-48cc-a81d-baaef7a26086",
    b"https://edwardfelicia.github.io/portfolio/credentials/pmi-basics-of-scrum.webp", b"https://verify.skilljar.com/c/jqcvxneruhhi", b"https://www.linkedin.com/learning/certificates/e0e9d47057a013c6b596d27415c565de54c842e049de8874d31d07aa8787c99d"]:
    assert url in resume, url
assert 'href="pm-lab.html"' in method
assert "templates/" not in method
assert 'href="pm-lab.html"' in home
# V4 release contract (does not assert independent owner / physical-device acceptance).
assert version.startswith("4."), "V4 design requires a major-version release stamp"
assert "Delivery Dossier" in (ROOT / "release-notes.html").read_text(encoding="utf-8")
assert "When delivery gets complicated" in home
meta_desc = re.search(r'<meta name="description" content="([^"]+)">', home)
og_desc = re.search(r'<meta property="og:description" content="([^"]+)">', home)
assert meta_desc and og_desc and meta_desc.group(1) == og_desc.group(1), "Home search/social descriptions drifted"
assert '<body class="portfolio-home v4-home">' in home
assert "Portfolio v4.0.4" in home
assert "one-month" in home.lower() or "one-month" in acpc.lower()
assert (ROOT / "v4.css").is_file()
for path in PAGES:
    html = path.read_text(encoding="utf-8")
    is_case = "case-studies" in path.parts
    css_ref = '../v4.css' if is_case else 'v4.css'
    if f'<link rel="stylesheet" href="{css_ref}">' not in html:
        ERRORS.append((str(path.relative_to(ROOT)), "V4 shared stylesheet missing"))
    if 'v4-home' not in html and 'v4-recruiter' not in html and 'v4-platform' not in html and 'v4-case' not in html and 'v4-support' not in html:
        ERRORS.append((str(path.relative_to(ROOT)), "V4 semantic page class missing"))
assert 'fictional' in (ROOT / "pm-lab.html").read_text(encoding="utf-8").lower()
assert 'href="../recruiter.html"' in (ROOT / "case-studies/steward-product-delivery.html").read_text(encoding="utf-8")

for error in ERRORS: print("FAIL", error)
assert not ERRORS, f"{len(ERRORS)} static check failures"
print(f"PASS: {len(docs)} HTML pages, {references} local references, sitemap and resource budgets")
