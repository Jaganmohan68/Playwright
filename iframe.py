
from playwright.sync_api import sync_playwright, expect

print("===== IFRAME AUTOMATION =====")

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        slow_mo=500
    )

    page = browser.new_page()

    # Step 1: Open website
    page.goto("https://the-internet.herokuapp.com/iframe")

    print("\nStep 1: Website opened")

    page.wait_for_timeout(2000)

    # Step 2: Count iframe elements
    iframe_count = page.locator("iframe").count()

    print("\nStep 2: Total iframe elements:", iframe_count)

    # Step 3: Get all frames attached to the page
    print("\nStep 3: Displaying all frames")

    for index, frame in enumerate(page.frames):

        print("Frame number:", index)
        print("Frame name:", frame.name)
        print("Frame URL:", frame.url)
        print("-------------------------")

    # Step 4: Locate iframe
    iframe = page.frame_locator("#mce_0_ifr")

    print("\nStep 4: Iframe located")

    # Step 5: Locate editable body inside iframe
    editor = iframe.locator("body")

    # Verify editor is visible
    expect(editor).to_be_visible()

    print("\nStep 5: Editor is visible")

    # Step 6: Clear existing content and enter new text
    editor.fill("Learning iFrame Automation with Playwright!")

    print("\nStep 6: Text entered inside iframe")

    page.wait_for_timeout(2000)

    # Step 7: Verify entered text
    expect(editor).to_have_text(
        "Learning iFrame Automation with Playwright!"
    )

    print("\nStep 7: Text verified successfully!")

    print("\nFinal editor text:", editor.inner_text())

    # Keep browser open for observation
    page.wait_for_timeout(10000)

    browser.close()

    print("\nBrowser closed")
    print("===== EXECUTION COMPLETED =====")
