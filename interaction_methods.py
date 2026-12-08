
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    # Launch browser
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Open practice website
    page.goto("https://targetqa.com/automation-practice-form")

    print("\n===== PLAYWRIGHT INTERACTION METHODS =====")

    # =========================================
    # 1. CLICK METHOD
    # =========================================

    start_button = page.get_by_role(
        "button",
        name="Start 2s Async Load",
        exact=True
    )

    start_button.click()

    print("1. Click: Dynamic loading button clicked")

    # =========================================
    # 2. FILL METHOD
    # =========================================

    full_name = page.get_by_label("Full Name")

    full_name.fill("Jagan Mohan")

    print("2. Fill:", full_name.input_value())

    # =========================================
    # 3. PRESS SEQUENTIALLY METHOD
    # =========================================

    email = page.get_by_label("Email Address")

    email.fill("")

    email.press_sequentially("jagan@example.com")

    print("3. Press Sequentially:", email.input_value())

    # =========================================
    # 4. CLEAR METHOD
    # =========================================

    phone = page.get_by_label("Phone Number")

    phone.fill("9876543210")

    print("4. Phone before clear:", phone.input_value())

    phone.clear()

    print("Phone after clear:", phone.input_value())

    # =========================================
    # 5. RADIO BUTTON - CHECK METHOD
    # =========================================

    male_radio = page.get_by_role(
        "radio",
        name="Male",
        exact=True
    )

    male_radio.check()

    print("5. Male selected:", male_radio.is_checked())

    # =========================================
    # 6. CHECKBOX - CHECK METHOD
    # =========================================

    # Actual checkbox option on the website: Playwright

    playwright_checkbox = page.get_by_role(
        "checkbox",
        name="Playwright",
        exact=True
    )

    playwright_checkbox.check()

    print(
        "6. Playwright checkbox selected:",
        playwright_checkbox.is_checked()
    )

    # =========================================
    # 7. CHECKBOX - UNCHECK METHOD
    # =========================================

    playwright_checkbox.uncheck()

    print(
        "7. Playwright checkbox after uncheck:",
        playwright_checkbox.is_checked()
    )

    # =========================================
    # 8. DROPDOWN - SELECT_OPTION METHOD
    # =========================================

    country = page.get_by_label("Country")

    country.select_option(label="India")

    print(
        "8. Selected country:",
        country.locator("option:checked").inner_text()
    )

    # =========================================
    # 9. KEYBOARD INTERACTIONS
    # =========================================

    full_name.fill("Jagan")

    # Select all existing text
    full_name.press("Control+A")

    # Type new text character by character
    full_name.press_sequentially("Jagan Mohan Rao")

    print("9. Updated name:", full_name.input_value())

    # =========================================
    # 10. MOUSE INTERACTIONS
    # =========================================

    # Move mouse over Full Name field
    full_name.hover()

    print("10. Mouse hovered over Full Name field")

    # Double-click Full Name field
    full_name.dblclick()

    print("Double-click performed")

    # =========================================
    # FINAL RESULTS
    # =========================================

    print("\n===== ALL INTERACTIONS COMPLETED =====")

    page.wait_for_timeout(5000)

    browser.close()