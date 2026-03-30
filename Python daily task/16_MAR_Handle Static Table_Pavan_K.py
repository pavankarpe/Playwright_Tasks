from playwright.sync_api import sync_playwright


def run_task():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # New Practice Website
        page.goto("https://practice.expandtesting.com/tables")

        # 1. Identify the Table (using Example 1)
        table = page.locator("#table1")
        rows = table.locator("tr")
        row_count = rows.count()

        # 2. Count Columns (using the header row)
        col_count = rows.nth(0).locator("th").count()
        print(f"Total Rows: {row_count}")
        print(f"Total Columns: {col_count}")

        # 3. Print All Headers
        headers = [rows.nth(0).locator("th").nth(i).inner_text() for i in range(col_count)]
        print(f"\nHeaders: {' | '.join(headers)}")

        # 4. Print Data and Value for Specific Cell (Row 3, Col 2)
        # Row 3 in the UI is Index 2. Column 2 (First Name) is Index 1.
        specific_cell = rows.nth(2).locator("td").nth(1).inner_text()
        print(f"Value at Row 3, Column 2: {specific_cell}")

        print("\nRow Data:")
        for i in range(1, row_count):
            cells = rows.nth(i).locator("td")
            row_data = [cells.nth(j).inner_text() for j in range(cells.count())]
            print(" | ".join(row_data))

        # 5. Task 2 Validation: Print records with Due amount > 50
        print("\n--- Task 2: Records with Due > 50 ---")
        for i in range(1, row_count):
            cells = rows.nth(i).locator("td")
            first_name = cells.nth(1).inner_text()
            # The 'Due' column is at index 3
            due_text = cells.nth(3).inner_text().replace('$', '')

            try:
                due_value = float(due_text)
                if due_value > 50:
                    print(f"High Balance: {first_name} owes ${due_value}")
            except ValueError:
                continue

        page.screenshot(path="table_task_execution.png", full_page=True)
        print("\nScreenshot saved as 'table_task_execution.png'")

        browser.close()


if __name__ == "__main__":
    run_task()







