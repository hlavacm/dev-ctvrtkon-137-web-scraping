import time
import tracemalloc

from bs4 import BeautifulSoup
from selectolax.parser import HTMLParser


def generate_html(n=20_000):
    items = []
    for i in range(n):
        items.append(
            f"""
            <div class="item">
                <a href="/product/{i}">Product {i}</a>
                <span class="price">{i} Kč</span>
            </div>
            """
        )
    return f"<html><body>{''.join(items)}</body></html>"


HTML = generate_html()


def parse_bs4_htmlparser():
    return BeautifulSoup(HTML, "html.parser")


def parse_bs4_lxml():
    return BeautifulSoup(HTML, "lxml")


def parse_selectolax():
    return HTMLParser(HTML)


def benchmark_time(fn, iterations=10):
    start = time.perf_counter()
    for _ in range(iterations):
        fn()
    end = time.perf_counter()
    return (end - start) / iterations


def benchmark_memory(fn):
    tracemalloc.start()
    fn()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1024 / 1024  # MB


if __name__ == "__main__":
    print("=" * 60)
    print("Benchmark: HTML parsing (time)")
    print("=" * 60)

    print(f"BS4 html.parser : {benchmark_time(parse_bs4_htmlparser):.4f} s")
    print(f"BS4 lxml        : {benchmark_time(parse_bs4_lxml):.4f} s")
    print(f"Selectolax      : {benchmark_time(parse_selectolax):.4f} s")

    print("\n" + "=" * 60)
    print("Benchmark: HTML parsing (memory – peak)")
    print("=" * 60)

    print(f"BS4 html.parser : {benchmark_memory(parse_bs4_htmlparser):.2f} MB")
    print(f"BS4 lxml        : {benchmark_memory(parse_bs4_lxml):.2f} MB")
    print(f"Selectolax      : {benchmark_memory(parse_selectolax):.2f} MB")
