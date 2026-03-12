import aiohttp


async def fetch(url):

    try:

        async with aiohttp.ClientSession() as session:

            async with session.get(url) as response:

                return await response.text()

    except Exception:

        return None
