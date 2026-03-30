# Launch Chromium
print(f"\nLaunch Chromium: ")
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com")

    print("Browser launched successfully")

    page.wait_for_timeout(5000)
    browser.close()
#-------------------------------------------------------------
# Task 2: Browser Invocation in Headed Mode
print(f"\nLaunch Chromium: ")
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Step 1: Launch browser in headed mode (visible UI)
    browser = p.chromium.launch(headless=False)

    # Step 2: Open a new page
    page = browser.new_page()

    # Step 3: Navigate to a website
    page.goto("https://www.google.com")

    print("Browser launched in headed mode")

    # Step 4: Add a short wait (5 seconds)
    page.wait_for_timeout(5000)

    # Step 5: Close the browser
    browser.close()
#-------------------------------------------------------

#Task 3: Browser Invocation in Headless Mode
print(f"\nLaunch Chromium: ")
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Step 1: Launch browser in headless mode (no UI)
    browser = p.chromium.launch(headless=True)

    # Step 2: Open a new page
    page = browser.new_page()

    # Step 3: Navigate to a website
    page.goto("https://www.google.com")

    # Step 4: Print page title
    print(f"Page Title       : {page.title()}")

    # Step 5: Close the browser
    browser.close()
#------------------------------------------------------------------

#Task 4: Browser Invocation Using Browser Context
print(f"\nLaunch Chrome: ")
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Step 1: Launch browser
    browser = p.chromium.launch(headless=False)

    # Step 2: Create a new browser context
    context = browser.new_context()

    # Step 3: Open a new page from the context
    page = context.new_page()

    # Step 4: Navigate to a URL
    page.goto("https://www.google.com")

    print("Browser launched using new context")

    # Step 5: Close context and browser
    context.close()
    browser.close()
#---------------------------------------------------------------

#Task 5: Browser Invocation with Viewport Configuration
print(f"\nLaunch Chrome: ")
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Step 1: Launch browser
    browser = p.chromium.launch(headless=False)

    # Step 2: Set custom viewport size (mobile / tablet)
    context = browser.new_context(
        viewport={"width": 375, "height": 667}  # Mobile viewport (iPhone size)
    )

    # Step 3: Open a new page
    page = context.new_page()

    # Step 4: Navigate to a website
    page.goto("https://www.google.com")

    # Step 5: Print viewport size used
    viewport_size = page.viewport_size
    print(f"Viewport Width  : {viewport_size['width']}")
    print(f"Viewport Height : {viewport_size['height']}")

    # Step 6: Close browser
    browser.close()
#------------------------------------------------------------------------

#Task 6: Browser Invocation with Slow Motion
print(f"\nLaunch Chrome: ")
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Step 1: Launch browser with slow motion enabled (milliseconds)
    browser = p.chromium.launch(
        headless=False,
        slow_mo=1000   # 1 second delay between actions
    )

    # Step 2: Create a new page
    page = browser.new_page()

    # Step 3: Navigate to a URL
    page.goto("https://www.google.com")

    print("Browser launched with slow motion enabled")

    # Step 4: Close browser
    browser.close()
#------------------------------------------------------------------

#Task 7: Browser Invocation Using Different Browsers
print(f"\nLaunch Chrome: ")
from playwright.sync_api import sync_playwright

def run_test(browser_type, browser_name):
    browser = browser_type.launch(headless=True)
    page = browser.new_page()

    page.goto("https://www.google.com")
    print(f"Browser Name     : {browser_name}")
    print("Execution Status : PASS\n")

    browser.close()

with sync_playwright() as p:
    # Chromium
    run_test(p.chromium, "Chromium")

    # Firefox
    run_test(p.firefox, "Firefox")

    # WebKit
    run_test(p.webkit, "WebKit")
#-------------------------------------------------------------------

#Task 8: Mini Test Case – Browser Invocation Comparison
print(f"\nLaunch Chrome: ")
from playwright.sync_api import sync_playwright

def launch_headed(p):
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com")
    browser.close()
    return True

def launch_headless(p):
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://www.google.com")
    browser.close()
    return True

with sync_playwright() as p:
    test_case_name = "Verify Browser Invocation Methods"
    method_1 = "Headed Mode"
    method_2 = "Headless Mode"

    result_1 = launch_headed(p)
    result_2 = launch_headless(p)

    print(f"Test Case Name : {test_case_name}\n")
    print(f"Method 1       : {method_1}")
    print(f"Method 2       : {method_2}\n")

    if result_1 and result_2:
        print("Result         : Both browsers launched successfully")
        print("Status         : PASS")
    else:
        print("Result         : Browser launch failed")
        print("Status         : FAIL")
