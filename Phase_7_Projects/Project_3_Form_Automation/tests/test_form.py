
import json
from pathlib import Path

import pytest

from pages.form_page import FormPage
from logger_config import logger


# Load JSON test data
DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "test_data"
    / "form_data.json"
)

with open(DATA_FILE, "r", encoding="utf-8") as file:
    test_data = json.load(file)


# Test 1: Successful form submission
def test_successful_form_submission(page):

    logger.info("Starting successful form test")

    form = FormPage(page)

    data = test_data["valid_form"]

    form.open_form()

    form.enter_first_name(data["first_name"])
    form.enter_last_name(data["last_name"])
    form.enter_email(data["email"])
    form.select_gender(data["gender"])
    form.enter_mobile(data["mobile"])
    form.select_date_of_birth(data["date_of_birth"])
    form.select_subject(data["subject"])
    form.select_hobby(data["hobby"])
    form.enter_address(data["address"])
    form.select_state(data["state"])
    form.select_city(data["city"])

    form.submit_form()

    form.verify_success()

    logger.info("Successful form test completed")


# Test 2: Required field validation
def test_required_field_validation(page):

    logger.info("Starting required field validation test")

    form = FormPage(page)

    form.open_form()

    form.submit_form()

    form.verify_required_field_validation()

    logger.info("Required field validation test completed")


# Test 3: Invalid email validation
def test_invalid_email_validation(page):

    logger.info("Starting invalid email validation test")

    form = FormPage(page)

    data = test_data["invalid_email"]

    form.open_form()

    form.enter_first_name(data["first_name"])
    form.enter_last_name(data["last_name"])
    form.enter_email(data["email"])
    form.select_gender(data["gender"])
    form.enter_mobile(data["mobile"])

    # Check browser's built-in email validation
    is_valid = form.email.evaluate(
        "(element) => element.checkValidity()"
    )

    assert is_valid is False, "Invalid email should fail validation"

    logger.info("Invalid email validation test completed")
