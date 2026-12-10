
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser():
    print("\n===== BROWSER SETUP =====")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )

        print("Browser launched successfully")

        yield browser

        print("\n===== BROWSER TEARDOWN =====")
        browser.close()
        print("Browser closed successfully")


@pytest.fixture(scope="function")
def context(browser):
    print("\n===== CONTEXT SETUP =====")

    context = browser.new_context()

    print("Browser context created")

    yield context

    print("\n===== CONTEXT TEARDOWN =====")
    context.close()
    print("Browser context closed")


@pytest.fixture(scope="function")
def page(context):
    print("\n===== PAGE SETUP =====")

    page = context.new_page()

    print("New page created")

    yield page

    print("\n===== PAGE TEARDOWN =====")
    page.close()
    print("Page closed")
