class Scheduler:

    def __init__(self, frontier):

        self.frontier = frontier

    def schedule(self, url):

        self.frontier.add(url)
