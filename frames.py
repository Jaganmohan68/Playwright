
from playwright.sync_api import sync_playwright, expect

print("===== FRAME AUTOMATION USING page.frame() =====")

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

    # Step 2: Get all frames
    print("\nStep 2: Displaying available frames")

    for index, frame in enumerate(page.frames):
        print("Frame:", index)
        print("Name:", frame.name)
        print("URL:", frame.url)
        print("--------------------")

    # Step 3: Access frame using its name
    frame = page.frame(name="mce_0_ifr")

    assert frame is not None, "Iframe not found!"

    print("\nStep 3: Frame accessed successfully")

    # Step 4: Locate editor inside frame
    editor = frame.locator("body")

    expect(editor).to_be_visible()

    print("\nStep 4: Editor located")

    # Step 5: Enter text
    editor.fill("Learning Frames using Playwright!")

    print("\nStep 5: Text entered")

    page.wait_for_timeout(2000)

    # Step 6: Verify text
    expect(editor).to_have_text(
        "Learning Frames using Playwright!"
    )

    print("\nStep 6: Text verified successfully!")

    print("Editor content:", editor.inner_text())

    # Keep browser open
    page.wait_for_timeout(10000)

    browser.close()

    print("\nBrowser closed")
    print("===== EXECUTION COMPLETED =====")
