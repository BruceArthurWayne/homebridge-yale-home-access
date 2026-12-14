"""Read-only synthetic snapshots. No lock platform or external clients."""

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import PERCENTAGE
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

FIELDS = ("lock", "door", "battery", "guest", "schedule", "keypad", "method", "result")
SNAPSHOTS = {
    "Front": ("Unlocked", "Open", 84, "Demo visitor", "Active until 12:00", "Online", "Keypad", "Granted"),
    "Rear": ("Locked", "Closed", 12, None, "Expired", "Online", "Keypad", "Denied"),
    "Spare": (None, None, None, None, None, None, None, None),
}


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Register fixed synthetic sensors, including unknown values for missing data."""
    async_add_entities(
        [
            DemoSensor(door, field, value)
            for door, snapshot in SNAPSHOTS.items()
            for field, value in zip(FIELDS, snapshot, strict=True)
        ]
    )


class DemoSensor(SensorEntity):
    """A fixed sample with no commands, external clients, or polling."""

    _attr_should_poll = False

    def __init__(self, door: str, field: str, value: str | int | None) -> None:
        """Initialize one synthetic sensor."""
        self._attr_name = f"Yale demo {door} {field}"
        self._attr_unique_id = f"yale_access_demo_{door.lower()}_{field}"
        self._attr_native_value = value
        if field == "battery":
            self._attr_device_class = SensorDeviceClass.BATTERY
            self._attr_native_unit_of_measurement = PERCENTAGE
