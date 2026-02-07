import asyncio
import time
from playwright.async_api import async_playwright
from playwright.sync_api import sync_playwright

URL = "https://httpbin.org/html"
REQUESTS = 100
HEADLESS = False


def bench_playwright_sync():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        context = browser.new_context()
        for _ in range(REQUESTS):
            page = context.new_page()
            page.goto(URL)
            _ = page.content()
            page.close()
        browser.close()


async def bench_playwright_async():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=HEADLESS)
        context = await browser.new_context()

        async def fetch():
            page = await context.new_page()
            await page.goto(URL)
            _ = await page.content()
            await page.close()

        await asyncio.gather(*(fetch() for _ in range(REQUESTS)))
        await browser.close()


def run_sync(fn):
    start = time.perf_counter()
    fn()
    return time.perf_counter() - start


def run_async(coro):
    start = time.perf_counter()
    asyncio.run(coro())
    return time.perf_counter() - start


if __name__ == "__main__":
    print("=" * 60)
    print("Playwright benchmark (pages)")
    print("=" * 60)

    print(f"playwright sync  : {run_sync(bench_playwright_sync):.2f} s")
    print(f"playwright async : {run_async(bench_playwright_async):.2f} s")
