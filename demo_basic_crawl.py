import asyncio
from crawl4ai import *


async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://www.google.com/maps/place/?q=place_id:ChIJNf5ERfLx4joRaVlXl0Uk8i",
        )
        print(result.markdown)

if __name__ == "__main__":
    asyncio.run(main())