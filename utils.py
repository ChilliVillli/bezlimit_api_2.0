import aiohttp

async def fetch_json(url, headers, timeout=10):
    """Асинхронная загрузка JSON с API."""
    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(url, timeout=timeout) as response:
            return await response.json()