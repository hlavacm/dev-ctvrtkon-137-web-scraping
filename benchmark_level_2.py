import asyncio
import time

import aiohttp
import httpx

URL = "https://httpbin.org/html"
REQUESTS = 100


async def bench_aiohttp():
    async with aiohttp.ClientSession() as session:
        tasks = [session.get(URL) for _ in range(REQUESTS)]
        responses = await asyncio.gather(*tasks)
        for r in responses:
            await r.release()


async def bench_httpx():
    async with httpx.AsyncClient() as client:
        tasks = [client.get(URL) for _ in range(REQUESTS)]
        responses = await asyncio.gather(*tasks)
        for r in responses:
            r.raise_for_status()


def run(coro):
    start = time.perf_counter()
    asyncio.run(coro())
    return time.perf_counter() - start


if __name__ == "__main__":
    print("=" * 60)
    print("Benchmark: Level 2 scraping")
    print("=" * 60)

    print(f"aiohttp : {run(bench_aiohttp):.2f} s")
    print(f"httpx   : {run(bench_httpx):.2f} s")
