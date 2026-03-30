from playwright.sync_api import sync_playwright


def tasks():
    # Start Playwright context
    with sync_playwright() as p:

        # Launch Chromium browser in visible mode
        browser = p.chromium.launch(headless=False)

        # Open a new browser tab/page
        page = browser.new_page()


        # Task 1 – Basic CSS Selectors------------------------

        # Navigate to login page
        page.goto("https://demoqa.com/login")

        # Locate username using ID selector (#id)
        page.locator("#userName").fill("dummyUser")

        # Locate password using ID selector (could also use .class if needed)
        page.locator("#password").fill("dummyPass")

        # Locate login button using tag + attribute selector
        page.locator("button[id='login']").click()

        # Wait 2 seconds to observe action
        page.wait_for_timeout(2000)


        # Task 2 – Advanced CSS Selectors-------------------------------------------

        # Reload login page
        page.goto("https://demoqa.com/login")

        # Locate textbox using attribute selector
        # input[type='text']
        page.locator("input[type='text']").fill("testuser")

        # Partial attribute match using *=
        # button[class*='btn']
        page.locator("button[class*='btn']").click()

        # Locate anchor where href starts with https (^=)
        https_link = page.locator("a[href^='https']").first

        # Print text content of first matching element
        print("First HTTPS link text:", https_link.text_content())

        # Locate image where alt ends with 'logo' ($=)
        logo_count = page.locator("img[alt$='logo']").count()
        print("Logo elements count:", logo_count)

        # Capture screenshot after performing actions
        page.screenshot(path="task2_advanced.png")


        # Task 3 – Parent & Child Selectors-------------------------------

        # Navigate to Text Box page
        page.goto("https://demoqa.com/text-box")

        # Direct child selector (>)
        # Select input that is direct child of div
        page.locator("div > input").first.fill("Direct Child Example")

        # Descendant selector (space)
        # Select span inside div (any level)
        span_count = page.locator("div span").count()
        print("Total span elements:", span_count)


        # Task 4 – Sibling Selectors

        # Adjacent sibling selector (+)
        # Select input immediately after label
        page.locator("label + input").first.fill("Adjacent Sibling")

        # General sibling selector (~)
        # Select all inputs after label (same parent)
        if page.locator("label ~ input").count() > 1:
            page.locator("label ~ input").nth(1).fill("General Sibling")


        #  Task 5 – nth-child & Index Handling---------------------------------

        # Navigate to Web Tables page
        page.goto("https://demoqa.com/webtables")

        # Click second list item using :nth-child()
        if page.locator("li:nth-child(2)").count() > 0:
            page.locator("li:nth-child(2)").first.click()

        # Capture text from third table row
        if page.locator("tr:nth-child(3)").count() > 0:
            third_row_text = page.locator("tr:nth-child(3)").first.text_content()
            print("3rd row text:", third_row_text)


        # Task 6 – Locator Chaining--------------------------------------------------------

        # Navigate back to login page
        page.goto("https://demoqa.com/login")

        # Locate parent section first
        form_section = page.locator("div.login-wrapper")

        # Chain locators to improve stability
        form_section.locator("input[type='text']").fill("chainedUser")
        form_section.locator("input[type='password']").fill("chainedPass")
        form_section.locator("button[type='button']").click()

        page.wait_for_timeout(2000)


        # Task 7 – Mini Project (Login + Logout)---------------------------------------------------

        # Navigate to login page
        page.goto("https://demoqa.com/login")

        # Enter valid credentials
        page.locator("#userName").fill("testuser")
        page.locator("#password").fill("Password123!")

        # Click login button
        page.locator("button[id='login']").click()

        # Wait for login process
        page.wait_for_timeout(3000)

        # Validate successful login
        # After login, Logout button appears with id='submit'
        if page.locator("button[id='submit']").is_visible():
            print("Login Successful")

            # Take screenshot for proof
            page.screenshot(path="login_success.png")

            # Click logout button
            page.locator("button[id='submit']").click()
            print("Logged out successfully")
        else:
            print("Login Failed")

        # Test invalid login scenario
        page.locator("#userName").fill("wrongUser")
        page.locator("#password").fill("wrongPass")
        page.locator("button[id='login']").click()

        # Validate error message visibility
        if page.locator("p[id='name']").is_visible():
            error_text = page.locator("p[id='name']").text_content()
            print("Invalid login error message:", error_text)

        # Close browser after all tasks complete
        browser.close()


# Run script
if __name__ == "__main__":
    tasks()