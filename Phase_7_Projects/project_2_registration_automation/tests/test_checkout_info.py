import json
from pathlib import Path
import re

import pytest
from playwright.sync_api import expect

from pages.checkout_info_page import CheckoutInfoPage


TEST_DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "test_data"
    / "checkout_data.json"
)

with open(TEST_DATA_PATH, "r", encoding="utf-8") as file:
    CHECKOUT_DATA = json.load(file)


@pytest.mark.smoke
@pytest.mark.positive
@pytest.mark.regression
def test_valid_checkout_information(page):
    """Verify valid checkout information submits and completes the order."""
    valid_data = CHECKOUT_DATA["valid_checkout"]
    checkout_page = CheckoutInfoPage(page)

    checkout_page.open_checkout_form()
    expect(page).to_have_url(re.compile(r".*/checkout-step-one\.html$"))

    checkout_page.submit_checkout_information(
        first_name=valid_data["first_name"],
        last_name=valid_data["last_name"],
        postal_code=valid_data["postal_code"],
    )

    expect(page).to_have_url(re.compile(r".*/checkout-step-two\.html$"))
    expect(checkout_page.finish_button).to_be_visible()

    checkout_page.finish_order()
    expect(page).to_have_url(re.compile(r".*/checkout-complete\.html$"))
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")
    expect(checkout_page.complete_text).to_have_text(
        "Your order has been dispatched, and will arrive just as fast as the pony can get there!"
    )


@pytest.mark.positive
@pytest.mark.regression
def test_clear_and_cancel_checkout_form(page):
    """Verify form inputs can be cleared and Cancel returns to the cart page."""
    valid_data = CHECKOUT_DATA["valid_checkout"]
    checkout_page = CheckoutInfoPage(page)

    checkout_page.open_checkout_form()
    checkout_page.fill_checkout_information(
        first_name=valid_data["first_name"],
        last_name=valid_data["last_name"],
        postal_code=valid_data["postal_code"],
    )

    checkout_page.clear_form()
    expect(checkout_page.first_name_input).to_have_value("")
    expect(checkout_page.last_name_input).to_have_value("")
    expect(checkout_page.postal_code_input).to_have_value("")

    checkout_page.click_cancel()
    expect(page).to_have_url(re.compile(r".*/cart\.html$"))


@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize(
    "test_case",
    CHECKOUT_DATA["invalid_cases"],
    ids=[case["test_id"] for case in CHECKOUT_DATA["invalid_cases"]],
)
def test_invalid_checkout_information(page, test_case):
    """Verify SauceDemo error messages when required checkout fields are missing."""
    checkout_page = CheckoutInfoPage(page)

    checkout_page.open_checkout_form()
    checkout_page.submit_checkout_information(
        first_name=test_case["first_name"],
        last_name=test_case["last_name"],
        postal_code=test_case["postal_code"],
    )

    expect(checkout_page.error_message).to_be_visible()
    expect(checkout_page.error_message).to_have_text(test_case["expected_error"])
    expect(page).to_have_url(re.compile(r".*/checkout-step-one\.html$"))
