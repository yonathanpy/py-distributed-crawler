import sqlite3


class CrawlDatabase:

    def __init__(self, path="crawl.db"):

        self.conn = sqlite3.connect(path)

        self.create()

    def create(self):

        c = self.conn.cursor()

        c.execute("""
        CREATE TABLE IF NOT EXISTS pages(
            id INTEGER PRIMARY KEY,
            url TEXT,
            content TEXT
        )
        """)

        self.conn.commit()

    def save_page(self, url, content):

        c = self.conn.cursor()

        c.execute(
            "INSERT INTO pages(url,content) VALUES(?,?)",
            (url, content)
        )

        self.conn.commit()
