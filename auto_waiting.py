
from playwright.sync_api import sync_playwright

n=int(input("enter the count: "))
for i in range(n):
    print(f"the count of loop: {i+1}")
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://targetqa.com/automation-practice-form")

        print("Page opened successfully")

        # Locate the Full Name field
        name_field = page.get_by_label("Full Name")

        # Playwright automatically waits before filling
        name_field.fill("Jagan Mohan")

        print("Name entered successfully")

        page.wait_for_timeout(10000)

        # Locate the Submit button
        submit_button = page.get_by_role(
            "button",
            name="Submit Practice Form",
            exact=True
        )

        # Playwright automatically waits before clicking
        print("Attempting to click Submit button...")

        submit_button.click()

        print("Submit button clicked")

        page.wait_for_timeout(10000)

        browser.close()
print("the loop is over...")