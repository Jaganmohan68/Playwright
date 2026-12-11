
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser():
    print("\n===== POM BROWSER SETUP =====")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )

        print("POM Browser launched")

        yield browser

        print("\n===== POM BROWSER TEARDOWN =====")
        browser.close()
        print("POM Browser closed")


@pytest.fixture(scope="function")
def context(browser):
    print("\n===== POM CONTEXT SETUP =====")

    context = browser.new_context()

    yield context

    print("\n===== POM CONTEXT TEARDOWN =====")
    context.close()


@pytest.fixture(scope="function")
def page(context):
    print("\n===== POM PAGE SETUP =====")

    page = context.new_page()

    yield page

    print("\n===== POM PAGE TEARDOWN =====")
    page.close()
