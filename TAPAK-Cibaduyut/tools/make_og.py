# -*- coding: utf-8 -*-
"""Create a 1200x630 social preview from the hero section."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    page.goto("http://127.0.0.1:4174/", wait_until="networkidle")
    page.emulate_media(reduced_motion="reduce")
    page.evaluate("document.querySelectorAll('.reveal').forEach(el => el.classList.add('is-in'))")
    page.evaluate("""() => {
        const brand = document.querySelector('.header-inner .brand').cloneNode(true);
        brand.classList.add('og-brand');
        brand.setAttribute('aria-hidden', 'true');
        document.body.appendChild(brand);
        document.querySelector('.hero .eyebrow').style.visibility = 'hidden';
        const style = document.createElement('style');
        style.textContent = `.og-brand { position: fixed; top: 208px; left: 148px; z-index: 9999; transform: scale(1.35); transform-origin: top left; }`;
        document.head.appendChild(style);
    }""")
    page.wait_for_timeout(600)
    page.screenshot(
        path=str(ROOT / "assets" / "og-cover.png"),
        clip={"x": 120, "y": 190, "width": 1200, "height": 630},
    )
    browser.close()
print("saved assets/og-cover.png")
