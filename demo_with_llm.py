import asyncio
import os

from crawl4ai import *
from prompt import get_review_search_prompt
from dotenv import load_dotenv
import json

load_dotenv()


async def main():
    browser_config = BrowserConfig(
        headless=False,
        verbose=True
    )

    llm_config = LLMConfig(provider='openai/gpt-4o-mini',
                           api_token=os.getenv('OPENAI_API_KEY'))

    prompt = get_review_search_prompt('https://www.google.com/maps/place/?q=place_id:ChIJNf5ERfLx4joRaVlXl0Uk8ic', 161)
    extraction_strategy = LLMExtractionStrategy(
        llm_config=llm_config,
        instruction=prompt,
        verbose=True

    )
    crawler_config = CrawlerRunConfig(
        exclude_external_links=True,
        remove_overlay_elements=True)

        # print(result.markdown.raw_markdown)
    try:
        # Crawl the page
        async with AsyncWebCrawler(config=browser_config) as crawler:
            result = await crawler.arun(
                url="https://www.google.com/maps/place/?q=place_id:ChIJNf5ERfLx4joRaVlXl0Uk8ic",
                config=crawler_config,
                extraction_strategy=extraction_strategy
            )

        # Parse the extracted data
        if result.extracted_content:
            reviews_data = json.loads(result.extracted_content)
            return reviews_data
        else:
            print("No content extracted")
            return None

    except Exception as e:
        print(f"Error during crawling: {e}")
        return None


if __name__ == "__main__":
    asyncio.run(main())
