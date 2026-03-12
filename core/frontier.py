import asyncio


class Frontier:

    def __init__(self):

        self.queue = asyncio.Queue()
        self.visited = set()

    def add(self, url):

        if url not in self.visited:

            self.visited.add(url)

            self.queue.put_nowait(url)

    async def get(self):

        return await self.queue.get()
