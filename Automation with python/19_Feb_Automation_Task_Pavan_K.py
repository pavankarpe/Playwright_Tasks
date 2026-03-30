from playwright.sync_api import sync_playwright

def test_login_css_only():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://the-internet.herokuapp.com/login")

        # Username using ID selector
        page.locator("#username").fill("tomsmith")

        # Password using attribute selector
        page.locator("input[type='password']").fill("SuperSecretPassword!")

        # Login button using class selector
        page.locator("button.radius").click()

        # Validate success message using tag + class
        success_msg = page.locator("div.flash.success")

        assert success_msg.is_visible()

        browser.close()
test_login_css_only()