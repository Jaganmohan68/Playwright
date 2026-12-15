from playwright.sync_api import Page

from config import BASE_URL, STANDARD_PASSWORD, STANDARD_USERNAME
from logger_config import get_logger


logger = get_logger(__name__)


class CheckoutInfoPage:
    """Page object for the SauceDemo Checkout: Your Information form."""

    def __init__(self, page: Page):
        self.page = page

        # Login locators (used to reach the authenticated checkout form)
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')

        # Cart and checkout navigation locators
        self.add_backpack_button = page.locator(
            '[data-test="add-to-cart-sauce-labs-backpack"]'
        )
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.checkout_button = page.locator('[data-test="checkout"]')

        # Checkout Step One form locators
        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.cancel_button = page.locator('[data-test="cancel"]')
        self.error_message = page.locator('[data-test="error"]')

        # Checkout Step Two and Complete locators
        self.finish_button = page.locator('[data-test="finish"]')
        self.complete_header = page.locator('[data-test="complete-header"]')
        self.complete_text = page.locator('[data-test="complete-text"]')

    def open_checkout_form(
        self,
        username: str = STANDARD_USERNAME,
        password: str = STANDARD_PASSWORD,
    ):
        """Log in, add a product to the cart, and open Checkout Step One."""
        self.page.goto(BASE_URL)
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

        self.add_backpack_button.click()
        self.cart_link.click()
        self.checkout_button.click()
        logger.info("Opened SauceDemo checkout information form")

    def enter_first_name(self, first_name: str):
        """Fill the First Name input field."""
        self.first_name_input.fill(first_name)
        logger.info("Entered first name: %s", first_name or "<empty>")

    def enter_last_name(self, last_name: str):
        """Fill the Last Name input field."""
        self.last_name_input.fill(last_name)
        logger.info("Entered last name: %s", last_name or "<empty>")

    def enter_postal_code(self, postal_code: str):
        """Fill the Zip/Postal Code input field."""
        self.postal_code_input.fill(postal_code)
        logger.info("Entered postal code: %s", postal_code or "<empty>")

    def fill_checkout_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ):
        """Fill all fields on the Checkout: Your Information form."""
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)

    def clear_form(self):
        """Clear all Checkout: Your Information input fields."""
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.postal_code_input.clear()
        logger.info("Cleared checkout information form fields")

    def click_continue(self):
        """Click the Continue button to submit checkout information."""
        self.continue_button.click()
        logger.info("Clicked Continue button")

    def click_cancel(self):
        """Click the Cancel button to exit checkout step one back to the cart."""
        self.cancel_button.click()
        logger.info("Clicked Cancel button")

    def submit_checkout_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ):
        """Fill and submit the Checkout: Your Information form."""
        self.fill_checkout_information(first_name, last_name, postal_code)
        self.click_continue()

    def finish_order(self):
        """Click Finish on Checkout Step Two to complete the order."""
        self.finish_button.click()
        logger.info("Clicked Finish button")

    def get_error_message(self) -> str:
        """Return the visible checkout validation error message."""
        return self.error_message.inner_text().strip()

    def get_complete_header(self) -> str:
        """Return the order completion header text."""
        return self.complete_header.inner_text().strip()
