import asyncio
import json
import time

from playwright.async_api import async_playwright
import csv

async def run():
    # Where to store the scraped data
    reviews = []

    async with async_playwright() as p:
        # Initialize a new Playwright instance
        browser = await p.chromium.launch(
            headless=False  # Set to True in production
        )
        context = await browser.new_context()
        page = await context.new_page()

        # The URL of the Google Maps reviews page
        url = "https://www.google.com/maps/place/?q=place_id:ChIJNf5ERfLx4joRaVlXl0Uk8ic"

        # Navigate to the target Google Maps page
        await page.goto(url)

        await click_reviews_tab(page)

        await scroll_page(page)

        await click_more(page)

        # Selecting the review HTML elements for the specific page
        print("select review section")
        review_html_elements = page.locator("div[data-review-id][jsaction]")
        # Wait for the element to be loaded and visible on the page
        await review_html_elements.first.wait_for(state="visible")
        print("select review section done")

        # Iterate over the elements and scrape data from each of them
        for review_html_element in await review_html_elements.all():
            # Scraping logic
            # user_contrib_element = review_html_element.locator("button[data-href*=\"/maps/contrib/\"]:not([aria-label])")
            # user_url = await user_contrib_element.get_attribute("data-href")
            #
            # username_element = user_contrib_element.locator("div").first
            # username = await username_element.text_content()
            # Select the "More" button and if it is present, click it
            more_element = review_html_element.locator(
                "button[aria-label=\"See more\"][jsaction*='.review.expandReview']")
            if await more_element.count() > 0:
                await more_element.click()

            time.sleep(10)

            reviewers = await review_html_element.locator('div.d4r55.fontTitleMedium').text_content()

            # stars_element = review_html_element.locator("[aria-label*=\"star\"]")
            ratings = await review_html_element.locator("span.fontBodyLarge.fzvQIb").text_content()


            # Extract the review score from the stars label
            stars = None
            for i in range(1, 6):
                if ratings and str(i) in ratings:
                    stars = i
                    break

            # Get the next sibling of the previous element with an XPath expression
            # time_sibling = stars_element.locator("xpath=following-sibling::span")
            time_param = await review_html_element.locator("span.xRkPPb").text_content()




            # more_element = review_html_element.locator('button[aria-label="See more"]')
            # more_element = review_html_element.locator('button:has-text("More")')
            # await click_more(review_html_element)

            # await scroll_page(page)
            # count = await more_buttons.count()
            # for i in range(count):
            #     try:
            #         await more_buttons.nth(i).click()
            #     except Exception as e:
            #         print(f"Failed to click 'More' button #{i}: {e}")

            text_element = review_html_element.locator("div[tabindex=\"-1\"][id][lang]")
            text = await text_element.text_content()

            # Populate a new object with the scraped data and append it to the list
            review = {
                # "user_url": user_url,
                "username": reviewers,
                "stars": stars,
                "time": time_param,
                "text": text
            }
            reviews.append(review)

        # Close the browser and release its resources
        await browser.close()

    # Export to CSV
    # with open("google_maps_reviews.csv", mode="w", newline="", encoding="utf-8") as f:
    #     writer = csv.DictWriter(f, fieldnames=["username", "stars", "time", "text"])
    #     writer.writeheader()
    #     writer.writerows(reviews)
    with open('hello.json', 'w', encoding='utf-8') as f:
        json.dump(reviews, f)


async def click_reviews_tab(page):
    print("Clicking reviews...")
    try:
        all_reviews_button = page.locator("div.Gpq6kf.NlVald:has-text('Reviews')")

        if await all_reviews_button.count() > 0:
            await all_reviews_button.click()
            await page.wait_for_timeout(3000)  # wait for reviews to load
    except Exception as e:
        print("Could not click 'All reviews' button:", e)
    print("Clicking reviews done...")


async def click_more(page):
    # print('Clicking more button')
    # # more_element = review_html_element.locator('button[aria-label="See more"]')
    # # more_element = review_html_element.locator('button:has-text("More")')
    # more_element = review_html_element.locator('button[jsaction="pane.wfvdle124.review.expandReview"]')
    # if await more_element.count() > 0:
    #     print("More button found")
    #     await more_element.click()
    # print('Clicking more button done')
    print('Clicking all more buttons...')
    button_param = "button[aria-label=\"See more\"][jsaction*='.review.expandReview']"
    more_elements = page.locator(button_param)
    count = await more_elements.count()

    if count > 0:
        print(f"Found {count} 'More' buttons")
        for i in range(count):
            # Need to re-locate each time to avoid stale element references
            button = page.locator(button_param).nth(i)
            await button.click()
            await page.wait_for_timeout(200)  # small delay so UI can expand
    else:
        print("No 'More' buttons found.")

    print('Finished clicking all more buttons.')


async def scroll_page(page):
    print("Scroling reviews...")
    last_height = 0
    for _ in range(161):  # adjust depending on number of reviews
        await page.mouse.wheel(0, 5000)
        await page.wait_for_timeout(2000)  # let reviews load
        new_height = await page.evaluate("document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height
    print("Scroling reviews done...")

if __name__ == "__main__":
    asyncio.run(run())
