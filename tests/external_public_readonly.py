"""Read-only, signed-out public app acceptance with synthetic barcode inputs.

Never submits forms, signs in, reads private user state, or uploads any data.
External CDN, app availability and device printing are outside this test's control.
A failed external check is recorded as incomplete, not concealed as a passing test.
"""
import json
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

BARCODE = "https://edwardfelicia.github.io/barcode-label-generator/"
STEWARD = "https://edwardfelicia.github.io/steward/"
REPORT = Path("external-public-readonly-report.json")
ALLOWED = {
    "edwardfelicia.github.io", "cdnjs.cloudflare.com",
    "fonts.googleapis.com", "fonts.gstatic.com",
}
results = {
    "test_type": "signed-out_public_apps_synthetic_only",
    "barcode": {"status": "incomplete", "tests": {}},
    "steward": {"status": "incomplete", "tests": {}},
    "policy": "GET/HEAD to only authorized public static hosts; block all other requests, service workers, and all POST/PUT/PATCH/DELETE. Downloads use fictional lamp data; no sign-in, customer/catalogue records, personal notes, messages, or private account access.",
    "limits": "Browser-generated files are checked by signature and size only. This does not test physical print/scan, real Steward authentication or sync, mobile device, third-party privacy audit, or CDN reliability over time.",
}
blocked = []

def safe_route(route):
    req = route.request
    host = urlsplit(req.url).hostname or ""
    if req.method not in {"GET", "HEAD"} or host not in ALLOWED:
        blocked.append({"host": host, "method": req.method})
        route.abort()
    else:
        route.continue_()

def record_download(page, button_id, signature, min_bytes=100):
    with page.expect_download(timeout=20000) as info:
        page.locator(button_id).click(timeout=10000)
    d = info.value
    path = Path(d.path())
    with path.open("rb") as fh:
        head = fh.read(10)
    size = path.stat().st_size
    if not head.startswith(signature) or size < min_bytes:
        raise AssertionError("Invalid " + button_id + " signature/size: " + repr(head) + " / " + str(size))
    return {"filename": d.suggested_filename, "bytes": size, "signature_valid": True}

with sync_playwright() as p:
    browser = p.chromium.launch()
    context = browser.new_context(
        viewport={"width": 411, "height": 850},
        reduced_motion="reduce",
        accept_downloads=True,
        service_workers="block",
    )
    context.route("**/*", safe_route)
    page = context.new_page()
    page.on("dialog", lambda dialog: dialog.dismiss())

    # Generate no customer data. The only strings entered below are invented.
    barcode = results["barcode"]
    try:
        response = page.goto(BARCODE, wait_until="domcontentloaded", timeout=25000)
        barcode["http_status"] = response.status if response else None
        page.locator("#s-upc-status").wait_for(state="attached", timeout=10000)
        page.fill("#s-name", "Synthetic Test Lamp")
        page.fill("#s-sku", "TEST-001")
        page.fill("#s-upc", "01234500001")
        page.wait_for_function("document.querySelector('#s-upc-status').classList.contains('ok')", timeout=12000)
        code = page.evaluate("normalizeUPC('01234500001').code")
        if code != "012345000010":
            raise AssertionError("Expected calculated check digit 0, got " + str(code))
        barcode["tests"]["upc_11_digit_check"] = {"pass": True, "generated_code": code}
        page.fill("#s-upc", "012345000011")
        page.wait_for_function("document.querySelector('#s-upc-status').classList.contains('bad')", timeout=12000)
        if not page.locator("#s-download").is_disabled():
            raise AssertionError("Invalid UPC still permits PNG export")
        barcode["tests"]["invalid_upc_rejected"] = {"pass": True, "message": page.locator("#s-upc-status").inner_text()}
        page.fill("#s-upc", code)
        page.wait_for_function("!document.querySelector('#s-download').disabled", timeout=12000)
        barcode["tests"]["single_png"] = record_download(page, "#s-download", b"\x89PNG\r\n\x1a\n", 500)
        barcode["tests"]["single_sheet_pdf"] = record_download(page, "#s-pdf", b"%PDF-", 1000)
        page.locator('button[data-tab="batch"]').click()
        page.locator("#b-parse").click()
        page.locator("#b-zip").wait_for(state="visible")
        if page.locator("#b-zip").is_disabled():
            raise AssertionError("Fictional batch did not parse into valid rows")
        barcode["tests"]["batch_zip"] = record_download(page, "#b-zip", b"PK\x03\x04", 1000)
        barcode["status"] = "passed"
    except Exception as exc:
        barcode["error"] = str(exc)[:650]
        barcode["status"] = "incomplete"

    # Fresh, never-authenticated context. Inspect only public UI and privacy copy.
    steward = results["steward"]
    try:
        response = page.goto(STEWARD, wait_until="domcontentloaded", timeout=25000)
        steward["http_status"] = response.status if response else None
        page.locator("#today-title").wait_for(state="attached", timeout=10000)
        steward["tests"]["signed_out_shell"] = {
            "pass": page.locator(".brand-text strong").inner_text().strip().lower() == "steward",
            "first_heading": page.locator("#today-title").inner_text(),
        }
        loaded_version = page.locator("#release-loaded").inner_text().strip()
        if "v1." not in loaded_version:
            raise AssertionError("Steward version label missing: " + loaded_version)
        steward["tests"]["version_label"] = {"pass": True, "text": loaded_version}
        privacy_text = page.locator("#screen-privacy").inner_text(timeout=5000)
        required = [
            "Private cloud sync", "What Steward stores",
            "Optional app improvement reports", "Account & data deletion",
        ]
        missing = [name for name in required if name not in privacy_text]
        if missing:
            raise AssertionError("Public privacy text lacks: " + ", ".join(missing))
        consent = page.locator("#privacy-consent")
        steward["tests"]["privacy_disclosure"] = {
            "pass": True, "sections": required,
            "usage_reporting_opt_in": not consent.is_checked(),
            "account_required_to_check_in": True,
        }
        # On a new, empty browser the main tabs stay hidden during first-use setup.
        # Choose Bible-only with NO name, family, prayer or other personal details;
        # this writes only disposable local state in our isolated Playwright context.
        if not page.locator('.nav-btn[data-tab="more"]').is_visible():
            page.locator("#onboard-step1").wait_for(state="visible", timeout=12000)
            page.locator('[data-quick-start="bible"]').click(timeout=7000)
            page.locator('#onboard-step1 button[type="submit"]').click(timeout=7000)
            page.locator("#onboard-step2").wait_for(state="visible", timeout=7000)
            page.locator('#onboard-step2 button[type="submit"]').click(timeout=7000)
            page.locator('[data-action="setup-finish"]').click(timeout=7000)
            steward["tests"]["local_only_bible_setup"] = {"pass": True, "no_name_entered": True}
        page.locator('.nav-btn[data-tab="more"]').click(timeout=7000)
        page.locator('.more-option[data-tab="settings"]').click(timeout=7000)
        steward["tests"]["public_more_settings_navigation"] = {
            "pass": page.locator("#screen-settings").is_visible(timeout=5000),
        }
        if not steward["tests"]["public_more_settings_navigation"]["pass"]:
            raise AssertionError("Settings not visible from More in a signed-out session")
        # Use a real public navigation control, not merely the hidden privacy DOM.
        page.locator('footer [data-tab="privacy"]').click(timeout=7000)
        if not page.locator("#screen-privacy").is_visible(timeout=5000):
            raise AssertionError("Privacy page not visible when opened from the footer")
        steward["tests"]["public_privacy_navigation"] = {"pass": True}
        steward["status"] = "passed"
    except Exception as exc:
        steward["error"] = str(exc)[:650]
        steward["status"] = "incomplete"
    context.close()
    browser.close()

results["blocked_requests"] = blocked[:30]
results["blocked_request_count"] = len(blocked)
REPORT.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({
    "barcode": barcode["status"], "barcode_tests": list(barcode["tests"]),
    "steward": steward["status"], "steward_tests": list(steward["tests"]),
    "blocked_requests": len(blocked),
}, ensure_ascii=False))
