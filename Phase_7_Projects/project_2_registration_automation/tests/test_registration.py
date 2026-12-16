
import json
import uuid
from pathlib import Path

import pytest

from pages.registration_page import RegistrationPage
from logger_config import logger


# Load test data from JSON file
DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "test_data"
    / "registration_data.json"
)

with open(DATA_FILE, "r", encoding="utf-8") as file:
    test_data = json.load(file)


# Test Case 1: Successful Registration
def test_successful_registration(page):

    logger.info("Starting successful registration test")

    registration = RegistrationPage(page)

    data = test_data["valid_registration"]

    # Generate a unique username using lowercase letters and numbers
    unique_username = "jagan-" + uuid.uuid4().hex[:8]

    registration.open_registration_page()

    registration.register(
        unique_username,
        data["password"],
        data["confirm_password"]
    )

    registration.verify_success_message()

    logger.info("Successful registration test completed")


# Test Case 2: Password Mismatch
def test_password_mismatch(page):

    logger.info("Starting password mismatch test")

    registration = RegistrationPage(page)

    data = test_data["password_mismatch"]

    registration.open_registration_page()

    registration.register(
        data["username"],
        data["password"],
        data["confirm_password"]
    )

    registration.verify_error_message(
        "Passwords do not match."
    )

    logger.info("Password mismatch test completed")


# Test Case 3: Required Field Validation
@pytest.mark.parametrize(
    "data_key",
    ["missing_username", "missing_password"]
)
def test_required_field_validation(page, data_key):

    logger.info("Starting required field validation test")

    registration = RegistrationPage(page)

    data = test_data[data_key]

    registration.open_registration_page()

    registration.register(
        data["username"],
        data["password"],
        data["confirm_password"]
    )

    registration.verify_error_message(
        "All fields are required."
    )

    logger.info("Required field validation test completed")
