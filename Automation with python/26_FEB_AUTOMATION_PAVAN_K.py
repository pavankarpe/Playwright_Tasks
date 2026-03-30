'''from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()

    page.goto("https://demoqa.com/login")

    # Use specific IDs to avoid "Strict mode violation" (multiple elements found)
    page.locator("#userName").fill("dummyUser")
    page.locator("#password").fill("dummyPassword")

    # Better: Use the ID or get_by_role for more robust testing
    page.locator("#login").click()
    # OR: page.get_by_role("button", name="Login").click()

    # Instead of a hard timeout, wait for a specific state (like the logout button appearing)
    # page.wait_for_selector("#submit") # This is the 'Log out' button ID on DemoQA

    page.wait_for_timeout(3000)
    browser.close()
#======================================================================================================================

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Navigating to a demo site with varied attributes
    page.goto("https://demoqa.com/text-box")

    # 1. Attribute equals: input[type='text']
    # Locates the Full Name field
    full_name = page.locator("input[type='text']").first
    full_name.fill("Testing Selectors")

    # 2. Attribute contains: button[class*='btn']
    # Matches 'btn btn-primary', 'btn-secondary', etc.
    submit_btn = page.locator("button[class*='btn']")
    print(f"Button Text: {submit_btn.get_by_text('Submit').inner_text()}")

    # 3. Attribute starts with: a[href^='https']
    # Finds the first secure link on the page
    secure_link = page.locator("a[href^='https']").first
    print(f"Secure Link Found: {secure_link.get_attribute('href')}")

    # 4. Attribute ends with: img[alt$='logo']
    # Note: DemoQA might not have this specific alt,
    # but this is the syntax for an image ending in 'logo'
    try:
        logo = page.locator("img[alt$='logo']").first
        print("Logo located successfully via suffix.")
    except:
        print("No image ending with 'logo' found on this specific page.")

    # 5. Take Screenshot
    page.screenshot(path="advanced_selectors.png")
    print("Screenshot saved as 'advanced_selectors.png'")

    browser.close()
#=======================================================================================================================
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()

    page.goto("https://demoqa.com/text-box")

    # -----------------------------
    # 1️⃣ Direct Child Selector (>)
    # Select input that is direct child of a div
    direct_child_inputs = page.locator("div > input")
    print("Direct child inputs count:", direct_child_inputs.count())

    # -----------------------------
    # 2️⃣ Descendant Selector (space)
    # Select span elements inside div (at any level)
    descendant_spans = page.locator("div span")
    print("Descendant span count:", descendant_spans.count())

    # -----------------------------
    # 3️⃣ Click a child element inside specific section
    # Example: Click submit button inside form div
    page.locator("form div > button").click()

    page.wait_for_timeout(3000)
    browser.close()
#==================================================================================================================

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()

    page.goto("https://demoqa.com/text-box")

    # -----------------------------
    # 1️⃣ Adjacent sibling selector (+)
    # Select input that comes immediately after label
    page.locator("label + input").first.fill("Adjacent Sibling Text")

    # -----------------------------
    # 2️⃣ General sibling selector (~)
    # Select input that appears after label (not necessarily immediate)
    page.locator("label ~ input").first.fill("General Sibling Text")

    page.wait_for_timeout(3000)
    browser.close()'''
#=====================================================================================================================
#Example 1 – Click 2nd Menu Item
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()

    page.goto("https://demoqa.com")

    # Click 2nd card using nth-child
    page.locator("div.category-cards > div:nth-child(2)").click()

    page.wait_for_timeout(3000)
    browser.close()
#=====================================================================================================================
#Example 2 – Print 3rd Row from Table
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/tables")

    # Get text of 3rd row
    third_row = page.locator("table#table1 tbody tr:nth-child(3)")
    print("Third Row Text:", third_row.inner_text())

    browser.close()
#=======================================================================================================================
#Task : 6
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/login")

    # Locate parent section
    form_section = page.locator("div.login")

    # Chain locator to find child input
    username_input = form_section.locator("input[type='text']")
    username_input.fill("tomsmith")

    browser.close()
#=======================================================================================================================
#Task :7

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://the-internet.herokuapp.com/login")

    # --- Login using CSS only ---
    page.locator("input#username").fill("tomsmith")
    page.locator("input#password").fill("SuperSecretPassword!")
    page.locator("button[type='submit']").click()

    # --- Validate successful login ---
    success_message = page.locator("div.flash.success")
    assert success_message.is_visible()
    print("Login Successful!")

    # --- Screenshot ---
    page.screenshot(path="login_success.png")

    # --- Logout ---
    page.locator("a.button.secondary.radius").click()

    # --- Invalid Login Case ---
    page.locator("input#username").fill("wronguser")
    page.locator("input#password").fill("wrongpass")
    page.locator("button[type='submit']").click()

    error_message = page.locator("div.flash.error")
    assert error_message.is_visible()
    print("Invalid login handled!")

    page.wait_for_timeout(3000)
    browser.close()
#=======================================================================================================================