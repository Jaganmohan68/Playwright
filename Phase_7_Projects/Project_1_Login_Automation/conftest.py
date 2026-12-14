
import re
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

from config import BROWSER, HEADLESS, SCREENSHOT_ON_FAILURE, SLOW_MO, TIMEOUT
from logger_config import get_logger


logger = get_logger(__name__)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Expose each test phase result to fixtures for failure artifacts."""
    outcome = yield
    setattr(item, f"rep_{call.when}", outcome.get_result())


@pytest.fixture(scope="function")
def browser():

    with sync_playwright() as playwright:

        # Select browser
        browser_type = getattr(playwright, BROWSER)

        # Launch browser
        browser = browser_type.launch(
            headless=HEADLESS,
            slow_mo=SLOW_MO,
        )
        logger.info("Launched %s browser (headless=%s)", BROWSER, HEADLESS)

        yield browser

        # Close browser
        browser.close()
        logger.info("Closed browser")


@pytest.fixture(scope="function")
def context(browser):

    # Create browser context
    context = browser.new_context()

    yield context

    # Close browser context
    context.close()


@pytest.fixture(scope="function")
def page(context, request):

    # Create new browser page
    page = context.new_page()

    # Set default timeout
    page.set_default_timeout(TIMEOUT)

    logger.info("Started test: %s", request.node.nodeid)

    yield page

    report = getattr(request.node, "rep_call", None)
    if SCREENSHOT_ON_FAILURE and report and report.failed:
        screenshot_dir = Path(__file__).resolve().parent / "reports" / "screenshots"
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", request.node.nodeid)
        screenshot_path = screenshot_dir / f"{safe_name}.png"
        page.screenshot(path=str(screenshot_path), full_page=True)
        logger.error("Test failed; screenshot saved to %s", screenshot_path)
    elif report and report.passed:
        logger.info("Test passed: %s", request.node.nodeid)

    # Close page
    page.close()
