"""Binary sensors for the Anova BLE integration."""

from typing import override

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
    BinarySensorEntityDescription,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from pyanova_ble import AnovaStatus

from .coordinator import AnovaBLEConfigEntry, AnovaBLECoordinator
from .entity import AnovaBLEEntity

PARALLEL_UPDATES = 0

LOW_WATER = BinarySensorEntityDescription(
    key="low_water",
    translation_key="low_water",
    device_class=BinarySensorDeviceClass.PROBLEM,
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: AnovaBLEConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the Anova binary sensors."""
    async_add_entities([AnovaLowWaterBinarySensor(entry.runtime_data)])


class AnovaLowWaterBinarySensor(AnovaBLEEntity, BinarySensorEntity):
    """Whether the cooker reports the low water alarm."""

    def __init__(self, coordinator: AnovaBLECoordinator) -> None:
        """Initialize the binary sensor."""
        super().__init__(coordinator, LOW_WATER.key)
        self.entity_description = LOW_WATER

    @property
    @override
    def is_on(self) -> bool | None:
        """Return whether the water is low."""
        status = self.coordinator.data.status
        if status is None:
            return None
        return status is AnovaStatus.LOW_WATER
