#=============================

"""
Simple Playwright + Python — Date Picker Automation
Tasks: jQuery & Bootstrap Date Picker
Site: https://testautomationpractice.blogspot.com/
"""

from playwright.sync_api import sync_playwright
from datetime import datetime
from dateutil.relativedelta import relativedelta


# ══════════════════════════════════════════════
#  used by all tasks
# ══════════════════════════════════════════════

def open_calendar(page):
    """Click the datepicker input and wait for the popup to appear."""
    page.locator("#datepicker").click()                                #click on input field
    page.wait_for_selector("#ui-datepicker-div", state="visible")       #wait until calendar popup is visible


def navigate_calendar(page, target_month, target_year):
    """Click Next/Prev until the calendar shows the correct month and year."""
    while True:
        header = page.locator(".ui-datepicker-title").inner_text().strip()      #get current month + year text
        current = datetime.strptime(header, "%B %Y")                     #convrt text into datetime object

        if current.month == target_month and current.year == target_year:        # stop when correct month/year reached
            break

        if (target_year * 12 + target_month) > (current.year * 12 + current.month):     #compare dates
            page.locator(".ui-datepicker-next").click()                                #go to next month
        else:
            page.locator(".ui-datepicker-prev").click()                               #go to prev month


def click_day(page, day):
    """Click the matching day number in the calendar table."""
    all_days = page.locator(".ui-datepicker-calendar td a")                         # get all clickable dates
    for i in range(all_days.count()):
        if all_days.nth(i).inner_text().strip() == str(day):                       #match req day
            all_days.nth(i).click()                                                #click that date
            return


def go_to_site(page):
    """Navigate to the practice site fresh."""
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_load_state("networkidle")


# ══════════════════════════════════════════════
#  TASK 1 — Select fixed date: 15 August 2025
# ══════════════════════════════════════════════

def task1(page):
    print("\n--- Task 1: Select 15 August 2025 ---")

    go_to_site(page)
    open_calendar(page)
    navigate_calendar(page, 8, 2025)
    click_day(page, 15)

    value = page.locator("#datepicker").input_value()                                  #get selected value
    print(f"  Date selected : {value}")
    print(f"  Status        : {'PASS' if value == '08/15/2025' else 'FAIL'}")         #validate result = PASS/FAIL


# ══════════════════════════════════════════════
#  TASK 2 — Select date 6 months from today
# ══════════════════════════════════════════════

def task2(page):
    print("\n--- Task 2: Select date 6 months from today ---")

    future = datetime.today() + relativedelta(months=6)                #calculate future date
    print(f"  Target date   : {future.strftime('%d %B %Y')}")          #format date for printing

    go_to_site(page)
    open_calendar(page)
    navigate_calendar(page, future.month, future.year)
    click_day(page, future.day)

    value = page.locator("#datepicker").input_value()                  ##get selected value
    expected = future.strftime("%m/%d/%Y")                             #expected format for validation
    print(f"  Date selected : {value}")
    print(f"  Status        : {'PASS' if value == expected else 'FAIL'}")          #validate PASS/FAIL


# ══════════════════════════════════════════════
#  TASK 3 — Select date 1 year in the past
# ══════════════════════════════════════════════

def task3(page):
    print("\n--- Task 3: Select date 1 year in the past ---")

    past = datetime.today() - relativedelta(years=1)                           ##Get date 1 year ago
    print(f"  Target date   : {past.strftime('%d %B %Y')}")                     #format date for printing

    go_to_site(page)
    open_calendar(page)
    navigate_calendar(page, past.month, past.year)
    click_day(page, past.day)

    value = page.locator("#datepicker").input_value()                              #get selected value
    expected = past.strftime("%m/%d/%Y")                                          #expected format for validation
    print(f"  Date selected : {value}")
    print(f"  Status        : {'PASS' if value == expected else 'FAIL'}")     #validate PASS/FAIL


# ══════════════════════════════════════════════
#  TASK 4 — Date Range: select start + end date
# ══════════════════════════════════════════════

def task4(page):
    print("\n--- Task 4: Date Range Selection ---")

    start = datetime(2025, 9, 10)                       #Select start date first
    end   = datetime(2025, 9, 25)                       #Then reopen calendar and select end date

    # Fresh page load resets any leftover calendar state
    go_to_site(page)

    # ── Start date ──────────────────────────────
    print(f"  Selecting start date : {start.strftime('%d %B %Y')}")
    open_calendar(page)
    navigate_calendar(page, start.month, start.year)
    click_day(page, start.day)
    start_value = page.locator("#datepicker").input_value()                          #get selected value
    print(f"  Start date set to    : {start_value}")

    # ── End date ────────────────────────────────
    print(f"  Selecting end date   : {end.strftime('%d %B %Y')}")
    open_calendar(page)
    navigate_calendar(page, end.month, end.year)
    click_day(page, end.day)
    end_value = page.locator("#datepicker").input_value()                             #get selected value
    print(f"  End date set to      : {end_value}")

    # ── Result ──────────────────────────────────
    print(f"\n  Date Range : {start_value}  ->  {end_value}")
    ok = (start_value == start.strftime("%m/%d/%Y") and                                 #Validate both dates
          end_value   == end.strftime("%m/%d/%Y"))
    print(f"  Status     : {'PASS' if ok else 'FAIL'}")                              #validate PASS/FAIL


# ══════════════════════════════════════════════
#  TASK 5 — Edge Cases
# ══════════════════════════════════════════════

def task5(page):
    print("\n--- Task 5: Edge Cases ---")

    go_to_site(page)
    open_calendar(page)

    # ── Edge Case 1: Try clicking a disabled date ──
    disabled = page.locator(".ui-datepicker-calendar td.ui-datepicker-unselectable")            #find disable dates
    count = disabled.count()
    print(f"  Disabled dates found : {count}")

    if count > 0:
        disabled.first.click(force=True)                               #Force click (even if disable)
        is_open = page.locator("#ui-datepicker-div").is_visible()     #check if calendar still open, if open then pass behavior
        print(f"  Calendar still open  : {is_open}")
        print(f"  Status               : {'PASS (disabled date blocked)' if is_open else 'FAIL'}")       #validate PASS/FAIL
    else:
        print("  No disabled dates visible in current month")

    # Close calendar with Escape
    page.mouse.click(10, 10)
    page.wait_for_selector("#ui-datepicker-div", state="hidden")

    # ── Edge Case 2: Type an invalid date manually ──
    print("\n  Typing invalid date  : 13/40/2025")             #enter invalid date
    page.locator("#datepicker").fill("13/40/2025")
    page.locator("#datepicker").press("Tab")                   #trigger validation
    value = page.locator("#datepicker").input_value()             #check result, if same = no validation & if change =validation exits
    print(f"  Input value after    : '{value}'")
    if value == "13/40/2025":
        print("  Observation          : Input kept as-is (browser allows it, no validation)")
    else:
        print("  Observation          : Input was cleared or corrected by widget")


# ══════════════════════════════════════════════
#  MAIN — Run all 5 tasks with one browser
# ══════════════════════════════════════════════

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()

    task1(page)
    task2(page)
    task3(page)
    task4(page)
    task5(page)

    browser.close()

print("\n====== All Tasks Done ======")