#Execute a mini testcase that perform multiple browser operation and validate successful execution
from playwright.sync_api import sync_playwright


def verify_browser_operations():
    test_case_name = "Verify Browser Operations"
    browser_name = "Chrome"

    print(f"Test Case Name : {test_case_name}")
    print(f"Browser        : {browser_name}")

    try:                             # Ensure test does not crash and handle failures
        with sync_playwright() as p:
            # Launch browser
            browser = p.chromium.launch(headless=False) # Launch browser
            context = browser.new_context()
            page = context.new_page()                    # Navigate to specified website

            # Open website
            page.goto("https://www.google.com")

            # Maximize window
            page.set_viewport_size({"width": 1920, "height": 1080})   # Maximize the browser window

            # Print URL and Title
            print("Current URL    :", page.url)
            print("Page Title     :", page.title())

            # Capture screenshot
            page.screenshot(path="browser_test_screenshot.png")    # capture screenshot of browser window
            print("Screenshot     : Captured successfully")

            # Close browser
            browser.close()

            print("Result         : All browser operations executed successfully")
            print("Status         : PASS")

    except Exception as e:
        print("Result         : Browser operations failed")
        print("Error          :", e)
        print("Status         : FAIL")


verify_browser_operations()
#----------------------------------------------------------------------------------------------


"""Program Flow Explanation

Browser is initialized using Playwright.

A new browser context and page are created.

Website URL is loaded in the browser.

Browser window is maximized.

Current URL and page title are fetched and printed.

Screenshot of the page is captured for validation.

Browser session is closed.

Test result and status are displayed."""