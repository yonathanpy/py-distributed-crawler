import asyncio
from network.client import fetch
from network.parser import parse_links


class Worker:

    def __init__(self, frontier, database):

        self.frontier = frontier
        self.db = database

    async def run(self):

        while True:

            url = await self.frontier.get()

            html = await fetch(url)

            if not html:
                continue

            self.db.save_page(url, html)

            links = parse_links(html)

            for link in links:
                self.frontier.add(link)

            await asyncio.sleep(0.1)
