# scraping_engine/main.py

from helpers.extract import extract
from helpers.__init__ import logger
from helpers.extract import get_url
from helpers.load import load
from helpers.transform import parse

final_result = []
for i in range(1, 51):
    url = get_url(i)
    books = extract(url, logger)
    final_result.append(parse(books, logger))

flattened = [d for sublist in final_result for d in sublist]
logger.info(f"{len(flattened)} in flattened")
load(flattened)
