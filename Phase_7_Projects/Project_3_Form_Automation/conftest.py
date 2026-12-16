
import os
import re
import pytest
from playwright.sync_api import sync_playwright

from config import BROWSER, HEADLESS, TIMEOUT
from logger_config import logger


@pytest.fixture
def page(request):

    os.makedirs("screenshots", exist_ok=True)

    with sync_playwright() as playwright:

        browser_type = getattr(playwright, BROWSER)

        browser = browser_type.launch(headless=HEADLESS)

        context = browser.new_context()

        browser_page = context.new_page()

        browser_page.set_default_timeout(TIMEOUT)

        logger.info("Browser launched")

        yield browser_page

        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:

            screenshot_name = re.sub(
                r"[^a-zA-Z0-9_-]",
                "_",
                request.node.name
            ) + ".png"

            screenshot_path = os.path.join(
                "screenshots",
                screenshot_name
            )

            browser_page.screenshot(
                path=screenshot_path,
                full_page=True
            )

            logger.error("Failure screenshot saved: %s", screenshot_path)

        context.close()
        browser.close()

        logger.info("Browser closed")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, "rep_" + report.when, report)
