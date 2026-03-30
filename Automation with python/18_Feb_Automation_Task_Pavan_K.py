#Task 1:

from playwright.sync_api import sync_playwright
def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/login")

        # Username & Password using getByLabel
        page.get_by_label("Username").fill("tomsmith")
        page.get_by_label("Password").fill("SuperSecretPassword!")

        # Login button using getByRole
        page.get_by_role("button", name="Login").click()

        # Validation message using getByText
        success_msg = page.get_by_text("You logged into a secure area!")
        assert success_msg.is_visible()

        print("✅ Login successful")

        browser.close()
test_login()

#=====================================================================================================================
#Task 2 :
def test_form_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False,slow_mo = 500,
        args = ["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        # Number input page
        page.goto("https://the-internet.herokuapp.com/inputs")

        # Correct locator (no placeholder on this page)
        page.get_by_role("spinbutton").fill("123")

        # Checkbox page
        page.goto("https://the-internet.herokuapp.com/checkboxes")

        # Select checkbox using getByRole
        checkbox = page.get_by_role("checkbox").first
        checkbox.check()

        # Validation
        assert checkbox.is_checked()
        assert page.get_by_text("Checkboxes").is_visible()

        print("✅ Form handled successfully")

        page.wait_for_timeout(5000)
        browser.close()

# ✅ MUST be outside
test_form_handling()

#=====================================================================================================================
#Task 3:

def test_table_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=300,
            args=["--start-maximized"]
        )
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        #page = browser.new_page()

        page.goto(
            "https://the-internet.herokuapp.com/tables",
            wait_until="networkidle"
        )

        # ✅ WAIT until table is visible
        page.get_by_role("table").first.wait_for()

        # Get all rows
        rows = page.get_by_role("row")

        # Filter specific row
        doe_row = rows.filter(has_text="Doe")

        print("Doe row count:", doe_row.count())

        # Click link inside that row
        doe_row.get_by_role("link", name="edit").click()

        page.wait_for_timeout(5000)
        browser.close()

test_table_handling()
#====================================================================================================================







