
from playwright.sync_api import expect

from POM.pages.home_page import HomePage


def test_homepage_title(page):

    # Create HomePage object
    home = HomePage(page)

    # Navigate to homepage
    home.navigate()

    # Verify page title
    assert home.get_page_title() == "The Internet"

    print("HOMEPAGE TITLE TEST PASSED")


def test_homepage_heading(page):

    # Create HomePage object
    home = HomePage(page)

    # Navigate to homepage
    home.navigate()

    # Verify homepage heading
    expect(home.heading).to_be_visible()

    assert home.get_heading() == "Welcome to the-internet"

    print("HOMEPAGE HEADING TEST PASSED")


def test_ab_testing_link_visibility(page):

    # Create HomePage object
    home = HomePage(page)

    # Navigate to homepage
    home.navigate()

    # Verify A/B Testing link visibility
    assert home.is_ab_testing_link_visible()

    print("A/B TESTING LINK VISIBILITY TEST PASSED")


def test_ab_testing_navigation(page):

    # Create HomePage object
    home = HomePage(page)

    # Navigate to homepage
    home.navigate()

    # Click A/B Testing link
    home.click_ab_testing()

    # Verify navigation URL
    expect(page).to_have_url(
        "https://the-internet.herokuapp.com/abtest"
    )

    print("A/B TESTING NAVIGATION TEST PASSED")
