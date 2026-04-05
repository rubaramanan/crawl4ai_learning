# from crawl4ai import Crawler
import asyncio
import time

from playwright.async_api import async_playwright


async def scrape_google_reviews(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # headless=True can be detected
        page = await browser.new_page()

        # Go to restaurant's Google Maps reviews page
        time.sleep(2)
        print("Loading page...")
        await page.goto(url, timeout=60000)
        print("Page loaded")

        # Click on "All reviews" button if needed
        print("Clicking reviews...")
        try:
            all_reviews_button = page.locator("div.Gpq6kf.NlVald:has-text('Reviews')")

            if await all_reviews_button.count() > 0:
                await all_reviews_button.click()
                await page.wait_for_timeout(3000)  # wait for reviews to load
        except Exception as e:
            print("Could not click 'All reviews' button:", e)

        print("Clicking reviews done...")

        # Scroll to load more reviews
        await scroll_page(page)

        print("Clicking more...")
        # Step 3: Expand all "More" buttons
        more_buttons = page.locator('button.w8nwRe.kyuRq')
        count = await more_buttons.count()
        print(f"more button count: {count}")
        for i in range(count):
            print(f"processing {i+1} th more button")
            try:
                await more_buttons.nth(i).click()
            except:
                pass
        await page.wait_for_timeout(1000)
        print("Clicking more done...")
        # try:
        #     time.sleep(2)
        #     # await page.click('div["Gpq6kf.NlVald"]')
        #     review_html_elements = page.locator("div.Gpq6kf.NlVald")
        #     # Wait for the element to be loaded and visible on the page
        #     await review_html_elements.first.wait_for(state="visible")
        #     time.sleep(2)
        #     print(review_html_elements)
        #
        # except:
        #     pass



        # Extract review text
        reviews = await page.locator('span[jscontroller="wiI7pd"]').all_inner_texts()

        await browser.close()
        return reviews


async def scroll_page(page):
    print("Scroling reviews...")
    last_height = 0
    for _ in range(50):  # adjust depending on number of reviews
        await page.mouse.wheel(0, 3000)
        await page.wait_for_timeout(2000)  # let reviews load
        new_height = await page.evaluate("document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height
    print("Scroling reviews done...")


if __name__ == "__main__":
    url = "https://www.google.com/maps/place/?q=place_id:ChIJNf5ERfLx4joRaVlXl0Uk8ic"
    reviews = asyncio.run(scrape_google_reviews(url))
    print(f"Scraped {len(reviews)} reviews")
    for r in reviews[:5]:
        print("-", r)
