<p align="center">
  <img src="https://img.icons8.com/ios-filled/500/000000/distributed-network.png" width="200" alt="PY-DISTRIBUTED-CRAWLER Distributed Network Icon"/>
</p>

# ORION‑CRAWL‑ENGINE

# py-distributed-crawler

A distributed web crawling framework implemented in Python.

The system asynchronously downloads web pages, extracts links, and stores results in a persistent database.

## Features

- asynchronous crawling
- worker based architecture
- URL frontier management
- HTML link extraction
- persistent storage
- scalable design

## Installation

```
git clone https://github.com/YOUR_USERNAME/py-distributed-crawler
cd py-distributed-crawler
pip install -r requirements.txt
```

## Usage

Start crawling from a seed URL.

```
python crawler.py https://example.com
```

## Architecture

```
Crawler Engine
   │
Scheduler
   │
Frontier Queue
   │
Workers
   │
Network Fetcher
   │
Parser
   │
Database
```

## License

MIT License

## Author

Yonathan,aka Witwizard
