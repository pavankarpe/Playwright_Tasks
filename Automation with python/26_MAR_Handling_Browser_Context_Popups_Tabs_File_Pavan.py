from playwright.sync_api import sync_playwright, expect
import os


# -------------------------------
# Utility: Screenshot Function
# -------------------------------
def take_screenshot(page, name):
    # Create folder if not exists
    os.makedirs("screenshots", exist_ok=True)
    page.screenshot(path=f"screenshots/{name}.png")


# -------------------------------
# Part 1: Browser Context (Multiple Users)
# -------------------------------
def test_browser_context(playwright):
    browser = playwright.chromium.launch(headless=False)

    context1 = browser.new_context()
    context2 = browser.new_context()

    page1 = context1.new_page()
    page2 = context2.new_page()

    page1.goto("https://demoqa.com/text-box")
    page2.goto("https://demoqa.com/text-box")

    # Actions
    page1.fill("#userName", "User One")
    take_screenshot(page1, "context1_user")

    page2.fill("#userName", "User Two")
    take_screenshot(page2, "context2_user")

    # Validation
    expect(page1.locator("#userName")).to_have_value("User One")
    expect(page2.locator("#userName")).to_have_value("User Two")

    take_screenshot(page1, "context1_validation")
    take_screenshot(page2, "context2_validation")

    print("✅ Browser Context टेस्ट पास")

    context1.close()
    context2.close()
    browser.close()


# -------------------------------
# Part 2: Handle Popup Window
# -------------------------------
def test_popup_handling(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://demoqa.com/browser-windows")

    # Capture popup
    with context.expect_page() as popup_info:
        page.click("#windowButton")

    popup = popup_info.value
    popup.wait_for_load_state()

    take_screenshot(popup, "popup_opened")

    # Validation
    expect(popup).to_have_url("https://demoqa.com/sample")
    expect(popup.locator("#sampleHeading")).to_have_text("This is a sample page")

    take_screenshot(popup, "popup_validation")

    print("✅ Popup handling टेस्ट पास")

    browser.close()


# -------------------------------
# Part 3: Handle Multiple Tabs
# -------------------------------
def test_multiple_tabs(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()

    page1 = context.new_page()
    page1.goto("https://the-internet.herokuapp.com/windows")

    # Open new tab
    with context.expect_page() as new_tab_info:
        page1.click("text=Click Here")

    page2 = new_tab_info.value
    page2.wait_for_load_state()

    take_screenshot(page2, "new_tab_opened")

    # Validation
    expect(page2).to_have_url("https://the-internet.herokuapp.com/windows/new")
    expect(page2.locator("h3")).to_have_text("New Window")

    take_screenshot(page2, "new_tab_validation")

    # Switch back to first tab
    take_screenshot(page1, "back_to_first_tab")

    print("✅ Multiple Tabs टेस्ट पास")

    browser.close()


# -------------------------------
# Main Execution
# -------------------------------
def main():
    with sync_playwright() as playwright:
        print("🚀 Starting Tests...\n")

        test_browser_context(playwright)
        test_popup_handling(playwright)
        test_multiple_tabs(playwright)

        print("\n🎉 All Tests Executed Successfully!")


if __name__ == "__main__":
    main()