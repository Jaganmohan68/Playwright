
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    # Launch browser
    browser = p.chromium.launch(headless=False)

    # Create browser context and page
    context = browser.new_context()
    page = context.new_page()

    # Open dummy website
    page.goto("https://targetqa.com/automation-practice-form")

    print("\n===== PLAYWRIGHT LOCATOR PRACTICE =====")

    # 1. get_by_role()
    submit_button = page.get_by_role(
        "button",
        name="Submit Practice Form"
    )
    print("1. get_by_role():", submit_button.count())

    # 2. get_by_text()
    dynamic_heading = page.get_by_text(
        "Dynamic Loading (Explicit Wait Practice)"
    )
    print("2. get_by_text():", dynamic_heading.count())

    # 3. get_by_label()
    full_name = page.get_by_label("Full Name")
    email = page.get_by_label("Email Address")
    print("3. get_by_label():", full_name.count())

    # 4. get_by_placeholder()
    table_filter = page.get_by_placeholder(
        "Filter table by ID, scenario, framework, or status…"
    )
    print("4. get_by_placeholder():", table_filter.count())

    # 5. CSS Selector using locator()
    css_full_name = page.locator("#full-name")
    css_email = page.locator("#email-address")
    print("5. CSS Selector:", css_full_name.count())

    # 6. XPath using locator()
    xpath_button = page.locator(
        "//button[@id='submit-practice-form']"
    )
    xpath_full_name = page.locator(
        "//input[@id='full-name']"
    )
    print("6. XPath:", xpath_button.count())

    print("\n===== VISIBILITY CHECK =====")

    print("Submit Button:", submit_button.is_visible())
    print("Dynamic Heading:", dynamic_heading.is_visible())
    print("Full Name:", full_name.is_visible())
    print("Table Filter:", table_filter.is_visible())
    print("CSS Full Name:", css_full_name.is_visible())
    print("XPath Button:", xpath_button.is_visible())

    print("\n===== INTERACTION USING LOCATORS =====")

    # Fill text fields
    full_name.fill("Jagan Mohan")
    email.fill("jagan@example.com")

    print("Full Name:", full_name.input_value())
    print("Email:", email.input_value())

    # Search using placeholder locator
    table_filter.fill("TC001")

    print("\nTable filter value:", table_filter.input_value())

    print("\nLocator practice completed!")

    # Keep browser open for 5 seconds
    page.wait_for_timeout(5000)

    browser.close()




## Locator	Example from our website
# get_by_role()	Submit button
# get_by_text()	Dynamic Loading heading
# get_by_label() Full Name, Email Address
# get_by_placeholder() Table filter
# CSS Selector	#full-name
# XPath	//input[@id='full-name']