import asyncio
from playwright.async_api import async_playwright

async def scrape_google_reviews(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto(url, timeout=60000)

        # Step 1: Click the "Reviews" tab by class + text
        try:
            await page.locator("div.Gpq6kf.NlVald:has-text('Reviews')").click()
            await page.wait_for_timeout(3000)
            print("✅ Clicked Reviews tab.")
        except Exception as e:
            print("⚠ Could not click Reviews tab:", e)
            await browser.close()
            return []

        # Step 2: Scroll inside the reviews container
        scrollable = page.locator('div[aria-label="Reviews"]')
        last_height = 0
        for _ in range(50):
            await scrollable.evaluate("(el) => el.scrollBy(0, el.scrollHeight)")
            await page.wait_for_timeout(1000)
            new_height = await scrollable.evaluate("(el) => el.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

        # Step 3: Expand all "More" buttons
        more_buttons = page.locator('button:has-text("More")')
        count = await more_buttons.count()
        for i in range(count):
            try:
                await more_buttons.nth(i).click()
            except:
                pass
        await page.wait_for_timeout(1000)

        # Step 4: Extract review text
        reviews = await page.locator('span[jscontroller="wiI7pd"]').all_inner_texts()

        print(f"✅ Scraped {len(reviews)} reviews.")
        await browser.close()
        return reviews


if __name__ == "__main__":
    url = "https://www.google.com/maps/place/?q=place_id:ChIJ-1dhmiVZ4joRGUSviLLrDIw"
    reviews = asyncio.run(scrape_google_reviews(url))

    for r in reviews[:5]:
        print("-", r)
