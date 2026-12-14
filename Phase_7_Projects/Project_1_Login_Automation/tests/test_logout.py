
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_logout(page):

    print("\n========== LOGOUT TEST STARTED ==========")

    # Create LoginPage object
    login_page = LoginPage(page)

    # Open SauceDemo
    login_page.open_login_page()

    # Login with valid credentials
    login_page.login(
        username="standard_user",
        password="secret_sauce"
    )

    # Create InventoryPage object
    inventory_page = InventoryPage(page)

    # Verify successful login
    inventory_page.verify_inventory_page()

    print("Login successful!")

    # Leave the inventory page open so the successful login is visible.
    page.wait_for_timeout(10_000)

    # Open hamburger menu
    inventory_page.open_menu()

    # Click logout
    inventory_page.click_logout()

    # Verify logout
    expect(page).to_have_url("https://www.saucedemo.com/")

    expect(login_page.username_input).to_be_visible()

    # Keep the browser open so the logged-out page is visible before teardown.
    page.wait_for_timeout(10_000)

    print("Logout successful!")

    print("========== LOGOUT TEST COMPLETED ==========")
