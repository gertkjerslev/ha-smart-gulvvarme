import aiohttp
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)

from . import DOMAIN
from .api import ApiError, InvalidKey, fetch


class SmartFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            self.key = user_input["api_key"].strip()
            try:
                if not self.key or not self.key.isascii() or not self.key.isprintable():
                    raise InvalidKey
                self.buildings = await fetch(
                    async_get_clientsession(self.hass), self.key
                )
                if self.buildings:
                    return await self.async_step_building()
                errors["base"] = "empty"
            except InvalidKey:
                errors["base"] = "invalid_auth"
            except (ApiError, aiohttp.ClientError, TimeoutError, ValueError):
                errors["base"] = "cannot_connect"
        return self.async_show_form(
            step_id="user",
            errors=errors,
            data_schema=vol.Schema(
                {
                    vol.Required("api_key"): TextSelector(
                        TextSelectorConfig(type=TextSelectorType.PASSWORD)
                    )
                }
            ),
        )

    async def async_step_building(self, user_input=None):
        names = {k: v.get("name") or k for k, v in self.buildings.items()}
        if user_input:
            uid = user_input["building"]
            await self.async_set_unique_id(uid)
            self._abort_if_unique_id_configured()
            return self.async_create_entry(
                title=names[uid], data={"building": uid, "api_key": self.key}
            )
        return self.async_show_form(
            step_id="building",
            data_schema=vol.Schema(
                {vol.Required("building", default=next(iter(names))): vol.In(names)}
            ),
        )
