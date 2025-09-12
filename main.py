import asyncio
import argparse
from playwright.async_api import async_playwright

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

"""
This script provides a command-line interface to perform a web search,
navigate to the first organic search result, extract its text content,
and generate a concise summary.

It uses Playwright for browser automation and Sumy for text summarization.
"""

def summarize(text: str, sentences_count: int = 5) -> str:
    """
    Generates an extractive summary of the given text.

    Args:
        text: The text content to be summarized.
        sentences_count: The number of sentences desired in the summary.

    Returns:
        A string containing the summarized text.
    """
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = LsaSummarizer()
    summary = summarizer(parser.document, sentences_count)

    return " ".join(str(sentence) for sentence in summary)

async def main(query: str):
    """
    The main asynchronous routine that performs the web search and summarization.

    It automates the following steps:
    1. Launches a Firefox browser instance.
    2. Navigates to DuckDuckGo.
    3. Performs a search for the given query.
    4. Finds the URL of the first organic result and navigates to it.
    5. Extracts the text content of the page.
    6. Generates and prints a 5-sentence summary of the content.
    7. Closes the browser.

    Args:
        query: The search query to look up.
    """
    async with async_playwright() as p:
        # Using Firefox as it is more compatible with the sandboxed execution environment.
        # Chromium-based browsers may require additional dependencies not present.
        print("Launching browser...")
        browser = await p.firefox.launch()
        page = await browser.new_page()

        print("Navigating to DuckDuckGo...")
        await page.goto("https://duckduckgo.com/")

        print(f"Searching for '{query}'...")
        # Use a reliable selector for DuckDuckGo's search input field.
        search_input_selector = 'input[name="q"]'
        await page.locator(search_input_selector).fill(query)
        await page.locator(search_input_selector).press("Enter")

        print("Waiting for search results to load...")
        # This selector waits for the container of the first organic result.
        # DuckDuckGo result articles have IDs like "r1-0", "r1-1", etc.
        first_result_container_selector = 'article[id^="r1-"]'
        await page.wait_for_selector(first_result_container_selector)

        # This selector targets the link within the title of the first organic result.
        # It's constructed to be specific and robust against layout changes.
        first_result_link_selector = f'{first_result_container_selector} h2 > a'
        first_result_locator = page.locator(first_result_link_selector).first

        result_url = await first_result_locator.get_attribute("href")
        if not result_url:
            print("Could not find the first search result link.")
            await browser.close()
            return

        print(f"Found first result: {result_url}")
        print("Navigating to the result page...")
        await page.goto(result_url)

        # Wait for the page to be mostly idle, ensuring all dynamic content has loaded.
        await page.wait_for_load_state("networkidle")

        print("\n--- Extracting Page Content ---")
        # Extract the inner text from the entire body of the page.
        page_content = await page.locator('body').inner_text()
        print("Content extracted successfully.")

        print("Generating summary...")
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
