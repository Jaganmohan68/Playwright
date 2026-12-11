
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://targetqa.com/automation-practice-form")

    print("\n===== PLAYWRIGHT ASSERTIONS =====")

    # 1. Page title assertion
    expect(page).to_have_title(
        "Selenium & Playwright Practice Form (Free) | Target QA"
    )
    print("Page title assertion: PASSED")
    
    # 2. Heading visibility assertion
    heading = page.get_by_role(
        "heading",
        name="1. Student & QA Automation Practice Form",
        exact=True
    )
    expect(heading).to_be_visible()
    print("Heading visibility assertion: PASSED")

    # 3. Name field visibility assertion
    name_field = page.get_by_label("Full Name")
    expect(name_field).to_be_visible()
    print("Name field visibility assertion: PASSED")

    # 4. Input value assertion
    name_field.fill("Jagan Mohan")
    expect(name_field).to_have_value("Jagan Mohan")
    print("Input value assertion: PASSED")

    # 5. Button enabled assertion
    submit_button = page.get_by_role(
        "button",
        name="Submit Practice Form",
        exact=True
    )
    expect(submit_button).to_be_enabled()
    print("Button enabled assertion: PASSED")

    # 6. Radio button assertion
    male_radio = page.get_by_role(
        "radio",
        name="Male",
        exact=True
    )
    male_radio.check()
    expect(male_radio).to_be_checked()
    print("Radio button assertion: PASSED")

    # 7. URL assertion
    expect(page).to_have_url(
        "https://targetqa.com/automation-practice-form"
    )
    print("URL assertion: PASSED")
    
    print("\nAll assertions completed successfully!")

    # Keep browser open for 10 seconds
    page.wait_for_timeout(10000)

    browser.close()
