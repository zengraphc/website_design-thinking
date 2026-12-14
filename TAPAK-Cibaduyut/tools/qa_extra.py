# -*- coding: utf-8 -*-
"""Extra checks: promo expiry, mobile menu scroll lock, price output."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
URL = "http://127.0.0.1:4174/"
errors = []

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)

    # Expired promo: pretend it is 1 Jan 2027.
    ctx = browser.new_context(viewport={"width": 1440, "height": 1000})
    page = ctx.new_page()
    page.on("pageerror", lambda exc: errors.append(f"expired pageerror: {exc}"))
    page.clock.install(time="2027-01-01T00:00:00+07:00")
    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(500)
    print("expired tag hidden:", page.locator(".hanging-tag").is_hidden())
    print("expired promo class:", page.locator("#promo-featured").get_attribute("class"))
    print("expired countdown:", page.locator("#countdown-note").inner_text())
    print("expired first price:", page.locator(".product-card .card-price .now").first.inner_text())
    print("expired promo cards:", page.locator('[data-filter="promo"] span').first.inner_text())
    page.screenshot(path=str(ROOT / "shot-expired.png"))
    ctx.close()

    # Current promo prices.
    ctx = browser.new_context(viewport={"width": 1440, "height": 1000})
    page = ctx.new_page()
    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(300)
    print("current countdown note:", page.locator("#countdown-note").inner_text())
    print("current first price:", page.locator(".product-card .card-price .now").first.inner_text())
    print("current promo cards:", page.locator('[data-filter="promo"] span').first.inner_text())
    ctx.close()

    # Mobile menu scroll lock + height.
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    page.goto(URL, wait_until="networkidle")
    page.locator(".nav-toggle").click()
    page.wait_for_timeout(350)
    print("menu body overflow:", page.evaluate("getComputedStyle(document.body).overflow"))
    print("menu height:", page.locator(".site-nav").evaluate("el => Math.round(el.getBoundingClientRect().height)"))
    page.locator('.site-nav a[href="#kontak"]').click()
    page.wait_for_timeout(500)
    print("menu closed:", page.locator(".site-header").evaluate("el => !el.classList.contains('is-open')"))
    print("body overflow after close:", page.evaluate("getComputedStyle(document.body).overflow"))
    ctx.close()

    browser.close()

print("ERRORS:", errors if errors else "none")
