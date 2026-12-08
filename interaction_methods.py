
from playwright.sync_api import sync_playwright
n=int(input("how many times: "))

for i in range(n):
    
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Open practice website
        page.goto("https://targetqa.com/automation-practice-form")

        # Helper function to observe every action
        def observe(action_name):
            print(f"\nPerforming: {action_name}")
            page.wait_for_timeout(10000)  # Wait 10 seconds

        print("\n===== PLAYWRIGHT INTERACTION METHODS =====")

        # 1. CLICK
        start_button = page.get_by_role(
            "button",
            name="Start 2s Async Load",
            exact=True
        )

        start_button.click()
        observe("Clicking Dynamic Loading button")

        # 2. FILL
        full_name = page.get_by_label("Full Name")

        full_name.fill("Jagan Mohan")
        observe("Filling Full Name")

        # 3. PRESS SEQUENTIALLY
        email = page.get_by_label("Email Address")

        email.fill("")
        email.press_sequentially("jagan@example.com")
        observe("Typing Email character by character")

        # 4. CLEAR
        phone = page.get_by_label("Phone Number")

        phone.fill("9876543210")
        observe("Entering Phone Number")

        phone.clear()
        observe("Clearing Phone Number")

        # 5. RADIO BUTTON - CHECK
        male_radio = page.get_by_role(
            "radio",
            name="Male",
            exact=True
        )

        male_radio.check()
        observe("Selecting Male radio button")

        # 6. CHECKBOX - CHECK
        playwright_checkbox = page.get_by_role(
            "checkbox",
            name="Playwright",
            exact=True
        )

        playwright_checkbox.check()
        observe("Selecting Playwright checkbox")

        # 7. CHECKBOX - UNCHECK
        playwright_checkbox.uncheck()
        observe("Unselecting Playwright checkbox")

        # 8. DROPDOWN - SELECT OPTION
        country = page.get_by_label("Country")

        country.select_option(label="India")
        observe("Selecting India from dropdown")

        # 9. KEYBOARD INTERACTIONS
        full_name.fill("Jagan")

        full_name.press("Control+A")
        observe("Selecting all text using Ctrl+A")

        full_name.press_sequentially("Jagan Mohan Rao")
        observe("Typing updated name")

        # 10. MOUSE INTERACTIONS
        full_name.hover()
        observe("Hovering over Full Name field")

        full_name.dblclick()
        observe("Double-clicking Full Name field")

        print("\n===== ALL INTERACTIONS COMPLETED =====")

        print("Browser will remain open for another 10 seconds.")

        page.wait_for_timeout(10000)

        browser.close()
print("the loop is done...")

