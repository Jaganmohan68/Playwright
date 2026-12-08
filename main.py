from playwright.sync_api import sync_playwright

with sync_playwright() as p:

#     browser = p.chromium.launch(headless=False)

#     page = browser.new_page()

#     page.goto("https://www.google.com")

#     print("Page Title:", page.title())

#     browser.close()


    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("http://www.flipkart.com")
    print("page_title:",page.title())

    page.goto("http://www.facebookl.com")
    print(page.title())
    browser.close()
