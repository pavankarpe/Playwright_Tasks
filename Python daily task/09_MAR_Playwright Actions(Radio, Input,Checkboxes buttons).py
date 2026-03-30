"""
Task 4: Combined Form Automation
URL 1: https://demoqa.com/text-box
URL 2: https://demoqa.com/radio-button
URL 3: https://demoqa.com/checkbox
"""

from playwright.sync_api import sync_playwright, expect


# -----------------------------------------------------------------------------
# Task 1 — Text Box
# -----------------------------------------------------------------------------
def fill_text_box(page):
    page.goto("https://demoqa.com/text-box")
    print("\n[TEXT BOX] Navigated")

    page.get_by_placeholder("Full Name").fill("QA Automation Tester")
    page.get_by_placeholder("name@example.com").fill("qatester@test.com")
    page.get_by_placeholder("Current Address").fill("Pune Maharashtra")
    page.locator("#permanentAddress").fill("India")
    page.get_by_role("button", name="Submit").click()
    print("   Submitted form")

    # Scope inside #output to avoid duplicate-ID strict mode errors
    output = page.locator("#output")
    expect(output).to_be_visible()
    expect(output.locator("#name")).to_contain_text("QA Automation Tester")
    expect(output.locator("#email")).to_contain_text("qatester@test.com")
    expect(output.locator("#currentAddress")).to_contain_text("Pune Maharashtra")
    expect(output.locator("#permanentAddress")).to_contain_text("India")
    print("   [PASS] Text Box")


# -----------------------------------------------------------------------------
# Task 2 — Radio Button
# -----------------------------------------------------------------------------
def select_radio_button(page):
    page.goto("https://demoqa.com/radio-button")
    print("\n[RADIO BUTTON] Navigated")

    # The <input> is hidden; click the visible <label> text instead
    page.get_by_text("Yes", exact=True).click()
    expect(page.locator(".mt-3")).to_contain_text("You have selected Yes")
    print("   [PASS] Radio Button")


# -----------------------------------------------------------------------------
# Task 3 — Checkbox
# -----------------------------------------------------------------------------
def select_checkbox(page):
    page.locator("li.rct-node").first.wait_for(state="visible")
    print("Page loaded — Home node visible")

    # Step 2: Click the [+] expand arrow (first button inside the first li node)
    # force=True bypasses the GoDaddy ad banner that overlaps the tree area
    expand_btn = page.locator("li.rct-node").first.locator("button").first
    expand_btn.scroll_into_view_if_needed()
    expand_btn.click(force=True)

    # Wait for Desktop to confirm tree is expanded
    page.locator("span.rct-title", has_text="Desktop").wait_for(state="visible")
    print("Expanded Home node — Desktop, Documents, Downloads now visible")

    # Steps 3-5: Click each item's title span to check it
    # force=True is needed because the ad may still partially overlap
    page.locator("span.rct-title", has_text="Desktop").click(force=True)
    print("Selected Desktop")

    page.locator("span.rct-title", has_text="Documents").click(force=True)
    print("Selected Documents")

    page.locator("span.rct-title", has_text="Downloads").click(force=True)
    print("Selected Downloads")

    # Step 6: Assert all three appear in result panel
    result = page.locator("#result")
    expect(result).to_be_visible()
    expect(result).to_contain_text("desktop")
    expect(result).to_contain_text("documents")
    expect(result).to_contain_text("downloads")
    print("PASSED: All checkboxes verified in result!")



# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
def test_combined_automation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("=" * 50)
        print("  COMBINED AUTOMATION — START")
        print("=" * 50)

        fill_text_box(page)
        select_radio_button(page)
        select_checkbox(page)

        print("\n" + "=" * 50)
        print("  ALL TASKS PASSED")
        print("=" * 50)

        browser.close()


if __name__ == "__main__":
    test_combined_automation()