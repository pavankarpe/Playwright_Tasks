# 04 Feb Automation task
#------------------------------------------------------------------------------------
from playwright.sync_api import sync_playwright

def verify_browser_and_page_operations():

    print("Test Case Name : Verify Browser & Page Operations")

    with sync_playwright() as p:           # P gives access to all browser, this is mandatory boilerplate in playwright

        # Launch Chromium browser in headed mode with slow motion and arguments
        browser = p.chromium.launch(                      #p.chromium - select Chromium browser
            headless=False,                               # browser UI is visible
             slow_mo=1000,                                #add 1 sec delay between action
            args=["--start-maximized"]                    # open browser window maximized
        )

        print("Browser        : Chromium")

        # Create browser context with no viewport to support maximize
        context = browser.new_context(viewport=None)     # disable playwright default viewport, allow full windows size

        # Create a new page
        page = context.new_page()                      # open new bowser page action like click, type, goto happen

        # Maximize window
        page.set_viewport_size({"width": 1920, "height": 1080})  # Maximize the browser window

        # Navigate to test URL
        test_url = "https://facebook.com"
        page.goto(test_url)

        # Fetch current URL
        current_url = page.url
        print("URL            :", current_url)

        # Fetch page title
        page_title = page.title()
        print("Title          :", page_title)

        # Fetch and print viewport size (proof of maximize)
        viewport_size = page.viewport_size
        print("Viewport Size  :", viewport_size)    # return current viewport size to verify screen size configuration

        # Refresh the page
        page.reload()

        print("Status         : PASS")

        # Close browser
        browser.close()


# Function call
verify_browser_and_page_operations()

