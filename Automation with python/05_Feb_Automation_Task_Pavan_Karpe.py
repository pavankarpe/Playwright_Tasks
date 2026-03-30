from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:

        print("STEP 1: Launch Chromium browser (default)")
        browser = p.chromium.launch()
        print("Chromium browser launched")
        browser.close()
        print("Browser closed\n")

        print("STEP 2: Launch browser in headed mode")
        browser_headed = p.chromium.launch(headless=False)
        print("Headed browser launched")
        browser_headed.close()
        print("Headed browser closed\n")

        print("STEP 3: Launch browser with options (slow_mo & arguments)")
        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000,
            args=["--start-maximized"]
        )

        print("Browser with options launched\n")

        print("STEP 4: Create browser context")
        context = browser.new_context(
          no_viewport=True)
        print("Browser context created\n")

        print("STEP 5: Open new page using context")
        page = context.new_page()
        print("New page opened\n")

       #page.set_viewport_size({"width": 1920, "height": 1080})
        print("STEP 6: Navigate to test URL")
        test_url = "https://www.Flipkart.com"
        page.goto(test_url)
        print("Navigated to:", test_url, "\n")

        print("STEP 7: Print required details")
        print("Browser name :", browser.browser_type.name)
        print("Current URL  :", page.url)
        print("Page title   :", page.title(), "\n")

        print("STEP 8: Close browser properly")
        context.close()
        browser.close()
        print("Browser closed successfully")

if __name__ == "__main__":
    main()
