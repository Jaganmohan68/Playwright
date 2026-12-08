
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://targetqa.com/automation-practice-form")

    # ==================================
    # 1. CLICK METHOD
    # ==================================

    submit_button = page.get_by_role(
        "button",
        name="Submit Practice Form"
    )

    print("Submit button visible:", submit_button.is_visible())

    # We will click this button later after filling the form.
    # submit_button.click()


    # ==================================
    # 2. FILL METHOD
    # ==================================

    full_name = page.get_by_label("Full Name")

    full_name.fill("Jagan Mohan")

    print("Full Name:", full_name.input_value())


    # ==================================
    # 3. TYPE METHOD
    # ==================================

    email = page.get_by_label("Email Address")

    email.fill("")

    email.press_sequentially("jagan@example.com")

    print("Email:", email.input_value())


    # ==================================
    # 4. CLEAR METHOD
    # ==================================

    phone = page.get_by_label("Phone Number")

    phone.fill("9876543210")

    print("Phone before clear:", phone.input_value())

    phone.clear()

    print("Phone after clear:", phone.input_value())


    # ==================================
    # 5. RADIO BUTTON - CHECK METHOD
    # ==================================

    male_radio = page.get_by_role(
        "radio",
        name="Male"
    )

    male_radio.check()

    print("Male selected:", male_radio.is_checked())


    # ==================================
    # 6. CHECKBOX - CHECK METHOD
    # ==================================

    python_checkbox = page.get_by_role(
        "checkbox",
        name="Python"
    )

    python_checkbox.check()

    print("Python selected:", python_checkbox.is_checked())


    # ==================================
    # 7. CHECKBOX - UNCHECK METHOD
    # ==================================

    python_checkbox.uncheck()

    print("Python after uncheck:", python_checkbox.is_checked())


    # ==================================
    # 8. DROPDOWN - SELECT_OPTION METHOD
    # ==================================

    country = page.get_by_label("Country")

    country.select_option(label="India")

    print("Selected country:", country.locator("option:checked").inner_text())


    # ==================================
    # 9. KEYBOARD INTERACTIONS
    # ==================================

    full_name.fill("Jagan")

    full_name.press("Control+A")

    full_name.press_sequentially("Jagan Mohan Rao")

    print("Updated name:", full_name.input_value())


    # ==================================
    # 10. MOUSE INTERACTIONS
    # ==================================

    full_name.hover()

    print("Mouse hovered over Full Name field")


    # ==================================
    # FINAL
    # ==================================

    print("\nAll interaction examples executed!")

    page.wait_for_timeout(5000)

    browser.close()
