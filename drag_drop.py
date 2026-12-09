
from playwright.sync_api import sync_playwright

URL = "https://targetqa.com/automation-practice-form"

with sync_playwright() as p:

    # Launch visible browser and slow down actions
    browser = p.chromium.launch(
        headless=False,
        slow_mo=150
    )

    page = browser.new_page(
        viewport={"width": 1400, "height": 1000}
    )

    print("\n===== DRAG AND DROP PRACTICE =====")

    # Open website
    page.goto(URL)

    # Locate source and target
    source = page.locator("#drag-source")
    target = page.locator("#drop-target")

    # Step 1: Verify elements
    source.wait_for(state="visible")
    target.wait_for(state="visible")

    source.scroll_into_view_if_needed()

    print("Step 1: Source and target identified")
    print("Source:", source.inner_text())
    print("Target:", target.inner_text())

    page.wait_for_timeout(2000)

    # Step 2: Highlight source and target
    source.evaluate(
        "(el) => el.style.outline = '3px solid blue'"
    )

    target.evaluate(
        "(el) => el.style.outline = '3px solid red'"
    )

    print("Step 2: Source highlighted in blue")
    print("Step 3: Target highlighted in red")

    page.wait_for_timeout(2000)

    # Step 3: Move mouse to source
    source.hover()

    print("Step 4: Mouse moved to source")

    page.wait_for_timeout(2000)

    # Step 4: Perform drag and drop
    print("Step 5: Starting drag and drop")

    source.drag_to(
        target,
        steps=60
    )

    print("Step 6: Drag and drop action completed")

    # Step 5: Wait for successful drop message
    target.get_by_text(
        "Dropped Successfully!",
        exact=True
    ).wait_for(
        state="visible",
        timeout=10000
    )

    # Step 6: Verify final result
    actual_text = target.inner_text().strip()

    print("\n===== DROP RESULT =====")
    print("Target text:", actual_text)

    if actual_text == "Dropped Successfully!":
        print("TEST PASSED: Drag and drop successful!")
    else:
        print("TEST FAILED: Unexpected target text")

    # Keep browser open for observation
    print("\nBrowser will remain open for 10 seconds...")
    page.wait_for_timeout(10000)

    browser.close()

    print("Browser closed.")    




