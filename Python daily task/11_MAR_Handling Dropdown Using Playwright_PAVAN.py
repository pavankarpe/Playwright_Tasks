from playwright.sync_api import sync_playwright, expect


# ============================================================
#  REUSABLE FUNCTION (Challenge Task)
# ============================================================
def select_dropdown_option(page, locator: str, value: str):
    """
    Reusable function to select a dropdown option by value.

    Args:
        page     : Playwright page object
        locator  : CSS selector or XPath of the dropdown element
        value    : The 'value' attribute of the option to select
    """
    dropdown = page.locator(locator)                  #page.locator() = element find
    dropdown.select_option(value=value)                #select_option = dropdown option select
    print(f"  [select_dropdown_option] Selected value='{value}' on locator '{locator}'")


# ============================================================
#  MAIN AUTOMATION SCRIPT
# ============================================================
def run():                                             #main automation function
    with sync_playwright() as p:

        # ── Open browser (headless=False so you can see it run) ──
        browser = p.chromium.launch(headless=False, slow_mo=800)
        page = browser.new_page()

        # ── Navigate to the dropdown page ──
        url = "https://the-internet.herokuapp.com/dropdown"
        page.goto(url)
        print("\n" + "=" * 60)
        print("  Playwright Dropdown Automation — the-internet.herokuapp")
        print("=" * 60)
        print(f"  Navigated to: {url}\n")

        # ── Dropdown locator ──
        DROPDOWN = "#dropdown"

        # ────────────────────────────────────────────────────────
        # TASK 5 — Print All Dropdown Options  (done first so we
        #          know what values/labels are available)
        # ────────────────────────────────────────────────────────
        print("─" * 60)
        print("  TASK 5 : Print All Dropdown Options")
        print("─" * 60)

        all_options = page.locator(f"{DROPDOWN} option").all_text_contents()            #inside dropdown all options
        # Remove blank placeholder if present
        all_options_clean = [opt.strip() for opt in all_options if opt.strip()]            #strip() = extra space remove
        print(f"  Available options: {' | '.join(all_options_clean)}\n")

        # ────────────────────────────────────────────────────────
        # TASK 1 — Select Option by VALUE
        # ────────────────────────────────────────────────────────
        print("─" * 60)
        print("  TASK 1 : Select Dropdown Option by VALUE")
        print("─" * 60)

        page.locator(DROPDOWN).select_option(value="1")
        selected = page.locator(DROPDOWN).input_value()                #inside dropdown selected value return
        print(f"  Selected by value='1'  →  Current value = '{selected}'")
        print(f"  Confirmation: Option 1 selected successfully \n")

        # ────────────────────────────────────────────────────────
        # TASK 2 — Select Option by VISIBLE TEXT (label)
        # ────────────────────────────────────────────────────────
        print("─" * 60)
        print("  TASK 2 : Select Dropdown Option by VISIBLE TEXT (label)")
        print("─" * 60)

        page.locator(DROPDOWN).select_option(label="Option 2")
        selected_text = page.locator(DROPDOWN).evaluate(
            "el => el.options[el.selectedIndex].text"          #with the help of js run we selected option we get text
        )
        print(f"  Selected by label='Option 2'  →  Visible text = '{selected_text}'")
        print(f"  Confirmation: Option 2 selected by label successfully \n")

        # ────────────────────────────────────────────────────────
        # TASK 3 — Select Option by INDEX
        # ────────────────────────────────────────────────────────
        print("─" * 60)
        print("  TASK 3 : Select Dropdown Option by INDEX")
        print("─" * 60)

        # index=1 → first real option (index=0 is the placeholder)
        page.locator(DROPDOWN).select_option(index=1)
        selected_by_index = page.locator(DROPDOWN).evaluate(
            "el => el.options[el.selectedIndex].text"
        )
        print(f"  Selected by index=1  →  Selected option = '{selected_by_index}'")
        print(f"  Confirmation: Option selected by index successfully \n")

        # ────────────────────────────────────────────────────────
        # TASK 4 — Validate Selected Dropdown Option (Assertion)
        # ────────────────────────────────────────────────────────
        print("─" * 60)
        print("  TASK 4 : Validate Selected Dropdown Option")
        print("─" * 60)

        # Select Option 1 first
        page.locator(DROPDOWN).select_option(value="1")         # dropdown positon use select

        # Assert that the dropdown value is "1"
        expect(page.locator(DROPDOWN)).to_have_value("1")
        print("  Selected Option 1 (value='1')")
        print("  Assertion PASSED: expect(dropdown).to_have_value('1') \n")

        # ────────────────────────────────────────────────────────
        # CHALLENGE TASK — Using the reusable function
        # ────────────────────────────────────────────────────────
        print("─" * 60)
        print("  CHALLENGE TASK : Using reusable select_dropdown_option()")
        print("─" * 60)

        select_dropdown_option(page, DROPDOWN, "2")
        expect(page.locator(DROPDOWN)).to_have_value("2")      # Assertion validation
        print("  Assertion PASSED: reusable function selected value='2' correctly \n")

        # ── Final summary ──
        print("=" * 60)
        print("  ALL TASKS COMPLETED SUCCESSFULLY 🎉")
        print("=" * 60)
        print("""
  SUMMARY — How Dropdown was Handled
  ------------------------------------
  • Website  : https://the-internet.herokuapp.com/dropdown
  • Element  : <select id="dropdown"> — Static HTML dropdown
  • Method   : select_option() from Playwright

  Task 1 → select_option(value="1")       — by value attribute
  Task 2 → select_option(label="Option 2") — by visible text
  Task 3 → select_option(index=1)          — by position index
  Task 4 → expect().to_have_value("1")     — assertion/validation
  Task 5 → all_text_contents()             — captured all options
  Challenge → reusable function created and used successfully
        """)

        browser.close()


# ── Entry point ──
if __name__ == "__main__":
    run()