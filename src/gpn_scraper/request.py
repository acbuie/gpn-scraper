"""Send web requests and handle the HTML output."""

import asyncio
import random
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import aiohttp


async def fetch(
    url: str,
    *,
    session: aiohttp.ClientSession,
    max_retries: int = 5,
) -> str:
    """
    Scrape the HTML from `url`, raising for status if unsuccessful.

    Args:
        url: Site to scrape.
        session: Session object to perform the fetch.
        max_retries: Number of retries on HTTP 429 before raising.

    Returns:
        Response content, as a string.

    Raises:
        ValueError: Raised if max retries is hit.

    """
    http_429 = 429

    for retry in range(max_retries):
        async with session.get(url) as response:
            response.raise_for_status()

            if response.status == http_429:
                # ruff: ignore [suspicious-non-cryptographic-random-usage]
                backoff_time = 2**retry + random.uniform(0, 1)
                await asyncio.sleep(backoff_time)

            else:
                return await response.text()

    raise ValueError


async def parse_features(
    features: dict[str, int],
    *,
    session: aiohttp.ClientSession,
    semaphore: asyncio.Semaphore,
    request_rate: int = 3,
) -> list[str]:
    """
    Get requested feature(s) geometry from the GPN.

    Args:
        features: Requested feature mapping of NAME: FEATURE_ID.
        session: ClientSession.
        semaphore: Semaphore object for rate limiting.
        request_rate: Requests per second.

    Returns:
        List of feature geometry(s).

    """
    async with semaphore, session:
        tasks = []
        for f_id in features.values():
            url = f"https://planetarynames.wr.usgs.gov/Feature/{f_id}"
            task = asyncio.create_task(fetch(url, session=session))
            tasks.append(task)

            # ruff: ignore [suspicious-non-cryptographic-random-usage]
            await asyncio.sleep((1 / request_rate) + random.uniform(0, 0.25))

    return await asyncio.gather(*tasks)
