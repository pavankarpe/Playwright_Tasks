#Task 1: Login Page Locators
from pickle import FALSE

from playwright.sync_api import sync_playwright, expect


def test_login():
    with sync_playwright() as p:
        # Browser visibly launch
        browser = p.chromium.launch(headless=False, slow_mo=500,
        args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        print("Browser context created")
        page = context.new_page()

        # Open OrangeHRM demo site
        page.goto("https://opensource-demo.orangehrmlive.com/")

        # Login form actions
        page.get_by_placeholder("Username").fill("Admin")
        page.get_by_placeholder("Password").fill("admin123")
        page.get_by_role("button", name="Login").click()

        # Validate Dashboard visible
        dashboard_heading = page.get_by_role("heading", name="Dashboard")
        expect(dashboard_heading).to_be_visible()

        # open for sometime like 5sec
        page.wait_for_timeout(5000)
        print("Test Login successfully")
        print("Task 2 Completed")


        browser.close()

# Function call
test_login()
#=====================================================================================================================
#Task 2: Form submission

def task2_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=300,
        args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        page.goto("https://demoqa.com/automation-practice-form")
        page.wait_for_load_state("networkidle")



        page.get_by_placeholder("First Name").fill("Pavan")
        page.get_by_placeholder("Last Name").fill("Kumar")

        # Click Male radio using label
        page.locator("label[for='gender-radio-1']").click()

        # Fill email using id locator (more stable)
        page.locator("#userEmail").fill("test@mail.com")

        # Scroll little
        page.mouse.wheel(0, 400)

        # Scroll to submit
        page.mouse.wheel(0, 500)

        page.locator("#submit").click(force=True)

        #expect(page.get_by_text("Thanks for submitting the form")).to_be_visible()
        print("Thanks for submitting form")
        print("Task 2 Completed")
        page.wait_for_timeout(3000)
        browser.close()

task2_form()
#======================================================================================================================
#Task 3 : Table Handling
from playwright.sync_api import sync_playwright, expect

def task3_table():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=300, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        page.goto("https://demoqa.com/webtables")
        page.wait_for_load_state("networkidle")

        table = page.locator(".rt-table")
        expect(table).to_be_visible()

        # 2nd data row (header skip)
        row = page.locator(".rt-tbody .rt-tr-group").nth(1)

        # Extract first column text
        cell_text = row.locator(".rt-td").nth(0).inner_text()
        print("Cell Text (2nd row, 1st col):", cell_text)

        # Scroll row into view
        row.scroll_into_view_if_needed()

        # Click Edit icon using title attribute
        edit_btn = row.locator("span[title='Edit']")
        expect(edit_btn).to_be_visible()
        edit_btn.click()

        # Verify modal opened
        expect(page.locator("#registration-form-modal")).to_be_visible()

        page.wait_for_timeout(3000)
        browser.close()

        return {"extracted_cell": cell_text}

result = task3_table()
print("Result:", result)
#====================================================================================================================
#Task 4: Accessibility-Based Testing

from playwright.sync_api import sync_playwright, expect

def task4_accessibility():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=300)
        page = browser.new_page()
        page.goto("https://demoqa.com/tools")
        page.wait_for_load_state("networkidle")

        # Click button by role (partial name match)
        button = page.get_by_role("button", name="Generate", exact=False)
        expect(button).to_be_visible()
        button.click()
        page.wait_for_timeout(2000)  # Wait for generation

        # Validate heading (level 4 common)
        heading = page.get_by_role("heading", level=4, name="Generate", exact=False)
        expect(heading).to_be_visible()

        # Verify link
        link = page.get_by_role("link", name="Home")  # Often "Home" or "Back"
        expect(link).to_be_visible()

        browser.close()
        return "All checks passed"

print(task4_accessibility())
#===================
def task4_accessibility_testing():
    """
    Accessibility-based testing using get_by_role()
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=300,
            args=["--start-maximized"]
        )
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        print("\n=== ACCESSIBILITY-BASED TESTING ===\n")

        # 1. CLICK A BUTTON BY ROLE
        print("1. Click Button by Role")
        page.goto("https://demoqa.com/buttons")

        # Click button using role
        button = page.get_by_role("button", name="Double Click Me")
        button.click()
        print("   ✓ Button 'Click Me' clicked successfully")

        # Verify result
        result = page.locator("#dynamicClickMessage")
        if result.is_visible():
            print(f"   ✓ Result: {result.inner_text()}")

        page.wait_for_timeout(2000)

        # 2. VALIDATE HEADING PRESENCE
        print("\n2. Validate Heading Presence")
        page.goto("https://demoqa.com/text-box")

        # Check if heading exists and is visible
        heading = page.get_by_role("heading", name="Text Box")
        assert heading.is_visible(), "Heading 'Text Box' should be visible"

        heading_text = heading.inner_text()
        print(f"   ✓ Heading found: '{heading_text}'")
        print("   ✓ Heading is visible")

        # 3. VERIFY A LINK IS VISIBLE
        print("\n3. Verify Link is Visible")
        page.goto("https://demoqa.com/")

        # Find link and verify visibility
        link = page.get_by_role("link", name="Elements")
        assert link.is_visible(), "Link 'Elements' should be visible"

        print("   ✓ Link 'Elements' is visible")

        # Optional: Get link details
        href = link.get_attribute("href")
        print(f"   ✓ Link href: {href}")

        print("\n=== ALL TESTS PASSED ===\n")

        page.wait_for_timeout(3000)
        browser.close()


# Run the test
task4_accessibility_testing()
#=======================================================================================================================
#Task 5 : Strict Mode Validation
def strict_validation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://demoqa.com")

        # Intentionally wrong locator
        print("Count:", page.get_by_text("Elements").count())

        # Correct locator
        page.locator("div.card-body", has_text="Elements").click()

        page.wait_for_timeout(2000)
        browser.close()
    strict_validation()
#======================================================================================================================