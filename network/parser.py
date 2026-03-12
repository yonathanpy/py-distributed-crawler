from bs4 import BeautifulSoup
from utils.url import normalize


def parse_links(html):

    soup = BeautifulSoup(html, "html.parser")

    links = []

    for a in soup.find_all("a", href=True):

        links.append(normalize(a["href"]))

    return links
