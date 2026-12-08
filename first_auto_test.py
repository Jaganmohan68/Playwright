import random
from playwright.sync_api import sync_playwright

PRODUCTS = [
    "wireless headphones",
    "mechanical keyboard",
    "smartwatch",
    "running shoes",
    "coffee maker",
    "gaming mouse",
    "backpack",
    "portable ssd",
]

def main():
    product = random.choice(PRODUCTS)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.google.com")

        search_box = page.locator('textarea[name="q"], input[name="q"]').first
        search_box.fill(product)

        with page.expect_navigation(wait_until="domcontentloaded"):
            search_box.press("Enter")

        print("Searched Product:", product)
        print("Page Title:", page.title())

        browser.close()


if __name__ == "__main__":
    main()


