import asyncio

from crawl4ai import *


async def main():
    browser_config = BrowserConfig(
        headless=False,
        verbose=True
    )
    crawler_config = CrawlerRunConfig(
        exclude_external_links=True,
        remove_overlay_elements=True)
    async with AsyncWebCrawler(config=browser_config) as crawler:
        result = await crawler.arun(
            url="https://www.google.com/maps/search/top+100+restaurants+in+colombo",
            config=crawler_config
        )
        print(result.markdown.raw_markdown)


if __name__ == "__main__":
    asyncio.run(main())
