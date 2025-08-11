import os
from dotenv import load_dotenv

load_dotenv()
EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

def login_and_go_to_inbox(p):
    browser = p.chromium.launch(headless=False)  # Headless=False so you see the browser
    context = browser.new_context()
    page = context.new_page()

    print("[INFO] Opening Hostinger Webmail login page...")
    page.goto("https://mail.hostinger.com/?_task=login")

    # Wait for email input
    page.wait_for_selector('input[name="_user"]', timeout=15000)

    # Fill credentials
    print("[INFO] Entering email...")
    page.fill('input[name="_user"]', EMAIL)

    print("[INFO] Entering password...")
    page.fill('input[name="_pass"]', PASSWORD)

    # Click login button
    print("[INFO] Clicking login button...")
    page.click('button[type="submit"]')

    # Wait for inbox
    print("[INFO] Waiting for inbox dashboard...")
    page.wait_for_selector('#mailboxlist', timeout=20000)

    print("[SUCCESS] Logged in and inbox loaded!")

    return browser, page
