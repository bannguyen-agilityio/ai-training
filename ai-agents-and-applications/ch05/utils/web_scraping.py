import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/158.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}
TIMEOUT_SECONDS = 15


def web_scrape(url: str) -> str:
    """Return the text of a page, or a message starting with ``Failed to``."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT_SECONDS)

        if response.status_code != 200:
            return f"Failed to retrieve the webpage: Status code {response.status_code}"

        soup = BeautifulSoup(response.text, "html.parser")
        return soup.get_text(separator=" ", strip=True)
    except Exception as e:
        print(e)
        return f"Failed to retrieve the webpage: {e}"
