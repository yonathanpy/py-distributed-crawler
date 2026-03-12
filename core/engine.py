import asyncio
from core.scheduler import Scheduler
from core.worker import Worker
from core.frontier import Frontier
from storage.database import CrawlDatabase


class CrawlEngine:

    def __init__(self, seed, limit=100):

        self.seed = seed
        self.limit = limit

        self.frontier = Frontier()
        self.scheduler = Scheduler(self.frontier)
        self.db = CrawlDatabase()

        self.workers = []

    async def start(self):

        self.frontier.add(self.seed)

        for _ in range(5):

            worker = Worker(self.frontier, self.db)
            self.workers.append(worker)

        tasks = [worker.run() for worker in self.workers]

        await asyncio.gather(*tasks)

    def run(self):

        asyncio.run(self.start())
