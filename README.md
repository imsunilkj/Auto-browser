# Web Search and Summarizer

This script automates a web browser to perform a search query, navigate to the first organic result, extract the page's text content, and generate a concise summary.

## Features

- Uses Playwright for browser automation.
- Searches on DuckDuckGo.
- Extracts text content from the first search result.
- Uses Sumy for extractive text summarization.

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
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab')" && \
python main.py "your search query here"
```
