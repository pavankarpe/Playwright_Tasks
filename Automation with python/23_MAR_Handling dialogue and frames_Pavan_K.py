from playwright.sync_api import sync_playwright, expect  # Import Playwright sync API and assertions



# Part 1: Alerts Handling

def test_alerts_handling():
    """
    Task: Handle browser dialogs (Alert, Confirm, Prompt)
    Steps:
    1. Simple Alert → Accept
    2. Confirm Box → Dismiss
    3. Prompt Box → Enter text "Playwright Test" and accept
    """
    # Launch Playwright in a context manager
    with sync_playwright() as p:
        # Launch Chromium browser (headless=False so you can see it, slow_mo=500 for 0.5s delay for visual clarity)
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()  # Open a new tab

        # Open the demo alerts page
        page.goto("https://demo.automationtesting.in/Alerts.html")


        # 1 SIMPLE ALERT----------------------

        # Listen for the alert dialog, accept it automatically, and print the message
        page.once("dialog", lambda dialog: dialog.accept() or print(f"Alert accepted: {dialog.message}"))
        page.locator("//a[text()='Alert with OK ']").click()   # Click the tab for simple alert
        page.locator("//div[@id='OKTab']/button").click()      # Click the button to trigger the alert


        # 2 CONFIRM BOX-------------------------------

        # Listen for the confirm dialog, dismiss it automatically, and print the message
        page.once("dialog", lambda dialog: dialog.dismiss() or print(f"Confirm dismissed: {dialog.message}"))
        page.locator("//a[text()='Alert with OK & Cancel ']").click()  # Switch to Confirm tab
        page.locator("//div[@id='CancelTab']/button").click()           # Click button to trigger confirm

        # Validate the result text shown on page after dismiss
        result_text = page.locator("#demo").text_content()  # Get the text content from result element
        print("Confirm Result Text:", result_text)          # Print result to console
        assert "Cancel" in result_text                      # Check that dismissal was successful


        # 3 PROMPT BOX

        # Listen for prompt dialog, enter text "Playwright Test", accept it, and print dialog message
        page.once("dialog", lambda dialog: dialog.accept("Playwright Test") or print(f"Prompt accepted: {dialog.message}"))
        page.locator("//a[text()='Alert with Textbox ']").click()  # Switch to Prompt tab
        page.locator("//div[@id='Textbox']/button").click()         # Click button to trigger prompt

        # Validate that the entered text appears on page
        prompt_result = page.locator("#demo1").text_content()      # Get result text
        print("Prompt Result:", prompt_result)                     # Print it
        assert "Playwright Test" in prompt_result                  # Ensure the text matches

        # Close the browser
        browser.close()



# Part 2: Frame Handling-------------------------

def test_frame_handling():
    """
    Task: Handle iframe elements
    Steps:
    1. Single iframe → Enter text and validate
    2. Nested iframe → Enter text in inner frame and validate
    """
    with sync_playwright() as p:
        # Launch Chromium browser
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()  # Open a new tab

        # Open demo frames page
        page.goto("https://demo.automationtesting.in/Frames.html")


        # 1 SINGLE IFRAME-----------------------------

        single_tab = page.get_by_text("Single Iframe", exact=True)   # Find the "Single Iframe" tab by its text
        expect(single_tab).to_be_visible(timeout=5000)               # Wait until the tab is visible
        single_tab.click()                                           # Click to activate tab

        # Access the iframe and its input element
        frame_element = page.frame_locator("#singleframe")           # Locate the iframe using CSS selector
        input_box = frame_element.locator("input[type='text']")      # Locate input element inside iframe
        input_box.fill("Playwright Frame Test")                      # Enter text into input

        # Validate the input text
        expect(input_box).to_have_value("Playwright Frame Test")     # Assert the input has correct value
        print("Single iframe input text validated successfully.")    # Log success


        # 2 NESTED IFRAME---------------------

        nested_tab = page.get_by_text("Iframe with in an Iframe", exact=True)  # Find nested iframe tab
        expect(nested_tab).to_be_visible(timeout=5000)                         # Wait until visible
        nested_tab.click()                                                     # Click to activate nested iframe tab

        # Locate outer and inner iframes
        outer_frame = page.frame_locator("iframe[src='MultipleFrames.html']")  # Outer iframe
        inner_frame = outer_frame.frame_locator("iframe[src='SingleFrame.html']")  # Inner iframe

        # Locate input inside inner iframe and fill text
        inner_input = inner_frame.locator("input[type='text']")
        inner_input.fill("Nested Frame Test")                               # Enter text
        expect(inner_input).to_have_value("Nested Frame Test")              # Validate text
        print("Nested iframe input text validated successfully.")           # Log success

        # Close browser
        browser.close()


# =========================
# Main execution
# =========================
if __name__ == "__main__":
    # Run alerts test first
    test_alerts_handling()

    # Run frames test next
    test_frame_handling()