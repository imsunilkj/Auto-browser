import asyncio
import argparse
from playwright.async_api import async_playwright

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

"""
A script to perform a web search, navigate to the first result,
extract its content, and generate a summary.
"""

def summarize(text, sentences_count=5):
    """Generates an extractive summary of the given text."""
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = LsaSummarizer()
    summary = summarizer(parser.document, sentences_count)

    return " ".join(str(sentence) for sentence in summary)

async def main(query):
    async with async_playwright() as p:
        # Using Firefox as it is more compatible with the execution environment.
        browser = await p.firefox.launch()
        page = await browser.new_page()

        print("Navigating to DuckDuckGo...")
        await page.goto("https://duckduckgo.com/")

        print(f"Searching for '{query}'...")
        # A reliable selector for DuckDuckGo's search input
        await page.locator('input[name="q"]').fill(query)
        await page.locator('input[name="q"]').press("Enter")

        print("Waiting for search results...")
        # Wait for the first result to appear
        await page.wait_for_selector('article[id^="r1-"]')

        # This selector targets the link within the title of the first organic result.
        first_result_locator = page.locator('article[id^="r1-"] h2 > a').first

        result_url = await first_result_locator.get_attribute("href")
        if not result_url:
            print("Could not find the first search result link.")
            await browser.close()
            return

        print(f"Found first result: {result_url}")
        print("Navigating to the result page...")
        await page.goto(result_url)

        # Wait until the page is mostly idle
        await page.wait_for_load_state("networkidle")

        print("\n--- Extracting Page Content ---")
        page_content = await page.locator('body').inner_text()

        print("Content extracted. Generating summary...")

        summary_text = summarize(page_content, 5)
        print("\n--- Summary (5 sentences) ---")
        print(summary_text)
        print("\n--- End of Summary ---")

        await browser.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Search the web and summarize the first result.",
        epilog="See README.md for special execution instructions in sandboxed environments."
    )
    parser.add_argument("query", type=str, help="The search query.")
    args = parser.parse_args()

    asyncio.run(main(args.query))
