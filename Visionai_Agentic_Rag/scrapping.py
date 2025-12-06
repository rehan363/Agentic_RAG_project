import asyncio
from crawl4ai import *
from crawl4ai.async_configs import CrawlerRunConfig

async def main():
    run_config = CrawlerRunConfig()
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://visionaimind.io/",
            config=run_config
        )

    with open("visionaimind_scrape.md", "w", encoding="utf-8") as file:
        file.write(result.markdown)
if __name__ == "__main__":
    asyncio.run(main())
    # To run the script, use the command: python scrapping.py
    # Ensure you have the crawl4ai package installed and configured properly.
 