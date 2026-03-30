#=======================================================
from playwright.sync_api import sync_playwright
import time


# Task 2: Reusable Function
def select_bootstrap_dropdown(page, dropdown_locator, option_text):        # Resusable func
    """
    Clicks the dropdown, waits for options, and selects the provided text via XPath.
    """
    # Click the dropdown
    page.locator(dropdown_locator).click()                 # locator click on dropdown

    # Task 1 Requirement: Handle using XPath
    # We use a relative XPath to find the option inside the menu           # dynamic xpath
    option_xpath = f"//div[contains(@id,'react-select') and text()='{option_text}']"   # react-select id find div & match text option

    # Wait for the option to be visible before clicking
    page.wait_for_selector(option_xpath, state="visible")

    # Capture screenshot of the OPEN dropdown for your report
    page.screenshot(path="dropdown_options_visible.png")

    page.locator(option_xpath).click()
    print(f"Selected option via function = {option_text}")


def run():
    with sync_playwright() as p:
        # Launch browser (headless=False so you can see it working)
        browser = p.chromium.launch(headless=False, slow_mo=800)
        page = browser.new_page()

        print("--- Step 1: Opening Demo Website ---")
        page.goto("https://demoqa.com/select-menu")
        page.screenshot(path="1_page_loaded.png")

        # Container ID for 'Select Value' dropdown
        DROPDOWN_CONTAINER = "#withOptGroup"

        print("--- Step 2: Extracting and Printing All Options ---")
        # Click to open so options appear in DOM
        page.locator(DROPDOWN_CONTAINER).click()

        # Wait for any option to appear
        page.wait_for_selector("div[id^='react-select-2-option']")

        # Task 1: Print all dropdown options using XPath
        options_locator = page.locator("//div[contains(@id,'react-select-2-option')]")
        all_options = options_locator.all_text_contents()

        print(f"Options in dropdown = {len(all_options)}")
        for opt in all_options:
            print(opt)

        # Task 1: Select option dynamically using a variable
        target_option = all_options[2]  # Dynamically picking the 3rd option
        dynamic_xpath = f"//div[contains(@id,'react-select') and text()='{target_option}']"

        page.locator(dynamic_xpath).click()
        print(f"\nSelected option = {target_option}")
        page.screenshot(path="2_first_selection_done.png")

        # --- Task 2: Using the reusable function ---
        print("\n--- Task 2: Using Reusable Function ---")
        # Using the 'Select One' dropdown (ID: #selectOne)
        select_bootstrap_dropdown(page, "#selectOne", "Dr.")

        # Final Verification Screenshot
        page.screenshot(path="3_final_execution_result.png")

        print("\nTask Complete. Screenshots saved.")
        browser.close()


if __name__ == "__main__":
    run()
