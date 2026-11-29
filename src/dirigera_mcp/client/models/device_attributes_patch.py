from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adaptive_schedule_entry import AdaptiveScheduleEntry
    from ..models.coordinates import Coordinates
    from ..models.device_attributes_patch_user_consents_item import (
        DeviceAttributesPatchUserConsentsItem,
    )
    from ..models.device_on_behavior import DeviceOnBehavior
    from ..models.sensor_config import SensorConfig


T = TypeVar("T", bound="DeviceAttributesPatch")


@_attrs_define
class DeviceAttributesPatch:
    """Attributes that can be changed. Send only the ones to change, and only those in `capabilities.canReceive`.

    Attributes:
        custom_name (str | Unset):
        is_on (bool | Unset):
        light_level (int | Unset):
        color_temperature (int | Unset): Kelvin, between `colorTemperatureMax` and `colorTemperatureMin`.
        color_hue (float | Unset):
        color_saturation (float | Unset):
        startup_on_off (str | Unset): Known values: `startOn`, `startOff`, `startPrevious`, `startToggle`.
        startup_temperature (int | Unset):
        device_on_behavior (DeviceOnBehavior | Unset): What a light does when turned on. The hub doesn't check that
            `profileId`
            exists, and deleting a profile leaves lights pointing at it.
        blinds_target_level (int | Unset):
        blinds_target_tilt (int | Unset):
        blinds_state (str | Unset): Known values: `stopped`, `up`, `down`.
        child_lock (bool | Unset):
        status_light (bool | Unset):
        energy_consumed_at_last_reset (float | Unset): Send `0` to reset the energy counter.
        fan_mode (str | Unset):
        motor_state (int | Unset):
        volume (int | Unset):
        playback (str | Unset):
        control_mode (str | Unset): What a generic switch, or one button of it, operates. Known values:
            `light`, `speaker`. The device lists this as `controlModeLight` and
            `controlModeSpeaker` in `capabilities.canReceive`, but the attribute to
            send is `controlMode`.
        sensor_config (SensorConfig | Unset): When a motion or occupancy sensor turns its lights on, and for how long. A
            patch can send any subset, the hub keeps the rest.
        circadian_presets (list[AdaptiveScheduleEntry] | Unset):
        coordinates (Coordinates | Unset): Hub location, used for sunrise and sunset. Send an empty object to clear it.
        timezone (str | Unset):
        country_code (str | Unset):
        log_level (int | Unset):
        permitting_join (bool | Unset):
        user_consents (list[DeviceAttributesPatchUserConsentsItem] | Unset):
    """

    custom_name: str | Unset = UNSET
    is_on: bool | Unset = UNSET
    light_level: int | Unset = UNSET
    color_temperature: int | Unset = UNSET
    color_hue: float | Unset = UNSET
    color_saturation: float | Unset = UNSET
    startup_on_off: str | Unset = UNSET
    startup_temperature: int | Unset = UNSET
    device_on_behavior: DeviceOnBehavior | Unset = UNSET
    blinds_target_level: int | Unset = UNSET
    blinds_target_tilt: int | Unset = UNSET
    blinds_state: str | Unset = UNSET
    child_lock: bool | Unset = UNSET
    status_light: bool | Unset = UNSET
    energy_consumed_at_last_reset: float | Unset = UNSET
    fan_mode: str | Unset = UNSET
    motor_state: int | Unset = UNSET
    volume: int | Unset = UNSET
    playback: str | Unset = UNSET
    control_mode: str | Unset = UNSET
    sensor_config: SensorConfig | Unset = UNSET
    circadian_presets: list[AdaptiveScheduleEntry] | Unset = UNSET
    coordinates: Coordinates | Unset = UNSET
    timezone: str | Unset = UNSET
    country_code: str | Unset = UNSET
    log_level: int | Unset = UNSET
    permitting_join: bool | Unset = UNSET
    user_consents: list[DeviceAttributesPatchUserConsentsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        custom_name = self.custom_name

        is_on = self.is_on

        light_level = self.light_level

        color_temperature = self.color_temperature

        color_hue = self.color_hue

        color_saturation = self.color_saturation

        startup_on_off = self.startup_on_off

        startup_temperature = self.startup_temperature

        device_on_behavior: dict[str, Any] | Unset = UNSET
        if not isinstance(self.device_on_behavior, Unset):
            device_on_behavior = self.device_on_behavior.to_dict()

        blinds_target_level = self.blinds_target_level

        blinds_target_tilt = self.blinds_target_tilt

        blinds_state = self.blinds_state

        child_lock = self.child_lock

        status_light = self.status_light

        energy_consumed_at_last_reset = self.energy_consumed_at_last_reset

        fan_mode = self.fan_mode

        motor_state = self.motor_state

        volume = self.volume

        playback = self.playback

        control_mode = self.control_mode

        sensor_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sensor_config, Unset):
            sensor_config = self.sensor_config.to_dict()

        circadian_presets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.circadian_presets, Unset):
            circadian_presets = []
            for circadian_presets_item_data in self.circadian_presets:
                circadian_presets_item = circadian_presets_item_data.to_dict()
                circadian_presets.append(circadian_presets_item)

        coordinates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coordinates, Unset):
            coordinates = self.coordinates.to_dict()

        timezone = self.timezone

        country_code = self.country_code

        log_level = self.log_level

        permitting_join = self.permitting_join

        user_consents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.user_consents, Unset):
            user_consents = []
            for user_consents_item_data in self.user_consents:
                user_consents_item = user_consents_item_data.to_dict()
                user_consents.append(user_consents_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if custom_name is not UNSET:
            field_dict["customName"] = custom_name
        if is_on is not UNSET:
            field_dict["isOn"] = is_on
        if light_level is not UNSET:
            field_dict["lightLevel"] = light_level
        if color_temperature is not UNSET:
            field_dict["colorTemperature"] = color_temperature
        if color_hue is not UNSET:
            field_dict["colorHue"] = color_hue
        if color_saturation is not UNSET:
            field_dict["colorSaturation"] = color_saturation
        if startup_on_off is not UNSET:
            field_dict["startupOnOff"] = startup_on_off
        if startup_temperature is not UNSET:
            field_dict["startupTemperature"] = startup_temperature
        if device_on_behavior is not UNSET:
            field_dict["deviceOnBehavior"] = device_on_behavior
        if blinds_target_level is not UNSET:
            field_dict["blindsTargetLevel"] = blinds_target_level
        if blinds_target_tilt is not UNSET:
            field_dict["blindsTargetTilt"] = blinds_target_tilt
        if blinds_state is not UNSET:
            field_dict["blindsState"] = blinds_state
        if child_lock is not UNSET:
            field_dict["childLock"] = child_lock
        if status_light is not UNSET:
            field_dict["statusLight"] = status_light
        if energy_consumed_at_last_reset is not UNSET:
            field_dict["energyConsumedAtLastReset"] = energy_consumed_at_last_reset
        if fan_mode is not UNSET:
            field_dict["fanMode"] = fan_mode
        if motor_state is not UNSET:
            field_dict["motorState"] = motor_state
        if volume is not UNSET:
            field_dict["volume"] = volume
        if playback is not UNSET:
            field_dict["playback"] = playback
        if control_mode is not UNSET:
            field_dict["controlMode"] = control_mode
        if sensor_config is not UNSET:
            field_dict["sensorConfig"] = sensor_config
        if circadian_presets is not UNSET:
            field_dict["circadianPresets"] = circadian_presets
        if coordinates is not UNSET:
            field_dict["coordinates"] = coordinates
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if country_code is not UNSET:
            field_dict["countryCode"] = country_code
        if log_level is not UNSET:
            field_dict["logLevel"] = log_level
        if permitting_join is not UNSET:
            field_dict["permittingJoin"] = permitting_join
        if user_consents is not UNSET:
            field_dict["userConsents"] = user_consents

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.adaptive_schedule_entry import AdaptiveScheduleEntry
        from ..models.coordinates import Coordinates
        from ..models.device_attributes_patch_user_consents_item import (
            DeviceAttributesPatchUserConsentsItem,
        )
        from ..models.device_on_behavior import DeviceOnBehavior
        from ..models.sensor_config import SensorConfig

        d = dict(src_dict)
        custom_name = d.pop("customName", UNSET)

        is_on = d.pop("isOn", UNSET)

        light_level = d.pop("lightLevel", UNSET)

        color_temperature = d.pop("colorTemperature", UNSET)

        color_hue = d.pop("colorHue", UNSET)

        color_saturation = d.pop("colorSaturation", UNSET)

        startup_on_off = d.pop("startupOnOff", UNSET)

        startup_temperature = d.pop("startupTemperature", UNSET)

        _device_on_behavior = d.pop("deviceOnBehavior", UNSET)
        device_on_behavior: DeviceOnBehavior | Unset
        if isinstance(_device_on_behavior, Unset):
            device_on_behavior = UNSET
        else:
            device_on_behavior = DeviceOnBehavior.from_dict(_device_on_behavior)

        blinds_target_level = d.pop("blindsTargetLevel", UNSET)

        blinds_target_tilt = d.pop("blindsTargetTilt", UNSET)

        blinds_state = d.pop("blindsState", UNSET)

        child_lock = d.pop("childLock", UNSET)

        status_light = d.pop("statusLight", UNSET)

        energy_consumed_at_last_reset = d.pop("energyConsumedAtLastReset", UNSET)

        fan_mode = d.pop("fanMode", UNSET)

        motor_state = d.pop("motorState", UNSET)

        volume = d.pop("volume", UNSET)

        playback = d.pop("playback", UNSET)

        control_mode = d.pop("controlMode", UNSET)

        _sensor_config = d.pop("sensorConfig", UNSET)
        sensor_config: SensorConfig | Unset
        if isinstance(_sensor_config, Unset):
            sensor_config = UNSET
        else:
            sensor_config = SensorConfig.from_dict(_sensor_config)

        _circadian_presets = d.pop("circadianPresets", UNSET)
        circadian_presets: list[AdaptiveScheduleEntry] | Unset = UNSET
        if _circadian_presets is not UNSET:
            circadian_presets = []
            for circadian_presets_item_data in _circadian_presets:
                circadian_presets_item = AdaptiveScheduleEntry.from_dict(
                    circadian_presets_item_data
                )

                circadian_presets.append(circadian_presets_item)

        _coordinates = d.pop("coordinates", UNSET)
        coordinates: Coordinates | Unset
        if isinstance(_coordinates, Unset):
            coordinates = UNSET
        else:
            coordinates = Coordinates.from_dict(_coordinates)

        timezone = d.pop("timezone", UNSET)

        country_code = d.pop("countryCode", UNSET)

        log_level = d.pop("logLevel", UNSET)

        permitting_join = d.pop("permittingJoin", UNSET)

        _user_consents = d.pop("userConsents", UNSET)
        user_consents: list[DeviceAttributesPatchUserConsentsItem] | Unset = UNSET
        if _user_consents is not UNSET:
            user_consents = []
            for user_consents_item_data in _user_consents:
                user_consents_item = DeviceAttributesPatchUserConsentsItem.from_dict(
                    user_consents_item_data
                )

                user_consents.append(user_consents_item)

        device_attributes_patch = cls(
            custom_name=custom_name,
            is_on=is_on,
            light_level=light_level,
            color_temperature=color_temperature,
            color_hue=color_hue,
            color_saturation=color_saturation,
            startup_on_off=startup_on_off,
            startup_temperature=startup_temperature,
            device_on_behavior=device_on_behavior,
            blinds_target_level=blinds_target_level,
            blinds_target_tilt=blinds_target_tilt,
            blinds_state=blinds_state,
            child_lock=child_lock,
            status_light=status_light,
            energy_consumed_at_last_reset=energy_consumed_at_last_reset,
            fan_mode=fan_mode,
            motor_state=motor_state,
            volume=volume,
            playback=playback,
            control_mode=control_mode,
            sensor_config=sensor_config,
            circadian_presets=circadian_presets,
            coordinates=coordinates,
            timezone=timezone,
            country_code=country_code,
            log_level=log_level,
            permitting_join=permitting_join,
            user_consents=user_consents,
        )

        device_attributes_patch.additional_properties = d
        return device_attributes_patch

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
