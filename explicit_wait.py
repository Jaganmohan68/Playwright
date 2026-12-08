
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://targetqa.com/automation-practice-form")

    print("\n===== EXPLICIT WAIT PRACTICE =====")

    # Step 1: Locate the button
    load_button = page.locator("#delayed-start-btn")

    expect(load_button).to_be_visible()
    print("Step 1: Load button is visible")

    page.wait_for_timeout(2000)

    # Step 2: Locate the result BEFORE clicking
    result = page.locator("#delayed-result")

    # Step 3: Click the button
    load_button.click()
    print("Step 2: Clicked the load button")

    # Step 4: Wait until the result becomes visible
    result.wait_for(
        state="visible",
        timeout=10000
    )

    print("Step 3: Dynamic result is visible")

    # Step 5: Verify the result text
    expect(result).to_have_text(
        "Async data loaded after 2.0s — explicit wait passed!"
    )

    print("Step 4: Result text assertion passed")
    print("Result:", result.inner_text())

    print("\nExplicit wait completed successfully!")

    # Observe browser
    page.wait_for_timeout(10000)

    browser.close()
