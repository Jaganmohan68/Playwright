
from playwright.sync_api import Page, expect

from config import BASE_URL
from logger_config import logger


class FormPage:

    def __init__(self, page: Page):

        self.page = page

        # Text fields
        self.first_name = page.locator("#firstName")
        self.last_name = page.locator("#lastName")
        self.email = page.locator("#userEmail")
        self.mobile = page.locator("#userNumber")
        self.address = page.locator("#currentAddress")

        # Gender
        self.gender_male = page.locator("label[for='gender-radio-1']")
        self.gender_female = page.locator("label[for='gender-radio-2']")

        # Date of birth
        self.date_of_birth = page.locator("#dateOfBirthInput")

        # Subjects
        self.subjects = page.locator("#subjectsInput")

        # Hobbies
        self.sports = page.locator("label[for='hobbies-checkbox-1']")
        self.reading = page.locator("label[for='hobbies-checkbox-2']")
        self.music = page.locator("label[for='hobbies-checkbox-3']")

        # State and city
        self.state_dropdown = page.locator("#state")
        self.city_dropdown = page.locator("#city")

        # Submit
        self.submit_button = page.locator("#submit")

        # Success modal
        self.success_modal = page.locator(".modal-content")

    def open_form(self):

        self.page.goto(BASE_URL)

        self.page.locator("#firstName").wait_for(
            state="visible"
        )

        # Hide fixed advertisement footer if present
        self.page.add_style_tag(content="""
            #fixedban, iframe[id*='google_ads'] {
                display: none !important;
            }
        """)

        logger.info("Practice form opened")

    def enter_first_name(self, value):

        self.first_name.fill(value)
        logger.info("First name entered")

    def enter_last_name(self, value):

        self.last_name.fill(value)
        logger.info("Last name entered")

    def enter_email(self, value):

        self.email.fill(value)
        logger.info("Email entered")

    def select_gender(self, gender):

        if gender.lower() == "male":
            self.gender_male.click()

        elif gender.lower() == "female":
            self.gender_female.click()

        else:
            raise ValueError("Unsupported gender")

        logger.info("Gender selected: %s", gender)

    def enter_mobile(self, value):

        self.mobile.fill(value)
        logger.info("Mobile number entered")

    def select_date_of_birth(self, date_value):

        self.date_of_birth.fill(date_value)
        self.date_of_birth.press("Enter")

        logger.info("Date of birth entered")

    def select_subject(self, subject):

        self.subjects.fill(subject)

        self.page.get_by_text(
            subject,
            exact=True
        ).click()

        logger.info("Subject selected: %s", subject)

    def select_hobby(self, hobby):

        hobby = hobby.lower()

        if hobby == "sports":
            self.sports.click()

        elif hobby == "reading":
            self.reading.click()

        elif hobby == "music":
            self.music.click()

        else:
            raise ValueError("Unsupported hobby")

        logger.info("Hobby selected: %s", hobby)

    def enter_address(self, value):

        self.address.fill(value)
        logger.info("Address entered")

    def select_state(self, state):

        self.state_dropdown.click()

        self.page.get_by_text(
            state,
            exact=True
        ).click()

        logger.info("State selected: %s", state)

    def select_city(self, city):

        self.city_dropdown.click()

        self.page.get_by_text(
            city,
            exact=True
        ).click()

        logger.info("City selected: %s", city)

    def submit_form(self):

        self.submit_button.scroll_into_view_if_needed()
        self.submit_button.click()

        logger.info("Form submitted")

    def verify_success(self):

        expect(self.success_modal).to_be_visible()

        expect(
            self.page.get_by_text(
                "Thanks for submitting the form",
                exact=True
            )
        ).to_be_visible()

        logger.info("Form submission successful")

    def verify_required_field_validation(self):

        expect(self.first_name).to_have_attribute(
            "required", ""
        )

        expect(self.last_name).to_have_attribute(
            "required", ""
        )

        logger.info("Required field attributes verified")
