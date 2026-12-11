"""Exercise static research showcase on desktop and mobile using Chromium."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]

def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{server.server_port}/site/"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for width, height in [(1440, 900), (390, 844)]:
                page = browser.new_page(viewport={"width": width, "height": height})
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.on("response", lambda response: errors.append(str(response.status) + " " + response.url) if response.status >= 400 else None)
                page.goto(url, wait_until="load")
                assert page.locator("h1").count() == 1
                assert page.locator(".bar-row").count() == 9
                for metric in ["balanced", "f1", "auc", "accuracy"]:
                    page.locator("#metric").select_option(metric)
                    assert page.locator(".bar-row").count() == 9
                    assert page.locator(".bar-row .value").first.inner_text()
                page.locator("summary").click()
                assert page.locator("tbody tr").count() == 9
                assert page.locator(".notebook").count() == 6
                assert page.locator("#limits").count() == 1
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
                assert not errors, errors
                print(f"PASS Chromium {width}x{height}")
                page.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()

if __name__ == "__main__":
    main()
