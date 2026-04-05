import asyncio

from crawl4ai import *


async def main():
    browser_config = BrowserConfig(
        headless=False,
        verbose=True
    )
    crawler_config = CrawlerRunConfig()
    async with AsyncWebCrawler(config=browser_config) as crawler:
        result = await crawler.arun(
            url="https://www.google.com/maps/place/?q=place_id:ChIJ-1dhmiVZ4joRGUSviLLrDIw",
            config=CrawlerRunConfig()
        )
        print(result.markdown)


if __name__ == "__main__":
    asyncio.run(main())
