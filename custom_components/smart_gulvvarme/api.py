"""Read-only Smart Gulvvarme API."""

import asyncio
from urllib.parse import quote


class InvalidKey(Exception):
    pass


class ApiError(Exception):
    pass


async def fetch(session, key, building=None):
    path = "/buildings"
    if building is not None:
        path += "/" + quote(building, safe="") + "/rooms"
    async with asyncio.timeout(18):
        async with session.get(
            "https://api.smart-gulvvarme.dk/v1" + path,
            headers={"x-api-key": key},
            allow_redirects=False,
        ) as response:
            if response.status in (401, 403):
                raise InvalidKey
            if response.status != 200:
                raise ApiError(f"HTTP {response.status}")
            rows = await response.json()
    if not isinstance(rows, list) or not all(
        isinstance(row, dict) and isinstance(row.get("id"), str) and row["id"]
        for row in rows
    ):
        raise ApiError("Unexpected response")
    return {row["id"]: row for row in rows}
