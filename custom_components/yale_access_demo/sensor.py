"""Read-only synthetic snapshots. No lock platform or external clients."""
from homeassistant.components.sensor import SensorEntity, SensorDeviceClass
from homeassistant.const import PERCENTAGE

# Each row describes a single simulated instant, independent of wall time.
FIELDS = ("lock", "door", "battery", "guest", "schedule", "keypad", "method", "result")
SNAPSHOTS = {
    "Front": ("Unlocked", "Open", 84, "Demo visitor", "Active until 12:00", "Online", "Keypad", "Granted"),
    "Rear": ("Locked", "Closed", 12, None, "Expired", "Online", "Keypad", "Denied"),
    "Spare": (None, None, None, None, None, None, None, None),
}


async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    """Register only ordinary sensors, including unknown values for missing data."""
    async_add_entities([
        DemoSensor(door, field, value)
        for door, snapshot in SNAPSHOTS.items()
        for field, value in zip(FIELDS, snapshot, strict=True)
    ])


class DemoSensor(SensorEntity):
    """A fixed sample with no service calls or polling."""

    _attr_should_poll = False

    def __init__(self, door, field, value):
        self._attr_name = f"Yale demo {door} {field}"
        self._attr_unique_id = f"yale_access_demo_{door.lower()}_{field}"
        self._attr_native_value = value
        if field == "battery":
            self._attr_device_class = SensorDeviceClass.BATTERY
            self._attr_native_unit_of_measurement = PERCENTAGE
