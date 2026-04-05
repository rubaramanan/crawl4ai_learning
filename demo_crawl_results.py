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
            url="https://www.google.com/maps/search/restaurants+in+colombo",
            config=CrawlerRunConfig()
        )
        result = result[0]
        print(result.markdown.fit_markdown)
        print(result.markdown.raw_markdown)
        print(result.html)
        print(result.cleaned_html)


if __name__ == "__main__":
    asyncio.run(main())
