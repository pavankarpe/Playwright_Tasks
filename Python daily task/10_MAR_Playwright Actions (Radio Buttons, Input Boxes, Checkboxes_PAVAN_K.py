

from playwright.sync_api import sync_playwright, expect

def test_Input_Box_Automation():
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, slow_mo=1000)
            page = browser.new_page()

            # Navigate to Text Box page
            page.goto("https://demoqa.com/text-box")

            # Fill the form
            page.get_by_placeholder("Full Name").fill("QA Automation Tester")
            page.get_by_placeholder("name@example.com").fill("qatester@test.com")
            page.get_by_placeholder("Current Address").fill("Pune Maharashtra")

            # Submit the form
            page.get_by_role("button", name="Submit").click()

            # Assertions using only built-in locators
            expect(page.get_by_text("QA Automation Tester")).to_be_visible()
            expect(page.get_by_text("qatester@test.com")).to_be_visible()
            expect(page.get_by_text("Pune Maharashtra")).to_be_visible()

            print("Task 1 Completed")
            browser.close()


def test_radio_button():
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, slow_mo=1000)
            page = browser.new_page()

            # Navigate to Radio Button page
            page.goto("https://demoqa.com/radio-button")

            # Select 'Yes' radio button using built-in locator
            page.get_by_label("Yes").check()

            # Assertion using built-in locator
            expect(page.get_by_text("Yes")).to_be_visible()

            print("Task 2 completed")
            browser.close()


def test_checkbox():
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, slow_mo=1000)
            page = browser.new_page()

            # Navigate to Checkbox page
            page.goto("https://demoqa.com/checkbox")

            # Expand all and select 'Desktop' using built-in locators
            page.get_by_role("button", name="Expand all").click()
            page.get_by_text("Desktop").click()

            # Assertion
            expect(page.get_by_text("desktop")).to_be_visible()

            print("Task 3 completed")
            browser.close()


def test_Form_Automation():
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, slow_mo=1000)
            page = browser.new_page()

            # Open Automation Practice Form
            page.goto("https://demoqa.com/automation-practice-form")

            # Fill text fields
            page.get_by_placeholder("First Name").fill("John")
            page.get_by_placeholder("Last Name").fill("Doe")
            page.get_by_placeholder("name@example.com").fill("john@example.com")

            # Select Gender using built-in locator
            page.get_by_label("Male").check()

            # Enter Mobile Number using placeholder as built-in locator
            page.get_by_placeholder("Mobile Number").fill("9876543210")

            # Enter subject using placeholder
            page.get_by_placeholder("Subjects").fill("Maths")
            page.keyboard.press("Enter")

            # Select hobby using built-in locator
            page.get_by_label("Sports").check()

            # Fill Current Address using placeholder
            page.get_by_placeholder("Current Address").fill("Mumbai, India")

            # Select State using built-in locators
            page.get_by_placeholder("Select State").click()
            page.get_by_text("NCR").click()

            # Select City using built-in locators
            page.get_by_placeholder("Select City").click()
            page.get_by_text("Delhi").click()

            # Submit form using built-in locator
            page.get_by_role("button", name="Submit").click()

            # Assertion for submission
            expect(page.get_by_text("Thanks for submitting the form")).to_be_visible()

            print("Task 4 Completed")
            browser.close()
