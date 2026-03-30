from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # -------------------------------
    # Part 1: Hover Action (DemoQA)
    # -------------------------------
    page.goto("https://demoqa.com/tool-tips")       #Open tooltip page

    hover_btn = page.locator("#toolTipButton")      #locate button and perform hover action
    hover_btn.hover()

    tooltip = page.locator(".tooltip-inner")        #validate tooltip appears after hover
    expect(tooltip).to_be_visible()                 #Assertion

    # Screenshot
    page.screenshot(path="hover_action.png")        #capture screenshots

    print("✅ Hover action successful")

    # -------------------------------
    # Part 2: Double Click (DemoQA)
    # -------------------------------
    page.goto("https://demoqa.com/buttons")              #navigate to button page

    dbl_btn = page.locator("#doubleClickBtn")               #locate double click button and perform action
    dbl_btn.dblclick()

    dbl_msg = page.locator("#doubleClickMessage")                #validate message appears after double click
    expect(dbl_msg).to_be_visible()                                  #Assertions

    # Screenshot
    page.screenshot(path="double_click.png")                        #Capture screenshot

    print("✅ Double click successful")

    # -------------------------------
    # Part 3: Right Click (DemoQA)
    # -------------------------------
    right_btn = page.locator("#rightClickBtn")                       #locate right click button and perform context click
    right_btn.click(button="right")

    right_msg = page.locator("#rightClickMessage")                   #Validate message appears after right click
    expect(right_msg).to_be_visible()                                  #Assertion

    # Screenshot
    page.screenshot(path="right_click.png")                  #Capture screenshot

    print("✅ Right click successful")

    # -------------------------------
    # Part 4: Drag and Drop (Stable Site)
    # -------------------------------
    page.goto("https://crossbrowsertesting.github.io/drag-and-drop.html")            #open reliable drag-drop website

    source = page.locator("#draggable")       #locate draggable and droppable target element
    target = page.locator("#droppable")

    source.drag_to(target)                 #perform drag - drop action

    expect(target).to_have_text("Dropped!")                         #Assertions

    # Screenshot
    page.screenshot(path="drag_and_drop.png")       #capture screenshot

    print("✅ Drag and Drop successful")

    browser.close()                #close browser after execution