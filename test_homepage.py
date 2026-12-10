
from playwright.sync_api import expect


def test_homepage_title(page):

    print("\n===== TEST 1: HOMEPAGE TITLE =====")

    page.goto("https://the-internet.herokuapp.com/")

    print("Page Title:", page.title())

    expect(page).to_have_title("The Internet")

    print("TEST 1 PASSED")


def test_homepage_heading(page):

    print("\n===== TEST 2: HOMEPAGE HEADING =====")

    page.goto("https://the-internet.herokuapp.com/")

    heading = page.get_by_role(
        "heading",
        name="Welcome to the-internet"
    )

    expect(heading).to_be_visible()

    print("TEST 2 PASSED")

