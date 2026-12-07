
from langchain.tools import tool
import requests
from dotenv import load_dotenv
import os
from tavily import TavilyClient
from rich import print
from bs4 import BeautifulSoup
from readability import Document
import trafilatura
import re


# Load environment variables
load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


# --------------------------------
# Web Search Tool
# --------------------------------

@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information. Returns titles, URLs and snippets."""

    results = tavily.search(
        query=query,
        max_results=5
    )

    out = []

    for r in results["results"]:
        out.append(
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Snippet: {r['content'][:300]}\n"
        )

    return "\n-----\n".join(out)


# --------------------------------
# Web Scraping Tool
# --------------------------------

@tool
def scraple_url(url: str) -> str:
    """
    Scrape and extract clean readable content from a URL.
    Uses multiple extraction strategies for better reliability.
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/"
    }

    try:
        # Fetch webpage
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        html = response.text

        # --------------------------------
        # Strategy 1 -> Trafilatura
        # --------------------------------

        extracted = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=False
        )

        if extracted and len(extracted.strip()) > 200:
            cleaned = re.sub(r"\s+", " ", extracted)
            return cleaned[:5000]

        # --------------------------------
        # Strategy 2 -> Readability
        # --------------------------------

        doc = Document(html)

        readable_html = doc.summary()

        soup = BeautifulSoup(
            readable_html,
            "html.parser"
        )

        extracted = soup.get_text(
            separator=" ",
            strip=True
        )

        if extracted and len(extracted.strip()) > 200:
            cleaned = re.sub(r"\s+", " ", extracted)
            return cleaned[:5000]

        # --------------------------------
        # Strategy 3 -> BeautifulSoup
        # --------------------------------

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        # Remove unnecessary elements
        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "noscript"
        ]):
            element.decompose()

        content = (
            soup.find("article")
            or soup.find("main")
            or soup.body
            or soup
        )

        extracted = content.get_text(
            separator=" ",
            strip=True
        )

        cleaned = re.sub(r"\s+", " ", extracted)

        if cleaned:
            return cleaned[:5000]

        return "No readable content found on this webpage."

    except requests.exceptions.Timeout:
        return "Error: Website request timed out."

    except requests.exceptions.HTTPError as e:
        return f"HTTP Error: {e}"

    except requests.exceptions.RequestException as e:
        return f"Request Error: {e}"

    except Exception as e:
        return f"Scraping Error: {e}"


# --------------------------------
# Test the functions
# --------------------------------

if __name__ == "__main__":

    print("\n[bold green]Testing Web Search[/bold green]")

    search_result = web_search.invoke({
        "query": "Latest developments in artificial intelligence"
    })

    print(search_result)

    print("\n[bold green]Testing Web Scraping[/bold green]")

    scraped_result = scrape_url.invoke({
        "url": "https://example.com"
    })

    print(scraped_result)
