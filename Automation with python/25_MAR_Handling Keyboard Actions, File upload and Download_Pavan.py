'''from playwright.sync_api import sync_playwright, expect
import os

def test_keyboard_actions(page):
    """
    Part 1: Keyboard Actions
    """
    page.goto("https://demoqa.com/text-box")

    # Fill Full Name
    page.fill("#userName", "Pavan Karpe")

    # Select All and Copy (Ctrl + A, Ctrl + C)
    page.click("#userName")
    page.keyboard.press("Control+A")
    page.keyboard.press("Control+C")

    # Move to Current Address and Paste (Ctrl + V)
    page.click("#currentAddress")
    page.keyboard.press("Control+V")

    # Validate copied text
    expect(page.locator("#currentAddress")).to_have_value("Pavan Karpe")

    # Press TAB to move to next field
    page.keyboard.press("Tab")

    # Fill Email and press Enter
    page.fill("#userEmail", "pavan@test.com")
    page.keyboard.press("Enter")


def test_file_upload(page):
    """
    Part 2: File Upload
    """
    page.goto("https://demoqa.com/upload-download")

    # Create a sample file to upload
    file_path = os.path.abspath("sample.txt")
    with open(file_path, "w") as f:
        f.write("This is test file")

    # Upload file
    page.set_input_files("#uploadFile", file_path)

    # Validate uploaded file name
    expect(page.locator("#uploadedFilePath")).to_contain_text("sample.txt")


def test_file_download(page):
    """
    Part 3: File Download
    """
    page.goto("https://demoqa.com/upload-download")

    # Handle download
    with page.expect_download() as download_info:
        page.click("#downloadButton")

    download = download_info.value

    # Save file locally
    download_path = os.path.abspath("downloaded_file.png")
    download.save_as(download_path)

    # Validate file downloaded
    assert os.path.exists(download_path), "Download failed!"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        context = browser.new_context()
        page = context.new_page()

        # Run all parts
        test_keyboard_actions(page)
        test_file_upload(page)
        test_file_download(page)

        print("✅ All tasks executed successfully!")

        browser.close()


if __name__ == "__main__":
    main()'''

#===========================

import os  # OS module → file path, file exist check ke liye

from playwright.sync_api import sync_playwright, expect  # Playwright sync API + assertions


#KEYBOARD HANDLING TEST----------------------------------------
def test_keyboard_handling():
    with sync_playwright() as p:  # Playwright start (browser control begin)

        browser = p.chromium.launch(headless=False, slow_mo=3000)
        page = browser.new_page()
        print("Running keyboardhandling test...")
        page.goto("https://demoqa.com/text-box")
        # goto() → given URL open karta hai

        page.fill("#userName", "Kunal")
        # fill() → input field me text dalta hai (clear + type)

        page.keyboard.press("Tab")
        # keyboard.press() → keyboard key press (Tab = next field)

        page.fill("#userEmail", "Kun@gmail.com")

        page.keyboard.press("Tab")

        page.fill("#currentAddress", "aaaaaaaaaaaaa aaaaaaabbbbbbbbbbbbb bbbbbbbbbbbb")

        page.press("#currentAddress", "Control+A")
        # press(selector, key) → specific element pe key press
        # Control+A → select all text

        page.press("#currentAddress", "Control+C")
        # Control+C → copy selected text

        page.keyboard.press("Tab")
        # next field (permanent address)

        page.keyboard.press("Control+V")
        # paste copied text

        expect(page.locator("#permanentAddress")).to_have_value(
            "aaaaaaaaaaaaa aaaaaaabbbbbbbbbbbbb bbbbbbbbbbbb"
        )
        # expect() → assertion (validation)
        # to_have_value() → check input field value
        print("Keyboard Handling Passed")

        page.keyboard.press("Enter")
        # Enter → form submit

        page.wait_for_timeout(3000)
        # wait_for_timeout() → hard wait (3 sec)

        browser.close()
        # browser band karna


# FILE UPLOAD TEST-----------------------
def test_fileupload():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=3000)
        page = browser.new_page()

        print("Running File Upload test...")

        page.goto("https://demoqa.com/upload-download")

        file_path = os.path.abspath("sample.txt")
        # abspath() → full file path deta hai

        if not os.path.exists(file_path):
            # exists() → check file exist karti hai ya nahi

            with open(file_path, "w") as f:
                f.write("Test file for upload")
            # agar file nahi hai → create file

        page.set_input_files("#uploadFile", file_path)
        # set_input_files() → file upload karta hai
        # IMPORTANT: ye OS popup handle nahi karta (direct upload)

        expect(page.locator("#uploadedFilePath")).to_contain_text("sample.txt")
        # to_contain_text() → check uploaded file name UI pe dikh raha hai

        print("File Upload Passed")

        browser.close()


#  FILE DOWNLOAD TEST-------------------------

def test_file_download():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=3000)
        page = browser.new_page()

        print("Running File Download test...")

        page.goto("https://demoqa.com/upload-download")

        # Start download listener
        with page.expect_download() as download_info:
            # expect_download() → download start hone ka wait karta hai

            page.click("#downloadButton")
            # click() → button click (download trigger)

        download = download_info.value
        # value → actual download object

        download_path = os.path.join(os.getcwd(), download.suggested_filename)
        # getcwd() → current folder path
        # suggested_filename → original download file name
        # join() → proper file path banata hai

        download.save_as(download_path)
        # save_as() → file ko desired location pe save karta hai

        assert os.path.exists(download_path), "File not downloaded"
        # assert → validation
        # check file system me file exist karti hai

        assert "sampleFile" in download.suggested_filename
        # check filename correct hai

        print(f"File Download Passed: {download.suggested_filename}")

        browser.close()