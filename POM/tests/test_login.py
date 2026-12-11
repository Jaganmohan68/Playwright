
from playwright.sync_api import expect

from POM.pages.login_page import LoginPage


def test_successful_login(page):

    # Step 1: Create LoginPage object
    login = LoginPage(page)

    # Step 2: Navigate to login page
    login.navigate()

    # Step 3: Perform login
    login.login(
        "tomsmith",
        "SuperSecretPassword!"
    )

    # Step 4: Verify successful login URL
    expect(page).to_have_url(
        "https://the-internet.herokuapp.com/secure"
    )

    # Step 5: Verify Secure Area heading
    expect(
        page.get_by_role(
            "heading",
            name="Secure Area",
            exact=True
        )
    ).to_be_visible()

    print("LOGIN TEST PASSED")
