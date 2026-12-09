
from playwright.sync_api import sync_playwright, expect

print("===== MULTIPLE WINDOWS AUTOMATION =====")

with sync_playwright() as p:

    # ---------------------------------------
    # STEP 1: Launch first browser window
    # ---------------------------------------

    browser1 = p.chromium.launch(
        headless=False,
        slow_mo=500
    )

    page1 = browser1.new_page()

    page1.goto("https://the-internet.herokuapp.com/windows")

    print("\nStep 1: First browser window opened")
    print("Window 1 URL:", page1.url)
    print("Window 1 Title:", page1.title())

    page1.wait_for_timeout(2000)

    # ---------------------------------------
    # STEP 2: Launch second browser window
    # ---------------------------------------

    browser2 = p.chromium.launch(
        headless=False,
        slow_mo=500
    )

    page2 = browser2.new_page()

    page2.goto("https://www.google.com")

    print("\nStep 2: Second browser window opened")
    print("Window 2 URL:", page2.url)
    print("Window 2 Title:", page2.title())

    page2.wait_for_timeout(2000)

    # ---------------------------------------
    # STEP 3: Verify both windows
    # ---------------------------------------

    print("\nStep 3: Verify browser windows")

    expect(
        page1.get_by_role("heading", name="Opening a new window")
    ).to_be_visible()

    expect(page2).to_have_title(
        "Google"
    )

    print("Both browser windows verified!")

    # ---------------------------------------
    # STEP 4: Switch to first window
    # ---------------------------------------

    print("\nStep 4: Switching to first window")

    page1.bring_to_front()

    print("First browser window brought to front")

    page1.wait_for_timeout(2000)

    # ---------------------------------------
    # STEP 5: Switch to second window
    # ---------------------------------------

    print("\nStep 5: Switching to second window")

    page2.bring_to_front()

    print("Second browser window brought to front")

    page2.wait_for_timeout(2000)

    # ---------------------------------------
    # STEP 6: Close second window
    # ---------------------------------------

    print("\nStep 6: Closing second browser window")

    browser2.close()

    print("Second browser window closed")

    # ---------------------------------------
    # STEP 7: Verify first window
    # ---------------------------------------

    print("\nStep 7: Verify first browser window")

    expect(
        page1.get_by_role("heading", name="Opening a new window")
    ).to_be_visible()

    print("First browser window is still open!")

    page1.wait_for_timeout(5000)

    # ---------------------------------------
    # STEP 8: Close first window
    # ---------------------------------------

    browser1.close()

    print("\nFirst browser window closed")

    print("\n===== EXECUTION COMPLETED =====")
