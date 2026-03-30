"""
test_demoqa_ddt.py - Data Driven Testing with Playwright
=========================================================
URL  : https://demoqa.com/text-box
Site : DemoQA Text Box Form

Tests are organized in 3 parts:
  Part 1 → JSON  Data Driven Testing
  Part 2 → CSV   Data Driven Testing
  Part 3 → Excel Data Driven Testing

Each part:
  ✅ Reads data from the respective file (NO hardcoding)
  ✅ Uses pytest.mark.parametrize
  ✅ Fills the form with Playwright
  ✅ Asserts the output section

Run all tests:
  pytest test_demoqa_ddt.py -v

Run only JSON tests:
  pytest test_demoqa_ddt.py -v -k "json"

Run only CSV tests:
  pytest test_demoqa_ddt.py -v -k "csv"

Run only Excel tests:
  pytest test_demoqa_ddt.py -v -k "excel"
"""

import pytest
from playwright.sync_api import expect
from utils import read_json, read_csv, read_excel, to_pytest_params

# ──────────────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────────────
URL = "https://demoqa.com/text-box"

# ──────────────────────────────────────────────────────────────────────────────
# Shared Page Action: Fill & Submit the Text Box Form
# ──────────────────────────────────────────────────────────────────────────────
def fill_and_submit_form(page, name: str, email: str, phone: str, address: str):
    """
    Navigate to demoqa.com/text-box, fill all fields, and click Submit.

    Args:
        page    : Playwright page object
        name    : Full Name to enter
        email   : Email address to enter
        phone   : Phone / Current Address (mapped to currentAddress field)
        address : Permanent Address to enter
    """
    page.goto(URL, wait_until="domcontentloaded")

    # Fill Full Name
    page.fill("#userName", name)

    # Fill Email
    page.fill("#userEmail", email)

    # Fill Current Address (we use phone as the current address value)
    page.fill("#currentAddress", phone)

    # Fill Permanent Address
    page.fill("#permanentAddress", address)

    # Scroll into view and click Submit button
    page.locator("#submit").scroll_into_view_if_needed()
    page.locator("#submit").click()


# ──────────────────────────────────────────────────────────────────────────────
# Shared Assertions: Validate Output Box
# ──────────────────────────────────────────────────────────────────────────────
def assert_output(page, name: str, email: str):
    """
    Assert that the output section displays the correct name and email.

    Args:
        page  : Playwright page object
        name  : Expected name in output
        email : Expected email in output
    """
    output_section = page.locator("#output")

    # Output section must be visible
    expect(output_section).to_be_visible()

    # Name in output should contain what we typed
    name_output = page.locator("#name")
    expect(name_output).to_contain_text(name)

    # Email in output should contain what we typed
    email_output = page.locator("#email")
    expect(email_output).to_contain_text(email)

    print(f"  ✅ Assertion Passed → Name: '{name}' | Email: '{email}'")


# ==============================================================================
# PART 1 — JSON Data Driven Testing
# ==============================================================================

# Read JSON data once at module level and convert to parametrize format
_json_data = to_pytest_params(read_json("data.json"))


@pytest.mark.parametrize("name,email,phone,address", _json_data)
def test_textbox_json(page, name, email, phone, address):
    """
    Part 1: JSON DDT
    ----------------
    Reads from test_data/data.json
    Fills the demoqa text-box form and asserts output.
    """
    print(f"\n[JSON Test] Running → Name: {name} | Email: {email}")

    # Step 1: Fill and Submit form
    fill_and_submit_form(page, name, email, phone, address)

    # Step 2: Assert output
    assert_output(page, name, email)


# ==============================================================================
# PART 2 — CSV Data Driven Testing
# ==============================================================================

# Read CSV data once at module level and convert to parametrize format
_csv_data = to_pytest_params(read_csv("data.csv"))


@pytest.mark.parametrize("name,email,phone,address", _csv_data)
def test_textbox_csv(page, name, email, phone, address):
    """
    Part 2: CSV DDT
    ---------------
    Reads from test_data/data.csv
    Fills the demoqa text-box form and asserts output.
    """
    print(f"\n[CSV Test] Running → Name: {name} | Email: {email}")

    # Step 1: Fill and Submit form
    fill_and_submit_form(page, name, email, phone, address)

    # Step 2: Assert output
    assert_output(page, name, email)


# ==============================================================================
# PART 3 — Excel Data Driven Testing
# ==============================================================================

# Read Excel data once at module level and convert to parametrize format
_excel_data = to_pytest_params(read_excel("data.xlsx", sheet_name="TestData"))


@pytest.mark.parametrize("name,email,phone,address", _excel_data)
def test_textbox_excel(page, name, email, phone, address):
    """
    Part 3: Excel DDT
    -----------------
    Reads from test_data/data.xlsx (sheet: TestData)
    Fills the demoqa text-box form and asserts output.
    """
    print(f"\n[Excel Test] Running → Name: {name} | Email: {email}")

    # Step 1: Fill and Submit form
    fill_and_submit_form(page, name, email, phone, address)

    # Step 2: Assert output
    assert_output(page, name, email)