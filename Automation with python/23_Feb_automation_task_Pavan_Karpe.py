#Task 1: Basic CSS Selectors


from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo = 500,
    args = ["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/login")

    # ID selector
    page.locator("#username").fill("tomsmith")

    # Attribute selector
    page.locator('[type="password"]').fill("SuperSecretPassword!")

    # Tag selector
    heading_text = page.locator("h2").text_content()
    print("Page Heading:", heading_text)

    # Class selector
    page.locator(".radius").click()

    browser.close()
#======================================================================================================================

#Task 2: Advanced CSS Selectors
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo= 500,
    args = ["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/login")

    # Partial attribute selector
    page.locator('[id*="user"]').fill("tomsmith")

    # Descendant selector
    page.locator("form input#password").fill("SuperSecretPassword!")

    # Direct child selector
    page.locator("form button.radius").click()
    # Multiple class selector
    flash_msg = page.locator(".flash.success")

    # nth-child selector (for practice)
    text = page.locator("div.row:nth-of-type(1)").text_content()
    print(text)

    browser.close()
#==============================================================================================
#Task 3: Login Form Automation
# Username
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo= 500,
    args = ["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/login")

    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.locator("button.radius").click()

    msg = page.locator("#flash").text_content()
    print(msg)

    browser.close()   # ✅ LAST line inside block
#=====================================================================================================================
#Task 4: negative scenario
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo= 500,
    args = ["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/login")

    page.locator("#username").fill("wronguser")
    page.locator("#password").fill("wrongpass")
    page.locator("button.radius").click()

    print(page.locator("#flash").text_content())

    browser.close()