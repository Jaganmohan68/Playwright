
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://targetqa.com/automation-practice-form")

    print("\n===== JAVASCRIPT DIALOG HANDLING =====")

    # ==========================================
    # 1. JAVASCRIPT ALERT
    # ==========================================

    print("\n1. Handling JavaScript Alert")

    def handle_alert(dialog):
        print("Alert type:", dialog.type)
        print("Alert message:", dialog.message)

        page.wait_for_timeout(3000)

        print("Clicking OK on Alert")
        dialog.accept()

    page.once("dialog", handle_alert)

    page.get_by_role(
        "button",
        name="Trigger JS Alert",
        exact=True
    ).click()

    print("Alert handled successfully!")

    page.wait_for_timeout(3000)

    # ==========================================
    # 2. JAVASCRIPT CONFIRM - ACCEPT
    # ==========================================

    print("\n2. Handling Confirm - Accept")

    def handle_confirm(dialog):
        print("Confirm type:", dialog.type)
        print("Confirm message:", dialog.message)

        page.wait_for_timeout(3000)

        print("Clicking OK on Confirm")
        dialog.accept()

    page.once("dialog", handle_confirm)

    page.get_by_role(
        "button",
        name="Trigger Confirm",
        exact=True
    ).click()

    print("Confirm accepted successfully!")

    page.wait_for_timeout(3000)

    # ==========================================
    # 3. JAVASCRIPT CONFIRM - DISMISS
    # ==========================================

    print("\n3. Handling Confirm - Dismiss")

    def dismiss_confirm(dialog):
        print("Confirm message:", dialog.message)

        page.wait_for_timeout(3000)

        print("Clicking Cancel on Confirm")
        dialog.dismiss()

    page.once("dialog", dismiss_confirm)

    page.get_by_role(
        "button",
        name="Trigger Confirm",
        exact=True
    ).click()

    print("Confirm dismissed successfully!")

    page.wait_for_timeout(3000)

    # ==========================================
    # 4. JAVASCRIPT PROMPT
    # ==========================================

    print("\n4. Handling JavaScript Prompt")

    def handle_prompt(dialog):
        print("Prompt type:", dialog.type)
        print("Prompt message:", dialog.message)

        page.wait_for_timeout(3000)

        print("Entering text: Jagan Mohan")
        dialog.accept("Jagan Mohan")

    page.once("dialog", handle_prompt)

    page.get_by_role(
        "button",
        name="Trigger Prompt",
        exact=True
    ).click()

    print("Prompt handled successfully!")

    page.wait_for_timeout(3000)

    # ==========================================
    # FINAL RESULT
    # ==========================================

    print("\n===== FINAL DIALOG RESULT =====")

    result = page.locator("#dialog-result")

    print("Website result:", result.inner_text())

    print("\nAll JavaScript dialogs handled!")

    page.wait_for_timeout(10000)

    browser.close()
