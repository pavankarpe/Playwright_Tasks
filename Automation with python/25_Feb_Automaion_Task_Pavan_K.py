import page
from playwright.sync_api import sync_playwright
import time

def test_saucedemo_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,   # Open visible browser
            slow_mo=500,       # Slow down actions so you can see them
            args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        # Open website
        page.goto("https://www.saucedemo.com/")

        # Enter username (ID selector)
        page.locator("#user-name").fill("standard_user")

        # Enter password (attribute selector)
        page.locator('input[name="password"]').fill("secret_sauce")

        # Click login button (ID selector)
        page.locator("#login-button").click()

        # Wait for inventory page
        page.wait_for_url("**/inventory.html")

        print("✅ Login Successful!")

        time.sleep(5)
        #browser.close()

#======================================================================================================================


        # PART 2: PRODUCT LISTING
        # -----------------------

        # Select all product cards
        products = page.locator(".inventory_item")

        # Count total products
        total_products = products.count()
        print("🛒 Total Products:", total_products)

        # Print all product names
        product_names = page.locator(".inventory_item_name")

        print("\n📦 Product List:")
        for i in range(product_names.count()):
            print(f"{i+1}.", product_names.nth(i).inner_text())

        # Select first product
        first_product = page.locator(".inventory_item:first-child")
        print("\n✅ First product selected.")

        # Select second product
        second_product = page.locator(".inventory_item:nth-child(2)")
        print("✅ Second product selected.")

        # -----------------------
        # Add 3rd product to cart
        # -----------------------
        page.locator(".inventory_item:nth-child(3) button").click()
        print("🛍 Added 3rd product to cart.")

        # Verify cart count
        cart_count = page.locator(".shopping_cart_badge").inner_text()
        print("🛒 Cart Count:", cart_count)

        assert cart_count == "1"
        print("✅ Cart verification successful!")

        time.sleep(5)
        browser.close()

    #==================================================================================================================

        # ---------------------------
        # PART 3 - Advanced Selectors
        # ---------------------------

        # 1️⃣ Starts With  [class^="btn"]
        starts_with_btn = page.locator('[class^="btn"]')
        print("🔹 Elements with class starting with 'btn':", starts_with_btn.count())

        # 2️⃣ Ends With [class$="link"]
        ends_with_link = page.locator('[class$="link"]')
        print("🔹 Elements with class ending with 'link':", ends_with_link.count())

        # 3️⃣ Contains [class*="inventory"]
        contains_inventory = page.locator('[class*="inventory"]')
        print("🔹 Elements with class containing 'inventory':", contains_inventory.count())

        # 4️⃣ Chained Selector
        add_buttons = page.locator(".inventory_item button.btn_inventory")
        print("🔹 Add-to-cart buttons found:", add_buttons.count())

        # Click first add-to-cart button using chained selector
        add_buttons.first.click()
        print("🛒 Clicked first Add to Cart button")

        # Verify cart updated
        cart_count = page.locator(".shopping_cart_badge").inner_text()
        print("🛒 Cart Count:", cart_count)

        time.sleep(5)
        browser.close()

#======================================================================================================================

        # ---------------------------
        # PART 4 - Status Filtering
        # ---------------------------

        # 1️⃣ Select only delivered orders
        delivered_orders = page.locator(".order-row.delivered")
        print("🚚 Delivered Orders:", delivered_orders.count())

        # 2️⃣ Count pending orders
        pending_orders = page.locator(".order-row.pending")
        print("⏳ Pending Orders:", pending_orders.count())

        # 3️⃣ Print cancelled order IDs
        cancelled_ids = page.locator(".order-row.cancelled .order-id")

        print("❌ Cancelled Order IDs:")
        for i in range(cancelled_ids.count()):
            print("-", cancelled_ids.nth(i).inner_text())

        time.sleep(5)
        browser.close()
test_saucedemo_login()

#======================================================================================================================

from playwright.sync_api import sync_playwright
import time

def test_real_automation_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500,
            args=["--start-maximized"]
        )

        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        # ----------------------------
        # 1️⃣ Open Website
        # ----------------------------
        page.goto("https://www.saucedemo.com/")

        # ----------------------------
        # 2️⃣ Login (CSS Selectors Only)
        # ----------------------------
        page.locator("#user-name").fill("standard_user")
        page.locator('input[name="password"]').fill("secret_sauce")
        page.locator("#login-button").click()

        page.wait_for_url("**/inventory.html")
        print("✅ Login Successful")

        # ----------------------------
        # 3️⃣ Get Cart Count Before
        # ----------------------------
        cart_badge = page.locator(".shopping_cart_badge")

        if cart_badge.count() > 0:
            cart_before = int(cart_badge.inner_text())
        else:
            cart_before = 0

        print("🛒 Cart Before:", cart_before)

        # ----------------------------
        # 4️⃣ Add 2 Products to Cart
        # ----------------------------
        page.locator(".inventory_item:nth-child(1) button").click()
        page.locator(".inventory_item:nth-child(2) button").click()

        print("🛍 Added 2 products to cart")

        # ----------------------------
        # 5️⃣ Verify Cart Count Increased
        # ----------------------------
        cart_after = int(page.locator(".shopping_cart_badge").inner_text())

        print("🛒 Cart After:", cart_after)

        assert cart_after == cart_before + 2
        print("✅ Cart Count Verification Successful")

        # ----------------------------
        # 6️⃣ Logout (CSS Only)
        # ----------------------------
        page.locator("#react-burger-menu-btn").click()
        page.wait_for_timeout(1000)   # wait for menu animation
        page.locator("#logout_sidebar_link").click()

        print("🚪 Logged Out Successfully")

        time.sleep(5)
        browser.close()

test_real_automation_flow()
