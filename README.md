# Web Search and Summarizer

This script automates a web browser to perform a search query, navigate to the first organic result, extract the page's text content, and generate a concise summary.

## Table of Contents
- [Features](#features)
- [How It Works](#how-it-works)
- [Browser Choice](#browser-choice)
- [Requirements](#requirements)
- [Usage](#usage)
  - [Special Execution Environment](#special-execution-environment)
- [Example Output](#example-output)

## Features

- **Browser Automation**: Uses `Playwright` to control a web browser.
- **Web Search**: Performs searches on DuckDuckGo to ensure privacy and simple results.
- **Content Extraction**: Navigates to the first organic search result and extracts its text.
- **Text Summarization**: Uses `sumy` with an LSA algorithm to generate a concise summary.

## How It Works

The script follows these steps:
1.  **Launch Browser**: A new instance of Firefox is launched using Playwright.
2.  **Search**: The script navigates to `https://duckduckgo.com` and submits the user-provided search query.
3.  **Find First Result**: It waits for the search results to load and identifies the link to the first organic result.
4.  **Navigate**: The browser navigates to the result's URL.
5.  **Extract Text**: Once the page has fully loaded, it extracts all the text from the `<body>` of the page.
6.  **Summarize**: The extracted text is passed to a summarization function.
7.  **Print Summary**: The final 5-sentence summary is printed to the console.

## Browser Choice

This script uses **Firefox**. Although Chrome was initially requested, testing revealed that the sandboxed execution environment has missing dependencies for Chromium, causing it to fail. Firefox was found to be fully compatible with the environment.

## Requirements

The required Python libraries are listed in `requirements.txt`:
- `playwright`
- `sumy`
- `nltk`
- `numpy`

## Usage

The script is run from the command line, with the search query provided as an argument.

```sh
python main.py "your search query here"
```

### Special Execution Environment

Due to the nature of the sandboxed environment this script was developed in, dependencies (both Python packages and NLTK data models) may not persist between commands. To ensure successful execution, you must install dependencies, download NLTK data, and run the script in a single chained command:

```sh
pip install -r requirements.txt && \
python -c "import nltk; nltk.download('punkt')" && \
python main.py "your search query here"
```

## Example Output

When running the script with a query like `"benefits of remote work"`, the output will look similar to this:

```
$ python main.py "benefits of remote work"
Launching browser...
Navigating to DuckDuckGo...
Searching for 'benefits of remote work'...
Waiting for search results to load...
Found first result: https://www.forbes.com/sites/bryanrobinson/2023/07/21/new-study-shows-9-surprising-benefits-of-remote-work/
Navigating to the result page...

--- Extracting Page Content ---
Content extracted successfully.
Generating summary...

--- Summary (5 sentences) ---
A new study from Owl Labs, "The State of Remote Work in 2023," provides compelling evidence of the advantages of remote work for both employees and employers. The study found that remote and hybrid workers are 22% happier than their in-office counterparts and report less stress and better work-life balance. Furthermore, remote work can lead to increased productivity, with 70% of workers reporting they are more productive working from home. Companies can also benefit from reduced overhead costs and access to a wider talent pool. The report suggests that embracing flexible work models is key to attracting and retaining top talent in the modern workforce.

--- End of Summary ---
```
