# -*- coding: utf-8 -*-
"""QA screenshots + smoke checks for TAPAK Cibaduyut. Run from project root."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
URL = "http://127.0.0.1:4174/"
errors = []


def prep(page):
    page.emulate_media(reduced_motion="reduce")
    page.evaluate("document.querySelectorAll('.reveal').forEach(el => el.classList.add('is-in'))")
    page.wait_for_timeout(400)


def shot_section(page, name, selector):
    page.evaluate("""sel => {
        const el = document.querySelector(sel);
        const y = el.getBoundingClientRect().top + window.scrollY - 88;
        window.scrollTo({ top: y, behavior: 'instant' });
    }""", selector)
    page.wait_for_timeout(350)
    page.screenshot(path=str(ROOT / f"shot-{name}.png"))


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    desktop = browser.new_context(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    page = desktop.new_page()
    page.on("pageerror", lambda exc: errors.append(f"pageerror: {exc}"))
    page.on("console", lambda msg: errors.append(f"console.{msg.type}: {msg.text}") if msg.type == "error" else None)
    page.goto(URL, wait_until="networkidle")
    prep(page)
    page.screenshot(path=str(ROOT / "shot-hero.png"))
    shot_section(page, "koleksi", "#koleksi")
    shot_section(page, "label", "#label")
    shot_section(page, "promo", "#promo")
    shot_section(page, "toko", "#toko")
    shot_section(page, "kontak", "#kontak")

    # modal
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.locator(".product-card .card-media").first.click()
    page.wait_for_timeout(500)
    page.screenshot(path=str(ROOT / "shot-modal.png"))
    print("modal title:", page.locator("#modal-title").inner_text())
    print("modal wa:", page.locator("#modal-wa").get_attribute("href")[:90])
    page.locator(".size-btn:not([disabled])").first.click()
    print("modal wa with size:", page.locator("#modal-wa").get_attribute("href")[:120])
    page.keyboard.press("Escape")

    # filters + search
    page.locator('[data-filter="wanita"]').click()
    print("wanita cards:", page.locator(".product-card").count())
    page.locator('[data-filter="all"]').click()
    page.locator("#product-search").fill("loafer")
    page.wait_for_timeout(250)
    print("search loafer cards:", page.locator(".product-card").count())
    print("result count:", page.locator("#result-count").inner_text())
    page.locator("#product-search").fill("zzz")
    page.wait_for_timeout(250)
    print("empty state visible:", page.locator("#catalog-empty").is_visible())
    page.locator("#reset-filters").click()
    page.wait_for_timeout(200)
    print("cards after reset:", page.locator(".product-card").count())

    # full page
    prep(page)
    page.screenshot(path=str(ROOT / "shot-full.png"), full_page=True)

    # mobile
    mobile = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1, is_mobile=True, has_touch=True)
    m = mobile.new_page()
    m.on("pageerror", lambda exc: errors.append(f"mobile pageerror: {exc}"))
    m.goto(URL, wait_until="networkidle")
    prep(m)
    m.screenshot(path=str(ROOT / "shot-mobile-hero.png"))
    print("mobile overflow:", m.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth"))
    m.locator(".nav-toggle").click()
    m.wait_for_timeout(300)
    m.screenshot(path=str(ROOT / "shot-mobile-menu.png"))
    m.locator(".nav-toggle").click()
    shot_section(m, "mobile-koleksi", "#koleksi")
    shot_section(m, "mobile-label", "#label")
    shot_section(m, "mobile-promo", "#promo")
    shot_section(m, "mobile-toko", "#toko")
    m.locator(".product-card .card-media").first.click()
    m.wait_for_timeout(500)
    m.screenshot(path=str(ROOT / "shot-mobile-modal.png"))

    desktop.close()
    mobile.close()
    browser.close()

print("ERRORS:", errors if errors else "none")
