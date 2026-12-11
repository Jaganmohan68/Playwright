
class LoginPage:

    def __init__(self, page):
        self.page = page

        # Locators
        self.username = page.get_by_label("Username")
        self.password = page.get_by_label("Password")

        self.login_button = page.get_by_role(
            "button",
            name="Login"
        )

        self.flash_message = page.locator("#flash")

    # Navigate to login page
    def navigate(self):
        self.page.goto(
            "https://the-internet.herokuapp.com/login"
        )

    # Enter username
    def enter_username(self, username):
        self.username.fill(username)

    # Enter password
    def enter_password(self, password):
        self.password.fill(password)

    # Click login button
    def click_login(self):
        self.login_button.click()

    # Complete login operation
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
