
from playwright.sync_api import Page, expect
from logger_config import get_logger


logger = get_logger(__name__)

class InventoryPage:

    def __init__(self, page: Page):

        self.page = page

        # Inventory page locators
        # The data-test attribute is on the icon inside the button. Click the
        # actual button so Playwright's pointer hit target matches the control.
        self.menu_button = page.get_by_role("button", name="Open Menu")

        self.logout_link = page.locator(
            '[data-test="logout-sidebar-link"]'
        )

        self.page_title = page.locator(".title")

    # Verify inventory page
    def verify_inventory_page(self):

        expect(self.page_title).to_have_text("Products")

    # Open hamburger menu
    def open_menu(self):

        self.menu_button.click()
        logger.info("Opened navigation menu")

        # Wait until logout link becomes visible
        expect(self.logout_link).to_be_visible()

    # Click logout
    def click_logout(self):

        self.logout_link.click()
        logger.info("Clicked logout")
