# DEV Čtvrtkon #137 — Web Scraping

Companion repository for the Web Scraping talk at [DEV Čtvrtkon #137](https://www.devctvrtkon.cz/).

## Scripts

| Script | Level | Description |
|---|---|---|
| `benchmark_level_1.py` | 1 — Synchronous HTTP | Compares `requests` and `httpx` making 100 sequential GET requests |
| `benchmark_level_2.py` | 2 — Asynchronous HTTP | Compares `aiohttp` and `httpx` (async) making 100 concurrent requests |
| `benchmark_level_3.py` | 3 — Browser Automation | Compares sync vs async Playwright for 100 page loads in Chromium |
| `benchmark_parsing.py` | Parsing | Benchmarks BeautifulSoup (`html.parser`, `lxml`) and `selectolax` on time & memory |

## Prerequisites

- Python 3.13+

## Installation

```bash
pip install -r requirements.txt
playwright install chromium
```

## Usage

Run any script directly:

```bash
python benchmark_level_1.py
python benchmark_level_2.py
python benchmark_level_3.py
python benchmark_parsing.py
```

## License

[BSD 3-Clause](LICENSE)
