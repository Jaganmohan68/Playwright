
from playwright.sync_api import sync_playwright, expect

print("===== MULTIPLE TABS AUTOMATION =====")

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        slow_mo=500
    )

    # Create browser context
    context = browser.new_context()

    # ---------------------------------------
    # STEP 1: Open first tab
    # ---------------------------------------

    page1 = context.new_page()

    page1.goto("https://the-internet.herokuapp.com/windows")

    print("\nStep 1: First tab opened")
    print("Tab 1 URL:", page1.url)
    print("Tab 1 Title:", page1.title())

    page1.wait_for_timeout(2000)

    # ---------------------------------------
    # STEP 2: Count currently open tabs
    # ---------------------------------------

    print("\nStep 2: Currently open tabs")

    print("Total tabs:", len(context.pages))

    # ---------------------------------------
    # STEP 3: Open second tab using popup
    # ---------------------------------------

    print("\nStep 3: Opening second tab")

    with page1.expect_popup() as popup_info:

        page1.get_by_role(
            "link",
            name="Click Here"
        ).click()

    page2 = popup_info.value

    page2.wait_for_load_state()

    print("Second tab opened successfully!")

    print("Tab 2 URL:", page2.url)
    print("Tab 2 Title:", page2.title())

    page2.wait_for_timeout(2000)

    # ---------------------------------------
    # STEP 4: Count all open tabs
    # ---------------------------------------

    print("\nStep 4: Counting open tabs")

    print("Total tabs:", len(context.pages))

    for index, tab in enumerate(context.pages):

        print(f"\nTab number: {index + 1}")
        print("URL:", tab.url)
        print("Title:", tab.title())

    # ---------------------------------------
    # STEP 5: Switch to first tab
    # ---------------------------------------

    print("\nStep 5: Switching to first tab")

    page1.bring_to_front()

    print("First tab is now in foreground")

    page1.wait_for_timeout(2000)

    # ---------------------------------------
    # STEP 6: Switch to second tab
    # ---------------------------------------

    print("\nStep 6: Switching to second tab")

    page2.bring_to_front()

    print("Second tab is now in foreground")

    page2.wait_for_timeout(2000)

    # Verify second tab content
    expect(
        page2.get_by_role("heading", name="New Window")
    ).to_be_visible()

    print("Second tab content verified!")

    # ---------------------------------------
    # STEP 7: Close second tab
    # ---------------------------------------

    print("\nStep 7: Closing second tab")

    page2.close()

    print("Second tab closed successfully")

    print("Remaining tabs:", len(context.pages))

    # ---------------------------------------
    # STEP 8: Verify first tab is still open
    # ---------------------------------------

    print("\nStep 8: Verify first tab")

    expect(
        page1.get_by_role("heading", name="Opening a new window")
    ).to_be_visible()

    print("First tab is still open!")

    page1.bring_to_front()

    page1.wait_for_timeout(5000)

    # ---------------------------------------
    # CLOSE BROWSER
    # ---------------------------------------
    context.close()
    browser.close()

    print("\n===== EXECUTION COMPLETED =====")
