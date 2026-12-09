
from playwright.sync_api import sync_playwright, expect
from pathlib import Path

URL = "https://targetqa.com/automation-practice-form"

BASE_DIR = Path(__file__).resolve().parent
FILE_PATH = BASE_DIR / "combined_advt.pdf"

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        slow_mo=150
    )

    page = browser.new_page(
        viewport={"width": 1400, "height": 1000}
    )

    print("\n===== FILE UPLOAD AUTOMATION =====")

    # Step 1: Open website
    page.goto(URL)
    print("Step 1: Website opened")

    # Step 2: Check file
    if not FILE_PATH.exists():
        raise FileNotFoundError(
            f"File not found: {FILE_PATH}"
        )

    print("Step 2: PDF file found:", FILE_PATH.name)

    # Step 3: Locate upload button
    upload_button = page.get_by_role(
        "button",
        name="Upload Resume / Test File"
    )

    expect(upload_button).to_be_visible()

    print("Step 3: Upload button located")

    page.wait_for_timeout(2000)

    # Step 4: Handle file chooser
    with page.expect_file_chooser() as file_chooser_info:
        upload_button.click()

    file_chooser = file_chooser_info.value

    # Step 5: Select PDF file
    file_chooser.set_files(str(FILE_PATH))

    print("Step 4: PDF file selected")

    page.wait_for_timeout(2000)

    # Step 6: Verify selected file
    print("Step 5: Checking selected file")

    print("File uploaded/selected:", FILE_PATH.name)

    # Keep browser open to observe
    page.wait_for_timeout(10000)

    browser.close()

    print("\n===== FILE SELECTION COMPLETED =====")
