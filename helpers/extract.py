import requests
from bs4 import BeautifulSoup
from pathlib import Path
from fake_useragent import UserAgent

"""
steps to extract"
- form an extractor (requests, soup etc)
add some protection against errors
"""
# constants

FILEPATH = Path("")
ua = UserAgent()


def extract(url_: str, logger) -> list:
    """
    extracts a list of the books on the page as a BeautifulSoup
    :param url_:
    :param logger
    :return: a list of books
    """
    logger.info("extract has been called")
    ua_ = UserAgent()
    headers = {"user-agent": ua_.random}
    page = requests.get(url_, headers=headers)
    soup = BeautifulSoup(page.content, "html.parser")
    books = soup.find_all("article")
    return books


def get_url(i):
    return f"https://books.toscrape.com/catalogue/page-{i}.html"
