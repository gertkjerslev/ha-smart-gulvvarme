from homeassistant.components.sensor import SensorDeviceClass as DC
from homeassistant.components.sensor import SensorEntity, SensorStateClass
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import DOMAIN
from .values import reading

FIELDS = {
    "current_temperature": ("Temperatur", DC.TEMPERATURE, "°C"),
    "current_humidity": ("Luftfugtighed", DC.HUMIDITY, "%"),
    "batt": ("Batteri", DC.BATTERY, "%"),
    "rssi": ("Signalstyrke", DC.SIGNAL_STRENGTH, "dBm"),
    "timestamp": ("Seneste måling", DC.TIMESTAMP, None),
    "target_temperature": ("Ønsket temperatur", DC.TEMPERATURE, "°C"),
    "power": ("Ventilens åbningsandel", None, "%"),
    "hvac_action": ("Varmestatus", None, None),
}


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = entry.runtime_data
    known = set()

    def discover():
        new = []
        for rid, room in coordinator.data.items():
            if rid not in known:
                known.add(rid)
                new.extend(
                    RoomSensor(
                        coordinator,
                        entry.data["building"],
                        rid,
                        room.get("name") or rid,
                        key,
                    )
                    for key in FIELDS
                )
        if new:
            async_add_entities(new)

    discover()
    entry.async_on_unload(coordinator.async_add_listener(discover))


class RoomSensor(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True

    def __init__(self, coordinator, building, rid, name, key):
        super().__init__(coordinator)
        self.rid, self.key = rid, key
        uid = f"{building}_{rid}"
        self._attr_unique_id = f"{uid}_{key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, uid)},
            name=f"Gulvvarme {name}",
            manufacturer="Smart Gulvvarme",
            suggested_area=name,
        )
        (
            self._attr_name,
            self._attr_device_class,
            self._attr_native_unit_of_measurement,
        ) = FIELDS[key]
        if self._attr_native_unit_of_measurement:
            self._attr_state_class = SensorStateClass.MEASUREMENT

    @property
    def available(self):
        return super().available and self.rid in self.coordinator.data

    @property
    def native_value(self):
        return reading(self.coordinator.data.get(self.rid, {}), self.key)
