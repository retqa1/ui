import csv
import time

import requests
from bs4 import BeautifulSoup

BASE_URL = "http://books.toscrape.com/"
START_URL = BASE_URL + "catalogue/page-1.html"


def get_titles(url, session):
    """Повертає список назв зі сторінки та посилання на наступну сторінку."""
    response = session.get(url, timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"

    soup = BeautifulSoup(response.text, "html.parser")

    titles = [a["title"] for a in soup.select("article.product_pod h3 a")]

    next_link = soup.select_one("li.next a")
    next_url = requests.compat.urljoin(url, next_link["href"]) if next_link else None
    return titles, next_url


def main():
    all_titles = []
    url = START_URL

    with requests.Session() as session:
        while url:
            titles, url = get_titles(url, session)
            all_titles.extend(titles)
            print(f"Зібрано: {len(all_titles)}")
            time.sleep(0.2)

    with open("books.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["title"])
        writer.writerows([t] for t in all_titles)

    print(f"Готово! Усього книг: {len(all_titles)}")


if __name__ == "__main__":
    main()