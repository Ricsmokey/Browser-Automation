from playwright.sync_api import sync_playwright
from datetime import datetime
import time

url = "https://www.rightmove.co.uk/"

def call_automate():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url)

        # Accept cookies if it pops up
        try:
            page.click("button#onetrust-accept-btn-handler", timeout=5000)
        except TimeoutError:
            pass

        # Click search box and type "London" into the search box
        page.wait_for_selector("#ta_searchInput", timeout=10000)
        page.click("#ta_searchInput")
        page.fill("#ta_searchInput", "London", delay=100)
        time.sleep(2)

        # Click the first suggestion that shows up
        page.keyboard.press("ArrowDown")
        time.sleep(0.5)
        page.keyboard.press("Enter")
        time.sleep(1.5)

        # Navigate to the search button and press Enter
        page.keyboard.press("Tab")
        time.sleep(0.5)
        page.keyboard.press("Enter")
        time.sleep(2)


        page.get_by_role("button", name="Search properties").wait_for(timeout=10000)
        page.get_by_role("button", name="Search properties").click()
        time.sleep(2)

    
        page.wait_for_selector('[class*="PropertyAddress_address"]', timeout=15000)

        # Gently scroll down over 5 seconds
        for _ in range(5):
            page.mouse.wheel(0, 500)
            time.sleep(0.2)

        # Get first 10 titles and prices
        titles = page.query_selector_all('[class*="PropertyAddress_address"]')
        prices = page.query_selector_all('[class*="PropertyPrice_price"]')

        listings = []
        for i in range(10):
            title = titles[i].inner_text().strip()
            price = prices[i].inner_text().strip()
            listings.append({"title": title, "price": price})
            print(f"Title: {title}, Price: {price}")

        # Save screenshot
        page.screenshot(path="listings.png", full_page=True)
        print("Screenshot saved as listings.png")

        # Save report text file
        with open("report.txt", "w", encoding="utf-8") as f:
            f.write(f"Timestamp: {datetime.now()}\n")
            f.write(f"Listings found: {len(listings)}\n\n")
            for i, item in enumerate(listings, 1):
                f.write(f"{i}. {item['title']} — {item['price']}\n")
        print("Report saved as report.txt")

        browser.close()
    

call_automate()
