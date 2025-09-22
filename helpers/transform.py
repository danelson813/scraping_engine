def parse(books_: list, logger) -> list:
    """
    starts with a list of books and parses out the data aabout each
    :param books_:
    :param logger:
    :return: a list of dictionaries  containing data re each book
    """
    logger.info("parse has been called")
    results = []
    for book in books_:
        title = book.find("img")["alt"]
        price = book.find("p", class_="price_color").text
        avail = book.find("p", class_="instock availability").text
        result = {"title": title, "price": price[1:], "availability": avail.strip()}
        results.append(result)
    return results
