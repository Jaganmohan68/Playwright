
class HomePage:

    def __init__(self, page):
        self.page = page

        # Locators
        self.heading = page.get_by_role(
            "heading",
            name="Welcome to the-internet",
            exact=True
        )

        self.ab_testing_link = page.get_by_role(
            "link",
            name="A/B Testing",
            exact=True
        )

        self.add_remove_elements_link = page.get_by_role(
            "link",
            name="Add/Remove Elements",
            exact=True
        )

        # Page URL
        self.home_url = "https://the-internet.herokuapp.com/"

    # Navigate to homepage
    def navigate(self):
        self.page.goto(self.home_url)

    # Get page title
    def get_page_title(self):
        return self.page.title()

    # Get homepage heading
    def get_heading(self):
        return self.heading.inner_text()

    # Check whether homepage heading is visible
    def is_heading_visible(self):
        return self.heading.is_visible()

    # Check whether A/B Testing link is visible
    def is_ab_testing_link_visible(self):
        return self.ab_testing_link.is_visible()

    # Click A/B Testing link
    def click_ab_testing(self):
        self.ab_testing_link.click()

    # Click Add/Remove Elements link
    def click_add_remove_elements(self):
        self.add_remove_elements_link.click()
