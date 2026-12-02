"""Test the Anova BLE binary sensors."""

from dataclasses import replace
from unittest.mock import MagicMock

from homeassistant.const import STATE_OFF, STATE_ON, STATE_UNKNOWN, Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from pyanova_ble import AnovaStatus
import pytest
from pytest_homeassistant.common import MockConfigEntry, snapshot_platform
from syrupy.assertion import SnapshotAssertion

from . import setup_integration
from .conftest import STOPPED_STATE

LOW_WATER_ENTITY_ID = "binary_sensor.anova_low_water"


@pytest.fixture
def platforms() -> list[Platform]:
    """Only set up the binary sensor platform."""
    return [Platform.BINARY_SENSOR]


async def test_entities(
    hass: HomeAssistant,
    config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    snapshot: SnapshotAssertion,
) -> None:
    """Test the binary sensors match the snapshot."""
    await snapshot_platform(hass, entity_registry, snapshot, config_entry.entry_id)


@pytest.mark.parametrize(
    ("status", "expected"),
    [
        pytest.param(AnovaStatus.LOW_WATER, STATE_ON, id="low_water"),
        pytest.param(AnovaStatus.RUNNING, STATE_OFF, id="running"),
        pytest.param(AnovaStatus.POWER_LOSS, STATE_OFF, id="other_alarm"),
        pytest.param(None, STATE_UNKNOWN, id="unknown"),
    ],
)
async def test_low_water(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    mock_anova: MagicMock,
    status: AnovaStatus | None,
    expected: str,
) -> None:
    """Test the low water alarm is on only for that status."""
    mock_anova.async_get_state.return_value = replace(STOPPED_STATE, status=status)
    await setup_integration(hass, mock_config_entry)
    assert hass.states.get(LOW_WATER_ENTITY_ID).state == expected
