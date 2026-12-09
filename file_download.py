
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

print("===== FILE DOWNLOAD AUTOMATION =====")

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Create downloads folder
DOWNLOAD_DIR = BASE_DIR / "downloads"
DOWNLOAD_DIR.mkdir(exist_ok=True)

with sync_playwright() as p:

    # Launch browser
    browser = p.chromium.launch(
        headless=False,
        slow_mo=500
    )

    page = browser.new_page()

    # Open download practice website
    page.goto("https://the-internet.herokuapp.com/download")

    print("Step 1: Website opened")
    page.wait_for_timeout(2000)

    # Locate available download links
    download_links = page.locator("#content a")

    print("Step 2: Available files:", download_links.count())

    # Select the first download link
    first_file = download_links.nth(6)

    # Get the filename from the link
    print("Step 3: Selected file:", first_file.inner_text())

    # Wait for download event and click the link
    with page.expect_download() as download_info:
        first_file.click()

    download = download_info.value

    # Get suggested filename
    filename = download.suggested_filename

    print("Step 4: Download started")
    print("Suggested filename:", filename)

    # Get temporary download path
    temp_path = download.path()

    print("Step 5: Temporary download path:", temp_path)

    # Save file into our downloads folder
    saved_path = DOWNLOAD_DIR / filename
    download.save_as(str(saved_path))

    print("Step 6: File saved:", saved_path)

    # Verify downloaded file
    assert saved_path.exists(), "Downloaded file does not exist!"

    print("Step 7: File exists:", saved_path.exists())
    print("File size:", saved_path.stat().st_size, "bytes")

    assert saved_path.stat().st_size > 0, "Downloaded file is empty!"

    print("SUCCESS: File downloaded and verified!")

    # Keep browser open for 10 seconds
    page.wait_for_timeout(10000)

    browser.close()
