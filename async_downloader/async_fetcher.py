#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "httpx>=0.28.0",
# ]
# ///
"""Concurrent URL health & metadata fetcher demonstrating asyncio, Semaphore, and httpx."""

import asyncio
import time
from dataclasses import dataclass

import httpx

SAMPLE_URLS = [
    "https://www.python.org",
    "https://docs.python.org/3/",
    "https://peps.python.org",
    "https://pypi.org",
    "https://docs.astral.sh/uv/",
    "https://www.w3schools.com/xml/cd_catalog.xml",
]


@dataclass
class FetchResult:
    url: str
    status_code: int | None
    elapsed_ms: float
    content_bytes: int
    error: str | None = None


async def fetch_one(
    client: httpx.AsyncClient,
    semaphore: asyncio.Semaphore,
    url: str,
) -> FetchResult:
    async with semaphore:
        start = time.perf_counter()
        try:
            response = await client.get(url, follow_redirects=True)
            elapsed_ms = (time.perf_counter() - start) * 1000
            return FetchResult(
                url=url,
                status_code=response.status_code,
                elapsed_ms=elapsed_ms,
                content_bytes=len(response.content),
            )
        except httpx.HTTPError as exc:
            elapsed_ms = (time.perf_counter() - start) * 1000
            return FetchResult(
                url=url,
                status_code=None,
                elapsed_ms=elapsed_ms,
                content_bytes=0,
                error=str(exc),
            )


async def fetch_all(urls: list[str], max_concurrency: int = 4) -> list[FetchResult]:
    semaphore = asyncio.Semaphore(max_concurrency)
    async with httpx.AsyncClient(timeout=10.0) as client:
        tasks = [fetch_one(client, semaphore, url) for url in urls]
        return await asyncio.gather(*tasks)


async def async_main() -> None:
    total_start = time.perf_counter()
    results = await fetch_all(SAMPLE_URLS, max_concurrency=4)
    total_elapsed = (time.perf_counter() - total_start) * 1000

    print(f"{'URL':<45} {'Status':<8} {'Size':>10} {'Time':>10}")
    print("-" * 77)
    for res in results:
        if res.error:
            print(f"{res.url:<45} {'ERR':<8} {'-':>10} {res.elapsed_ms:>8.1f}ms  ({res.error})")
        else:
            print(
                f"{res.url:<45} {res.status_code:<8} {res.content_bytes:>8} B {res.elapsed_ms:>8.1f}ms"
            )
    print("-" * 77)
    print(f"Completed {len(results)} requests concurrently in {total_elapsed:.1f} ms")


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
