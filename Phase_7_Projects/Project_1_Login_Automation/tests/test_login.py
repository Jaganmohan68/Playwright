
import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


# Load test data from JSON file
TEST_DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "test_data"
    / "login_data.json"
)

with open(TEST_DATA_PATH, "r", encoding="utf-8") as file:
    LOGIN_TEST_DATA = json.load(file)


# Test Case 1: Valid Login
def test_valid_login(page):

    print("\n========== VALID LOGIN TEST ==========")

    login_page = LoginPage(page)

    login_page.open_login_page()

    login_page.login(
        username="standard_user",
        password="secret_sauce"
    )

    # Verify successful login
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Verify inventory page heading
    expect(page.locator(".title")).to_have_text("Products")

    print("Valid login successful!")


# Test Case 2: Invalid Login Scenarios
@pytest.mark.parametrize(
    "test_case",
    LOGIN_TEST_DATA,
    ids=[case["test_id"] for case in LOGIN_TEST_DATA]
)
def test_invalid_login(page, test_case):

    print(f"\n========== {test_case['test_id']} ==========")

    login_page = LoginPage(page)

    # Open login page
    login_page.open_login_page()

    # Enter test credentials
    login_page.login(
        username=test_case["username"],
        password=test_case["password"]
    )

    # Verify error message
    expect(login_page.error_message).to_be_visible()

    actual_error = login_page.get_error_message()

    assert actual_error == test_case["expected_error"]

    # Verify user remains on login page
    expect(page).to_have_url("https://www.saucedemo.com/")

    print("Expected error message:", actual_error)
    print("Negative login test passed!")
