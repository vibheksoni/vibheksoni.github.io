"""Render the FreeTheAI request-path diagram for the portfolio.

Usage: python scripts/build_diagram.py

Writes freetheai-request-path.png (wide) and freetheai-request-path-phone.png
(one column) at 2x in the site's colors. The numbers live in the page text only.
"""

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "scripts" / "freetheai-diagram.html"
OUTPUTS = {"wide": "freetheai-request-path.png", "phone": "freetheai-request-path-phone.png"}


def main() -> None:
    html = TEMPLATE.read_text(encoding="utf-8")
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(device_scale_factor=2, viewport={"width": 900, "height": 900})
        for layout, name in OUTPUTS.items():
            body = f'<body data-theme="dark" data-layout="{layout}" style="background:#121314">'
            page.set_content(html.replace("<body>", body), wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.locator("#card").screenshot(path=str(ROOT / name))
        browser.close()


if __name__ == "__main__":
    main()
