from core.engine import CrawlEngine
import click


@click.command()
@click.argument("url")
@click.option("--limit", default=50)
def start(url, limit):

    engine = CrawlEngine(seed=url, limit=limit)

    engine.run()


if __name__ == "__main__":
    start()
