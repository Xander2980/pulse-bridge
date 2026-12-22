# Pulse Bridge for Tibber – based on marq24/ha-tibber-pulse-local (Apache-2.0).
# Modified by Xander (Xander2980), 2026: renamed and changed for Pulse Bridge for Tibber. See NOTICE.
import logging

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.typing import StateType
from homeassistant.util import slugify

from . import PulseBridgeDataUpdateCoordinator, PulseBridgeEntity
from .const import (
    DOMAIN,
    CONF_OBIS_CODES,
    SENSOR_TYPES,
    DEFAULT_OBIS_CODES,
    OBIS_DATA_KEY,
    NODES_KEY,
    METRICS_KEY,
)

_LOGGER = logging.getLogger(__name__)

async def async_setup_entry(hass: HomeAssistant, config_entry: ConfigEntry, async_add_entities):
    coordinator = hass.data[DOMAIN][config_entry.entry_id]
    entities = []
    added_keys = set()
    obis_values = coordinator.data.get(OBIS_DATA_KEY, {}) if coordinator.data else {}

    available_sensors = list(obis_values.keys()) if obis_values else None
    if available_sensors:
        _LOGGER.info(f"available obis codes found: {available_sensors}")
    else:
        available_sensors = config_entry.data.get(CONF_OBIS_CODES, [])
        _LOGGER.warning(f"no sensors found @ bridge [we check, if we have stored obis codes in our config_entry: {available_sensors}]")

    if available_sensors is None or len(available_sensors) == 0:
        _LOGGER.warning(f"could not detect available obis codes using just 'import total' and 'power current' as default!")
        # ok looks like, that we do not have any information about available sensors - so we just use two simple
        # obis codes 'import total' and 'power current'
        available_sensors = DEFAULT_OBIS_CODES

    for description in SENSOR_TYPES:
        if description.tag is None:
            _LOGGER.warning(f"no tag found for sensor description key: {description.key} - please create a issue on github!")
            continue

        should_add = False
        if description.tag.section == NODES_KEY:
            should_add = True
        elif description.tag.section == METRICS_KEY:
            should_add = True
        elif description.tag.section == OBIS_DATA_KEY:
            keys_to_check = [description.tag.key]
            if description.tag.aliases:
                keys_to_check.extend(description.tag.aliases)
            should_add = any(sensor_key in available_sensors for sensor_key in keys_to_check)

        if should_add:
            added_keys.add(description.key)
            entities.append(PulseBridgeSensor(coordinator, description))

    async_add_entities(entities)

    @callback
    def async_add_new_obis_sensors():
        """Add sensors for OBIS codes that the meter starts to deliver after the setup."""
        current_obis = coordinator.data.get(OBIS_DATA_KEY) if coordinator.data else None
        if not current_obis:
            return

        new_entities = []
        for description in SENSOR_TYPES:
            tag = description.tag
            if tag is None or tag.section != OBIS_DATA_KEY or description.key in added_keys:
                continue
            if any(obis_key in current_obis for obis_key in (tag.key, *(tag.aliases or ()))):
                added_keys.add(description.key)
                new_entities.append(PulseBridgeSensor(coordinator, description))

        if new_entities:
            _LOGGER.info(f"new obis codes found after setup: {[entity.entity_description.key for entity in new_entities]}")
            async_add_entities(new_entities)

    config_entry.async_on_unload(coordinator.async_add_listener(async_add_new_obis_sensors))


class PulseBridgeSensor(PulseBridgeEntity, SensorEntity):
    def __init__(
            self,
            coordinator: PulseBridgeDataUpdateCoordinator,
            description: SensorEntityDescription
    ):
        """Initialize a singular value sensor."""
        super().__init__(coordinator=coordinator, description=description)

        key = self.entity_description.key.lower()
        self.entity_id = f"{Platform.SENSOR}.{slugify(self.coordinator._config_entry.title)}_{key}".lower()

        # we use the "key" also as our internal translation-key - and EXTREMELY important we have
        self._attr_translation_key = key

        if hasattr(description, 'suggested_display_precision') and description.suggested_display_precision is not None:
            self._attr_suggested_display_precision = description.suggested_display_precision
        else:
            self._attr_suggested_display_precision = 2

    @property
    def native_value(self) -> StateType:
        if self.coordinator.data is not None:
            return self.coordinator.get_sensor_value(self.entity_description.tag)
        return None