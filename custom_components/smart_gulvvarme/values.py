from datetime import datetime


def reading(room, key):
    sensor = room.get("sensor") or {}
    if key == "timestamp":
        value = sensor.get(key)
        if isinstance(value, str):
            try:
                dt = datetime.fromisoformat(value)
                return dt if dt.tzinfo else None
            except ValueError:
                return None
        return None
    if key == "hvac_action":
        return {"heating": "Varmer", "idle": "Afventer", "off": "Slukket"}.get(
            room.get(key)
        )
    value = sensor.get(key) if key in ("batt", "rssi") else room.get(key)
    if value is None and key in ("current_temperature", "current_humidity"):
        value = sensor.get(key[8:])
    if type(value) not in (float, int):
        return None
    return round(value * 100, 2) if key == "power" else value
