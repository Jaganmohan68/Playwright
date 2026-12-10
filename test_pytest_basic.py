
from playwright.sync_api import sync_playwright, expect


def test_homepage_title():

    print("\n===== TEST 1: HOMEPAGE TITLE =====")

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )
        
        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/")

        print("Page Title:", page.title())

        expect(page).to_have_title("The Internet")

        print("TEST 1 PASSED")

        page.wait_for_timeout(3000)

        browser.close()


def test_homepage_heading():

    print("\n===== TEST 2: HOMEPAGE HEADING =====")

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )

        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/")

        heading = page.get_by_role(
            "heading",
            name="Welcome to the-internet"
        )

        expect(heading).to_be_visible()

        print("TEST 2 PASSED")

        page.wait_for_timeout(3000)

        browser.close()


def test_ab_testing_link():

    print("\n===== TEST 3: A/B TESTING LINK =====")

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )

        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/")

        link = page.get_by_role(
            "link",
            name="Advanced Iframes"
        )

        expect(link).to_be_visible()

        link.click()

        expect(page).to_have_url(
            "https://the-internet.herokuapp.com/iframes_advanced"
        )

        print("TEST 3 PASSED")

        page.wait_for_timeout(3000)

        browser.close()
