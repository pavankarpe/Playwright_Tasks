from playwright.sync_api import sync_playwright, expect


def run_automation():
    with sync_playwright() as p:
        # Task 1: Launch Browser and Open Website
        browser = p.chromium.launch(headless=False, slow_mo=500,
        args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        print("Browser context created")
        page = context.new_page()
        page.goto("https://the-internet.herokuapp.com/login")

        # Verify page title
        print(f"Page Title: {page.title()}")
        assert "The Internet" in page.title()

        # Task 2: Basic XPath Usage
        # Locate username textbox
        page.locator("//input[@id='username']").fill("tomsmith")

        # Locate password
        page.locator("//*[@type='password']").fill("SuperSecretPassword!")

        # Click login button using text()
        page.locator("button[type='submit']").click()

        # Task 3: Using contains()
        # Locating the 'Logout' button with a dynamic class
        logout_btn = page.locator("//a[contains(@class, 'button')]")
        expect(logout_btn).to_be_visible()

        # Task 4: Using text()
        # (Navigating back to find a specific link by exact text)
        page.goto("https://the-internet.herokuapp.com/")
        page.locator("//a[text()='Forgot Password']").click()

        # Task 5: Using starts-with()
        # Locate element where id starts with 'content'
        content_div = page.locator("//div[starts-with(@id, 'cont')]")
        expect(content_div).to_be_visible()

        # Task 6: Using XPath Axes
        # Switching to OrangeHRM for better Label/Input relationship demo
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

        # Wait for network idle to ensure elements are loaded
        page.wait_for_selector("//label[text()='Username']")

        # Select label and then its input field using following-sibling
        # Note: In OrangeHRM, the input is often inside a div next to the label's parent
        username_field = page.locator("//label[text()='Username']/parent::div/following-sibling::div/input")
        username_field.fill("Admin")

        # Select parent element
        parent_container = page.locator("//input[@name='password']/parent::div")

        # Select second matching element (Using grouping parentheses)
        # This selects the 2nd input on the page regardless of hierarchy
        second_input = page.locator("(//input)[2]")

        print("XPath Axis tasks completed successfully.")

        # Cleanup
        browser.close()


if __name__ == "__main__":
    run_automation()