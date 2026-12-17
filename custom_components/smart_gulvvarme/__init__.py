import logging
from datetime import timedelta

import aiohttp
from homeassistant.const import Platform
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import ApiError, InvalidKey, fetch

DOMAIN = "smart_gulvvarme"
PLATFORMS = [Platform.SENSOR]


async def async_setup_entry(hass, entry):
    session = async_get_clientsession(hass)
    key, uid = entry.data["api_key"], entry.data["building"]

    async def refresh():
        try:
            # Refresh gateway status less often than room measurements.
            now = hass.loop.time()
            if now >= cache["expires"]:
                building = (await fetch(session, key)).get(uid)
                if not building or building.get("available") is not True:
                    raise UpdateFailed("Gateway offline eller endnu ikke tilsluttet")
                cache["expires"] = now + 300
            return await fetch(session, key, uid)
        except InvalidKey:
            raise UpdateFailed("API-nøglen blev afvist") from None
        except (ApiError, aiohttp.ClientError, TimeoutError, ValueError) as err:
            raise UpdateFailed(f"Smart Gulvvarme: {type(err).__name__}") from None

    cache = {"expires": 0}
    coordinator = DataUpdateCoordinator(
        hass,
        logging.getLogger(__name__),
        name=DOMAIN,
        config_entry=entry,
        update_interval=timedelta(seconds=60),
        update_method=refresh,
    )
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass, entry):
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
