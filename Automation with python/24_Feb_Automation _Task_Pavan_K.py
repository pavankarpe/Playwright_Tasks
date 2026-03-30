
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    # ==================================================
    # PART 1: Basic CSS Selectors (Login Page)
    # ==================================================
    page.goto("https://www.saucedemo.com/")

    # Wait until page is fully loaded
    page.wait_for_load_state("networkidle")

    username_field = page.locator('[data-test="username"]')
    password_field = page.locator('[data-test="password"]')
    login_button = page.locator("#login-button")

    # Ensure elements are ready
    username_field.wait_for(state="visible")
    password_field.wait_for(state="visible")

    # Clear and fill explicitly
    username_field.click()
    username_field.fill("standard_user")

    password_field.click()
    password_field.fill("secret_sauce")

    # Small pause (real-world stability)
    page.wait_for_timeout(500)

    login_button.click()

    # =========================
    # PART 2: Products Page
    # =========================

    page.wait_for_url("**/inventory.html")

    all_products = page.locator(".inventory_list .inventory_item")
    print("Total products:", all_products.count())

    second_product_add_cart = page.locator(
        ".inventory_list > .inventory_item:nth-child(2) button"
    )
    second_product_add_cart.click()

    page.wait_for_timeout(4000)



    # ==================================================
    # PART 2: Advanced CSS Selectors (Dashboard / Products)
    # ==================================================

    # 1. Select all product cards (Descendant selector)
    all_products = page.locator(".inventory_list .inventory_item")

    # 2. Select first product using :first-child
    first_product = page.locator(".inventory_list > .inventory_item:first-child")

    # 3. Select last product using :last-child
    last_product = page.locator(".inventory_list > .inventory_item:last-child")

    # 4. Select 2nd product using :nth-child()
    second_product = page.locator(".inventory_list > .inventory_item:nth-child(2)")

    # 5. Select Add to Cart button inside 2nd product
    add_to_cart_second_product = page.locator(
        ".inventory_list > .inventory_item:nth-child(2) button"
    )

    # Click Add to Cart
    add_to_cart_second_product.click()

    # ==================================================
    # PART 3: Attribute & Partial Matching Selectors
    # ==================================================

    # Select input fields with type attribute
    text_inputs = page.locator('input[type="text"]')
    password_inputs = page.locator('input[type="password"]')

    # Select button containing "login" in class (contains selector)
    login_related_button = page.locator('[class*="login"]')

    # Select all buttons starting with "btn"
    all_buttons = page.locator('button[class^="btn"]')

    page.wait_for_timeout(4000)
    browser.close()