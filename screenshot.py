
from pathlib import Path
from playwright.sync_api import sync_playwright

print("===== PLAYWRIGHT SCREENSHOT AUTOMATION =====")

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Create screenshots folder
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)
    
with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        slow_mo=500
    )

    page = browser.new_page(
        viewport={"width": 1280, "height": 800}
    )

    # Open website
    page.goto("https://the-internet.herokuapp.com/")

    print("\nStep 1: Website opened")
    page.wait_for_timeout(2000)

    # --------------------------------------------------
    # METHOD 1: BASIC PAGE SCREENSHOT
    # --------------------------------------------------

    print("\nMETHOD 1: Basic Page Screenshot")

    page.screenshot(
        path=str(SCREENSHOT_DIR / "01_basic_screenshot.png")
    )

    print("Basic screenshot captured successfully!")

    page.wait_for_timeout(1500)

    # --------------------------------------------------
    # METHOD 2: FULL PAGE SCREENSHOT
    # --------------------------------------------------

    print("\nMETHOD 2: Full Page Screenshot")

    page.screenshot(
        path=str(SCREENSHOT_DIR / "02_full_page_screenshot.png"),
        full_page=True
    )

    print("Full page screenshot captured successfully!")

    page.wait_for_timeout(1500)

    # --------------------------------------------------
    # METHOD 3: ELEMENT SCREENSHOT
    # --------------------------------------------------

    print("\nMETHOD 3: Element Screenshot")

    heading = page.locator("h1")

    heading.screenshot(
        path=str(SCREENSHOT_DIR / "03_element_screenshot.png")
    )

    print("Heading element screenshot captured!")

    page.wait_for_timeout(1500)

    # --------------------------------------------------
    # METHOD 4: SPECIFIC REGION SCREENSHOT
    # --------------------------------------------------

    print("\nMETHOD 4: Specific Region Screenshot")

    page.screenshot(
        path=str(SCREENSHOT_DIR / "04_region_screenshot.png"),
        clip={
            "x": 100,
            "y": 100,
            "width": 600,
            "height": 300
        }
    )

    print("Specific region screenshot captured!")

    page.wait_for_timeout(1500)

    # --------------------------------------------------
    # METHOD 5: PNG FORMAT SCREENSHOT
    # --------------------------------------------------

    print("\nMETHOD 5: PNG Format Screenshot")

    page.screenshot(
        path=str(SCREENSHOT_DIR / "05_png_screenshot.png"),
        type="png"
    )

    print("PNG screenshot captured!")

    page.wait_for_timeout(1500)

    # --------------------------------------------------
    # METHOD 6: JPEG FORMAT SCREENSHOT
    # --------------------------------------------------

    print("\nMETHOD 6: JPEG Format Screenshot")

    page.screenshot(
        path=str(SCREENSHOT_DIR / "06_jpeg_screenshot.jpeg"),
        type="jpeg",
        quality=80
    )

    print("JPEG screenshot captured!")

    page.wait_for_timeout(1500)

    # --------------------------------------------------
    # METHOD 7: SCREENSHOT WITHOUT ANIMATIONS
    # --------------------------------------------------

    print("\nMETHOD 7: Screenshot Without Animations")

    page.screenshot(
        path=str(SCREENSHOT_DIR / "07_no_animations.png"),
        animations="disabled"
    )

    print("Screenshot without animations captured!")

    page.wait_for_timeout(1500)

    # --------------------------------------------------
    # METHOD 8: SCREENSHOT WITH CARET HIDDEN
    # --------------------------------------------------

    print("\nMETHOD 8: Screenshot With Caret Hidden")

    page.screenshot(
        path=str(SCREENSHOT_DIR / "08_caret_hidden.png"),
        caret="hide"
    )

    print("Screenshot with caret hidden captured!")

    page.wait_for_timeout(1500)

    # --------------------------------------------------
    # VERIFY ALL SCREENSHOTS
    # --------------------------------------------------

    print("\n===== SCREENSHOT VERIFICATION =====")

    screenshot_files = list(SCREENSHOT_DIR.iterdir())

    for file in screenshot_files:

        if file.is_file():
            print(
                f"{file.name} -> "
                f"{'Exists' if file.exists() else 'Missing'}"
            )

    print("\nTotal screenshot files:", len(screenshot_files))

    print("\nAll screenshot operations completed!")

    # Keep browser open for observation
    page.wait_for_timeout(10000)

    browser.close()
