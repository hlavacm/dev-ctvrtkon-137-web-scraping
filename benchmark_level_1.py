import time
import requests
import httpx

URL = "https://httpbin.org/html"
ITERATIONS = 100


def bench_requests():
    for _ in range(ITERATIONS):
        r = requests.get(URL)
        r.raise_for_status()


def bench_httpx():
    with httpx.Client() as client:
        for _ in range(ITERATIONS):
            r = client.get(URL)
            r.raise_for_status()


def run(fn):
    start = time.perf_counter()
    fn()
    return time.perf_counter() - start


if __name__ == "__main__":
    print("=" * 60)
    print("Benchmark: Level 1 scraping")
    print("=" * 60)

    print(f"requests : {run(bench_requests):.2f} s")
    print(f"httpx    : {run(bench_httpx):.2f} s")
