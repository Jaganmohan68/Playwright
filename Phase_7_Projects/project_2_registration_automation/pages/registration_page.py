
from playwright.sync_api import Page, expect

from config import BASE_URL
from logger_config import logger


class RegistrationPage:

    
    def __init__(self, page: Page):

        self.page = page

        # Locators
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.confirm_password = page.locator("#confirmPassword")

        self.register_button = page.get_by_role(
            "button", name="Register"
        )

    def open_registration_page(self):

        self.page.goto(BASE_URL)

        logger.info("Registration page opened")

        expect(
            self.register_button
        ).to_be_visible()

    def enter_username(self, username):

        self.username.fill(username)

        logger.info("Username entered")

    def enter_password(self, password):

        self.password.fill(password)

        logger.info("Password entered")

    def enter_confirm_password(self, password):

        self.confirm_password.fill(password)

        logger.info("Confirm password entered")

    def click_register(self):

        self.register_button.click()

        logger.info("Register button clicked")

    def register(self, username, password, confirm_password):

        self.enter_username(username)
        self.enter_password(password)
        self.enter_confirm_password(confirm_password)

        self.click_register()

    def verify_success_message(self):

        expect(
            self.page.get_by_text(
                "Successfully registered, you can log in now.",
                exact=True
            )
        ).to_be_visible()

        logger.info("Registration successful")

    def verify_error_message(self, message):

        expect(
            self.page.get_by_text(message, exact=True)
        ).to_be_visible()

        logger.info("Expected validation message displayed: %s", message)
