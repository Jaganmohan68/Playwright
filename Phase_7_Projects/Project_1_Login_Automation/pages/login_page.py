
from playwright.sync_api import Page

from config import BASE_URL
from logger_config import get_logger


logger = get_logger(__name__)


class LoginPage:

    def __init__(self, page: Page):

        self.page = page

        # Login page locators
        self.username_input = page.locator('[data-test="username"]')

        self.password_input = page.locator('[data-test="password"]')

        self.login_button = page.locator('[data-test="login-button"]')

        self.error_message = page.locator('[data-test="error"]')

    # Open login page
    def open_login_page(self):

        self.page.goto(BASE_URL)
        logger.info("Opened login page: %s", BASE_URL)

    # Enter username
    def enter_username(self, username):

        self.username_input.fill(username)
        logger.info("Entered username")

    # Enter password
    def enter_password(self, password):

        self.password_input.fill(password)
        logger.info("Entered password")

    # Click login button
    def click_login(self):

        self.login_button.click()
        logger.info("Clicked login button")

    # Perform complete login
    def login(self, username, password):

        self.enter_username(username)

        self.enter_password(password)

        self.click_login()

    # Get login error message
    def get_error_message(self):

        return self.error_message.inner_text()
