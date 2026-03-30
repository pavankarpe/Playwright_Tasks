from playwright.sync_api import sync_playwright, expect

# ---------------------------------------------------------
# Utility Function: Read Table Data
# ---------------------------------------------------------
def read_table(page):
    rows = page.locator("table tbody tr")
    cols = page.locator("table thead th")

    row_count = rows.count()
    col_count = cols.count()

    print(f"Total Rows: {row_count}")
    print(f"Total Columns: {col_count}")

    # Print all data
    for i in range(row_count):
        row = rows.nth(i).locator("td")
        row_data = [row.nth(j).inner_text() for j in range(col_count)]
        print(f"Row {i+1}: {row_data}")

    return row_count, col_count


# ---------------------------------------------------------
# Fetch Specific Row & Column
# ---------------------------------------------------------
def fetch_specific(page):
    rows = page.locator("table tbody tr")

    # 3rd Row
    third_row = rows.nth(2).locator("td")
    print("\n3rd Row Data:")
    print([third_row.nth(i).inner_text() for i in range(third_row.count())])

    # Example: 2nd Column (Name column)
    print("\nName Column Data:")
    for i in range(rows.count()):
        print(rows.nth(i).locator("td").nth(1).inner_text())


# ---------------------------------------------------------
# Search Value in Current Page
# ---------------------------------------------------------
def search_in_page(page, value):
    rows = page.locator("table tbody tr")

    for i in range(rows.count()):
        row = rows.nth(i)
        text = row.inner_text()

        if value.lower() in text.lower():
            print(f"✅ Found '{value}' in row {i+1}")
            print(row.inner_text())
            return True

    return False


# ---------------------------------------------------------
# Handle Pagination + Extract Data
# ---------------------------------------------------------
def handle_pagination(page):
    page_count = page.locator("a.paginate_button").count() - 2
    print(f"\nTotal Pages: {page_count}")

    for p in range(page_count):
        print(f"\n--- Page {p+1} ---")

        read_table(page)

        next_btn = page.locator("a.paginate_button.next")

        if "disabled" not in next_btn.get_attribute("class"):
            next_btn.click()
            page.wait_for_timeout(2000)


# ---------------------------------------------------------
# Search Across Pagination
# ---------------------------------------------------------
def search_across_pages(page, value):
    page_number = 1

    while True:
        print(f"\nChecking Page {page_number}")

        found = search_in_page(page, value)

        if found:
            print(f"🎯 Found on Page {page_number}")
            break

        next_btn = page.locator("a.paginate_button.next")

        if "disabled" in next_btn.get_attribute("class"):
            print("❌ Value not found in any page")
            break

        next_btn.click()
        page.wait_for_timeout(2000)
        page_number += 1


# ---------------------------------------------------------
# MAIN FUNCTION
# ---------------------------------------------------------
def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://datatables.net/examples/data_sources/ajax")

        # Wait for table
        page.wait_for_selector("table")

        print("\n===== TASK 1: Dynamic Table =====")
        read_table(page)

        print("\n===== Fetch Specific Data =====")
        fetch_specific(page)

        print("\n===== TASK 2: Search in Table =====")
        if not search_in_page(page, "Tokyo"):
            print("❌ Value not found on first page")

        print("\n===== TASK 3: Pagination =====")
        handle_pagination(page)

        print("\n===== TASK 4: Search Across Pages =====")
        search_across_pages(page, "Tokyo")

        browser.close()


# Run Script
run()