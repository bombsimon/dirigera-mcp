from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adaptive_schedule_entry import AdaptiveScheduleEntry
    from ..models.coordinates import Coordinates
    from ..models.device_attributes_playback_available_actions import (
        DeviceAttributesPlaybackAvailableActions,
    )
    from ..models.device_attributes_playback_modes import DeviceAttributesPlaybackModes
    from ..models.device_attributes_playback_position import (
        DeviceAttributesPlaybackPosition,
    )
    from ..models.device_attributes_user_consents_item import (
        DeviceAttributesUserConsentsItem,
    )
    from ..models.device_on_behavior import DeviceOnBehavior
    from ..models.playback_audio import PlaybackAudio
    from ..models.sensor_config import SensorConfig


T = TypeVar("T", bound="DeviceAttributes")


@_attrs_define
class DeviceAttributes:
    """Attributes of every device kind combined into one object, since the hub
    reports them in one flat map. Only the six identifying attributes are always
    present. The rest depend on the kind and are grouped below by the device kind
    that has them.

        Attributes:
            custom_name (str): Name given in the IKEA app.
            model (str):
            manufacturer (str):
            firmware_version (str):
            hardware_version (str):
            serial_number (str):
            product_code (str | Unset):
            discriminator (int | Unset): Matter pairing discriminator.
            qr_code (str | Unset): Matter pairing QR code payload.
            setup_code (str | Unset): Matter pairing setup code.
            window_open (bool | Unset):
            identify_started (datetime.datetime | Unset):
            identify_period (int | Unset):
            permitting_join (bool | Unset):
            ota_status (str | Unset): Known values: `upToDate`, `updateAvailable`.
            ota_state (str | Unset): Known values: `batteryCheckFailed`, `checkFailed`, `checkInProgress`,
                `downloadFailed`, `downloadInProgress`, `readyToCheck`, `readyToDownload`,
                `readyToUpdate`, `updateComplete`, `updateFailed`, `updateInProgress`.
            ota_progress (int | Unset):
            ota_policy (str | Unset): Known values: `autoUpdate`, `autoDownload`.
            ota_schedule_start (str | Unset): Time of day as `HH:MM`.
            ota_schedule_end (str | Unset): Time of day as `HH:MM`.
            battery_percentage (int | Unset):
            is_on (bool | Unset): Lights, outlets, controllers and the hub.
            light_level (int | Unset): Brightness in percent. Turn a light off with `isOn` instead of `0`.
            startup_on_off (str | Unset): State after a power outage. Known values: `startOn`, `startOff`, `startPrevious`,
                `startToggle`.
            start_up_current_level (int | Unset):
            color_mode (str | Unset): Whether the light shows a white temperature or a color. Known values: `temperature`,
                `color`.
            color_temperature (int | Unset): Color temperature in Kelvin.
            color_temperature_min (int | Unset): The coolest temperature in Kelvin. Despite the name this is the higher
                number.
            color_temperature_max (int | Unset): The warmest temperature in Kelvin. Despite the name this is the lower
                number.
            startup_temperature (int | Unset): Temperature after a power outage, `-1` keeps the previous one.
            color_hue (float | Unset):
            color_saturation (float | Unset):
            device_on_behavior (DeviceOnBehavior | Unset): What a light does when turned on. The hub doesn't check that
                `profileId`
                exists, and deleting a profile leaves lights pointing at it.
            current_active_power (float | Unset): Outlets with energy metering, in watts.
            current_amps (float | Unset):
            current_voltage (float | Unset):
            total_energy_consumed (float | Unset): Kilowatt hours.
            total_energy_consumed_last_updated (datetime.datetime | Unset):
            energy_consumed_at_last_reset (float | Unset): Send `0` to reset the energy counter.
            time_of_last_energy_reset (datetime.datetime | Unset):
            child_lock (bool | Unset): Outlets and air purifiers.
            status_light (bool | Unset): Outlets and air purifiers.
            blinds_target_level (int | Unset): Blinds, in percent closed.
            blinds_current_level (int | Unset):
            blinds_state (str | Unset): Known values: `stopped`, `up`, `down`, and an empty string on remotes.
            control_mode (str | Unset): Generic switches. Known values: `light`, `speaker`, `blind`, `shortcut`.
            switch_group (int | Unset):
            switch_label (str | Unset):
            circadian_presets (list[AdaptiveScheduleEntry] | Unset): Remotes and motion sensors. Daily schedule of light
                level and temperature.
            is_detected (bool | Unset): Motion and occupancy sensors.
            motion_detected_delay (int | Unset):
            sensor_config (SensorConfig | Unset): When a motion or occupancy sensor turns its lights on, and for how long. A
                patch can send any subset, the hub keeps the rest.
            is_open (bool | Unset): Door and window sensors.
            water_leak_detected (bool | Unset): Water leak sensors.
            illuminance (float | Unset): Light sensors, in lux.
            max_illuminance (float | Unset):
            min_illuminance (float | Unset):
            current_temperature (float | Unset): Environment sensors, in degrees Celsius.
            current_rh (float | Unset): Relative humidity in percent.
            current_pm25 (float | Unset): Environment sensors and air purifiers, in µg/m³.
            max_measured_pm25 (float | Unset):
            min_measured_pm25 (float | Unset):
            voc_index (float | Unset):
            current_co2 (float | Unset): Parts per million.
            max_measured_co2 (float | Unset):
            min_measured_co2 (float | Unset):
            fan_mode (str | Unset): Air purifiers. Known values: `auto`, `low`, `medium`, `high`, `on`, `off`.
            fan_mode_sequence (str | Unset):
            motor_state (int | Unset): Fan speed, `0` is off.
            motor_runtime (int | Unset): Minutes.
            filter_elapsed_time (int | Unset): Minutes.
            filter_alarm_status (bool | Unset):
            filter_lifetime (int | Unset): Minutes.
            playback (str | Unset): Speakers. Known values: `playbackIdle`, `playbackPlaying`, `playbackPaused`,
                `playbackNext`, `playbackPrevious`, `playbackBuffering`. Send `playbackNext`
                or `playbackPrevious` to skip.
            playback_last_changed_timestamp (datetime.datetime | Unset):
            playback_audio (PlaybackAudio | Unset):
            playback_position (DeviceAttributesPlaybackPosition | Unset):
            playback_available_actions (DeviceAttributesPlaybackAvailableActions | Unset):
            playback_modes (DeviceAttributesPlaybackModes | Unset):
            volume (int | Unset):
            is_muted (bool | Unset):
            audio_group (str | Unset):
            backend_connected (bool | Unset): Hub only.
            backend_connection_persistent (bool | Unset):
            backend_onboarding_complete (bool | Unset):
            backend_region (str | Unset):
            backend_country_code (str | Unset):
            user_consents (list[DeviceAttributesUserConsentsItem] | Unset):
            log_level (int | Unset):
            coredump (bool | Unset):
            timezone (str | Unset):
            country_code (str | Unset):
            coordinates (Coordinates | Unset): Hub location, used for sunrise and sunset. Send an empty object to clear it.
            next_sun_rise (datetime.datetime | Unset):
            next_sun_set (datetime.datetime | Unset):
            sun_position (str | Unset):
            homestate (str | Unset): Known values: `home`, `away`.
            current_ac_frequency (int | Unset):
            relative_position (list[str] | Unset): Where an endpoint sits on a multi-part device.
    """

    custom_name: str
    model: str
    manufacturer: str
    firmware_version: str
    hardware_version: str
    serial_number: str
    product_code: str | Unset = UNSET
    discriminator: int | Unset = UNSET
    qr_code: str | Unset = UNSET
    setup_code: str | Unset = UNSET
    window_open: bool | Unset = UNSET
    identify_started: datetime.datetime | Unset = UNSET
    identify_period: int | Unset = UNSET
    permitting_join: bool | Unset = UNSET
    ota_status: str | Unset = UNSET
    ota_state: str | Unset = UNSET
    ota_progress: int | Unset = UNSET
    ota_policy: str | Unset = UNSET
    ota_schedule_start: str | Unset = UNSET
    ota_schedule_end: str | Unset = UNSET
    battery_percentage: int | Unset = UNSET
    is_on: bool | Unset = UNSET
    light_level: int | Unset = UNSET
    startup_on_off: str | Unset = UNSET
    start_up_current_level: int | Unset = UNSET
    color_mode: str | Unset = UNSET
    color_temperature: int | Unset = UNSET
    color_temperature_min: int | Unset = UNSET
    color_temperature_max: int | Unset = UNSET
    startup_temperature: int | Unset = UNSET
    color_hue: float | Unset = UNSET
    color_saturation: float | Unset = UNSET
    device_on_behavior: DeviceOnBehavior | Unset = UNSET
    current_active_power: float | Unset = UNSET
    current_amps: float | Unset = UNSET
    current_voltage: float | Unset = UNSET
    total_energy_consumed: float | Unset = UNSET
    total_energy_consumed_last_updated: datetime.datetime | Unset = UNSET
    energy_consumed_at_last_reset: float | Unset = UNSET
    time_of_last_energy_reset: datetime.datetime | Unset = UNSET
    child_lock: bool | Unset = UNSET
    status_light: bool | Unset = UNSET
    blinds_target_level: int | Unset = UNSET
    blinds_current_level: int | Unset = UNSET
    blinds_state: str | Unset = UNSET
    control_mode: str | Unset = UNSET
    switch_group: int | Unset = UNSET
    switch_label: str | Unset = UNSET
    circadian_presets: list[AdaptiveScheduleEntry] | Unset = UNSET
    is_detected: bool | Unset = UNSET
    motion_detected_delay: int | Unset = UNSET
    sensor_config: SensorConfig | Unset = UNSET
    is_open: bool | Unset = UNSET
    water_leak_detected: bool | Unset = UNSET
    illuminance: float | Unset = UNSET
    max_illuminance: float | Unset = UNSET
    min_illuminance: float | Unset = UNSET
    current_temperature: float | Unset = UNSET
    current_rh: float | Unset = UNSET
    current_pm25: float | Unset = UNSET
    max_measured_pm25: float | Unset = UNSET
    min_measured_pm25: float | Unset = UNSET
    voc_index: float | Unset = UNSET
    current_co2: float | Unset = UNSET
    max_measured_co2: float | Unset = UNSET
    min_measured_co2: float | Unset = UNSET
    fan_mode: str | Unset = UNSET
    fan_mode_sequence: str | Unset = UNSET
    motor_state: int | Unset = UNSET
    motor_runtime: int | Unset = UNSET
    filter_elapsed_time: int | Unset = UNSET
    filter_alarm_status: bool | Unset = UNSET
    filter_lifetime: int | Unset = UNSET
    playback: str | Unset = UNSET
    playback_last_changed_timestamp: datetime.datetime | Unset = UNSET
    playback_audio: PlaybackAudio | Unset = UNSET
    playback_position: DeviceAttributesPlaybackPosition | Unset = UNSET
    playback_available_actions: DeviceAttributesPlaybackAvailableActions | Unset = UNSET
    playback_modes: DeviceAttributesPlaybackModes | Unset = UNSET
    volume: int | Unset = UNSET
    is_muted: bool | Unset = UNSET
    audio_group: str | Unset = UNSET
    backend_connected: bool | Unset = UNSET
    backend_connection_persistent: bool | Unset = UNSET
    backend_onboarding_complete: bool | Unset = UNSET
    backend_region: str | Unset = UNSET
    backend_country_code: str | Unset = UNSET
    user_consents: list[DeviceAttributesUserConsentsItem] | Unset = UNSET
    log_level: int | Unset = UNSET
    coredump: bool | Unset = UNSET
    timezone: str | Unset = UNSET
    country_code: str | Unset = UNSET
    coordinates: Coordinates | Unset = UNSET
    next_sun_rise: datetime.datetime | Unset = UNSET
    next_sun_set: datetime.datetime | Unset = UNSET
    sun_position: str | Unset = UNSET
    homestate: str | Unset = UNSET
    current_ac_frequency: int | Unset = UNSET
    relative_position: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        custom_name = self.custom_name

        model = self.model

        manufacturer = self.manufacturer

        firmware_version = self.firmware_version

        hardware_version = self.hardware_version

        serial_number = self.serial_number

        product_code = self.product_code

        discriminator = self.discriminator

        qr_code = self.qr_code

        setup_code = self.setup_code

        window_open = self.window_open

        identify_started: str | Unset = UNSET
        if not isinstance(self.identify_started, Unset):
            identify_started = self.identify_started.isoformat()

        identify_period = self.identify_period

        permitting_join = self.permitting_join

        ota_status = self.ota_status

        ota_state = self.ota_state

        ota_progress = self.ota_progress

        ota_policy = self.ota_policy

        ota_schedule_start = self.ota_schedule_start

        ota_schedule_end = self.ota_schedule_end

        battery_percentage = self.battery_percentage

        is_on = self.is_on

        light_level = self.light_level

        startup_on_off = self.startup_on_off

        start_up_current_level = self.start_up_current_level

        color_mode = self.color_mode

        color_temperature = self.color_temperature

        color_temperature_min = self.color_temperature_min

        color_temperature_max = self.color_temperature_max

        startup_temperature = self.startup_temperature

        color_hue = self.color_hue

        color_saturation = self.color_saturation

        device_on_behavior: dict[str, Any] | Unset = UNSET
        if not isinstance(self.device_on_behavior, Unset):
            device_on_behavior = self.device_on_behavior.to_dict()

        current_active_power = self.current_active_power

        current_amps = self.current_amps

        current_voltage = self.current_voltage

        total_energy_consumed = self.total_energy_consumed

        total_energy_consumed_last_updated: str | Unset = UNSET
        if not isinstance(self.total_energy_consumed_last_updated, Unset):
            total_energy_consumed_last_updated = (
                self.total_energy_consumed_last_updated.isoformat()
            )

        energy_consumed_at_last_reset = self.energy_consumed_at_last_reset

        time_of_last_energy_reset: str | Unset = UNSET
        if not isinstance(self.time_of_last_energy_reset, Unset):
            time_of_last_energy_reset = self.time_of_last_energy_reset.isoformat()

        child_lock = self.child_lock

        status_light = self.status_light

        blinds_target_level = self.blinds_target_level

        blinds_current_level = self.blinds_current_level

        blinds_state = self.blinds_state

        control_mode = self.control_mode

        switch_group = self.switch_group

        switch_label = self.switch_label

        circadian_presets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.circadian_presets, Unset):
            circadian_presets = []
            for circadian_presets_item_data in self.circadian_presets:
                circadian_presets_item = circadian_presets_item_data.to_dict()
                circadian_presets.append(circadian_presets_item)

        is_detected = self.is_detected

        motion_detected_delay = self.motion_detected_delay

        sensor_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sensor_config, Unset):
            sensor_config = self.sensor_config.to_dict()

        is_open = self.is_open

        water_leak_detected = self.water_leak_detected

        illuminance = self.illuminance

        max_illuminance = self.max_illuminance

        min_illuminance = self.min_illuminance

        current_temperature = self.current_temperature

        current_rh = self.current_rh

        current_pm25 = self.current_pm25

        max_measured_pm25 = self.max_measured_pm25

        min_measured_pm25 = self.min_measured_pm25

        voc_index = self.voc_index

        current_co2 = self.current_co2

        max_measured_co2 = self.max_measured_co2

        min_measured_co2 = self.min_measured_co2

        fan_mode = self.fan_mode

        fan_mode_sequence = self.fan_mode_sequence

        motor_state = self.motor_state

        motor_runtime = self.motor_runtime

        filter_elapsed_time = self.filter_elapsed_time

        filter_alarm_status = self.filter_alarm_status

        filter_lifetime = self.filter_lifetime

        playback = self.playback

        playback_last_changed_timestamp: str | Unset = UNSET
        if not isinstance(self.playback_last_changed_timestamp, Unset):
            playback_last_changed_timestamp = (
                self.playback_last_changed_timestamp.isoformat()
            )

        playback_audio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.playback_audio, Unset):
            playback_audio = self.playback_audio.to_dict()

        playback_position: dict[str, Any] | Unset = UNSET
        if not isinstance(self.playback_position, Unset):
            playback_position = self.playback_position.to_dict()

        playback_available_actions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.playback_available_actions, Unset):
            playback_available_actions = self.playback_available_actions.to_dict()

        playback_modes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.playback_modes, Unset):
            playback_modes = self.playback_modes.to_dict()

        volume = self.volume

        is_muted = self.is_muted

        audio_group = self.audio_group

        backend_connected = self.backend_connected

        backend_connection_persistent = self.backend_connection_persistent

        backend_onboarding_complete = self.backend_onboarding_complete

        backend_region = self.backend_region

        backend_country_code = self.backend_country_code

        user_consents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.user_consents, Unset):
            user_consents = []
            for user_consents_item_data in self.user_consents:
                user_consents_item = user_consents_item_data.to_dict()
                user_consents.append(user_consents_item)

        log_level = self.log_level

        coredump = self.coredump

        timezone = self.timezone

        country_code = self.country_code

        coordinates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coordinates, Unset):
            coordinates = self.coordinates.to_dict()

        next_sun_rise: str | Unset = UNSET
        if not isinstance(self.next_sun_rise, Unset):
            next_sun_rise = self.next_sun_rise.isoformat()

        next_sun_set: str | Unset = UNSET
        if not isinstance(self.next_sun_set, Unset):
            next_sun_set = self.next_sun_set.isoformat()

        sun_position = self.sun_position

        homestate = self.homestate

        current_ac_frequency = self.current_ac_frequency

        relative_position: list[str] | Unset = UNSET
        if not isinstance(self.relative_position, Unset):
            relative_position = self.relative_position

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "customName": custom_name,
                "model": model,
                "manufacturer": manufacturer,
                "firmwareVersion": firmware_version,
                "hardwareVersion": hardware_version,
                "serialNumber": serial_number,
            }
        )
        if product_code is not UNSET:
            field_dict["productCode"] = product_code
        if discriminator is not UNSET:
            field_dict["discriminator"] = discriminator
        if qr_code is not UNSET:
            field_dict["qrCode"] = qr_code
        if setup_code is not UNSET:
            field_dict["setupCode"] = setup_code
        if window_open is not UNSET:
            field_dict["windowOpen"] = window_open
        if identify_started is not UNSET:
            field_dict["identifyStarted"] = identify_started
        if identify_period is not UNSET:
            field_dict["identifyPeriod"] = identify_period
        if permitting_join is not UNSET:
            field_dict["permittingJoin"] = permitting_join
        if ota_status is not UNSET:
            field_dict["otaStatus"] = ota_status
        if ota_state is not UNSET:
            field_dict["otaState"] = ota_state
        if ota_progress is not UNSET:
            field_dict["otaProgress"] = ota_progress
        if ota_policy is not UNSET:
            field_dict["otaPolicy"] = ota_policy
        if ota_schedule_start is not UNSET:
            field_dict["otaScheduleStart"] = ota_schedule_start
        if ota_schedule_end is not UNSET:
            field_dict["otaScheduleEnd"] = ota_schedule_end
        if battery_percentage is not UNSET:
            field_dict["batteryPercentage"] = battery_percentage
        if is_on is not UNSET:
            field_dict["isOn"] = is_on
        if light_level is not UNSET:
            field_dict["lightLevel"] = light_level
        if startup_on_off is not UNSET:
            field_dict["startupOnOff"] = startup_on_off
        if start_up_current_level is not UNSET:
            field_dict["startUpCurrentLevel"] = start_up_current_level
        if color_mode is not UNSET:
            field_dict["colorMode"] = color_mode
        if color_temperature is not UNSET:
            field_dict["colorTemperature"] = color_temperature
        if color_temperature_min is not UNSET:
            field_dict["colorTemperatureMin"] = color_temperature_min
        if color_temperature_max is not UNSET:
            field_dict["colorTemperatureMax"] = color_temperature_max
        if startup_temperature is not UNSET:
            field_dict["startupTemperature"] = startup_temperature
        if color_hue is not UNSET:
            field_dict["colorHue"] = color_hue
        if color_saturation is not UNSET:
            field_dict["colorSaturation"] = color_saturation
        if device_on_behavior is not UNSET:
            field_dict["deviceOnBehavior"] = device_on_behavior
        if current_active_power is not UNSET:
            field_dict["currentActivePower"] = current_active_power
        if current_amps is not UNSET:
            field_dict["currentAmps"] = current_amps
        if current_voltage is not UNSET:
            field_dict["currentVoltage"] = current_voltage
        if total_energy_consumed is not UNSET:
            field_dict["totalEnergyConsumed"] = total_energy_consumed
        if total_energy_consumed_last_updated is not UNSET:
            field_dict["totalEnergyConsumedLastUpdated"] = (
                total_energy_consumed_last_updated
            )
        if energy_consumed_at_last_reset is not UNSET:
            field_dict["energyConsumedAtLastReset"] = energy_consumed_at_last_reset
        if time_of_last_energy_reset is not UNSET:
            field_dict["timeOfLastEnergyReset"] = time_of_last_energy_reset
        if child_lock is not UNSET:
            field_dict["childLock"] = child_lock
        if status_light is not UNSET:
            field_dict["statusLight"] = status_light
        if blinds_target_level is not UNSET:
            field_dict["blindsTargetLevel"] = blinds_target_level
        if blinds_current_level is not UNSET:
            field_dict["blindsCurrentLevel"] = blinds_current_level
        if blinds_state is not UNSET:
            field_dict["blindsState"] = blinds_state
        if control_mode is not UNSET:
            field_dict["controlMode"] = control_mode
        if switch_group is not UNSET:
            field_dict["switchGroup"] = switch_group
        if switch_label is not UNSET:
            field_dict["switchLabel"] = switch_label
        if circadian_presets is not UNSET:
            field_dict["circadianPresets"] = circadian_presets
        if is_detected is not UNSET:
            field_dict["isDetected"] = is_detected
        if motion_detected_delay is not UNSET:
            field_dict["motionDetectedDelay"] = motion_detected_delay
        if sensor_config is not UNSET:
            field_dict["sensorConfig"] = sensor_config
        if is_open is not UNSET:
            field_dict["isOpen"] = is_open
        if water_leak_detected is not UNSET:
            field_dict["waterLeakDetected"] = water_leak_detected
        if illuminance is not UNSET:
            field_dict["illuminance"] = illuminance
        if max_illuminance is not UNSET:
            field_dict["maxIlluminance"] = max_illuminance
        if min_illuminance is not UNSET:
            field_dict["minIlluminance"] = min_illuminance
        if current_temperature is not UNSET:
            field_dict["currentTemperature"] = current_temperature
        if current_rh is not UNSET:
            field_dict["currentRH"] = current_rh
        if current_pm25 is not UNSET:
            field_dict["currentPM25"] = current_pm25
        if max_measured_pm25 is not UNSET:
            field_dict["maxMeasuredPM25"] = max_measured_pm25
        if min_measured_pm25 is not UNSET:
            field_dict["minMeasuredPM25"] = min_measured_pm25
        if voc_index is not UNSET:
            field_dict["vocIndex"] = voc_index
        if current_co2 is not UNSET:
            field_dict["currentCO2"] = current_co2
        if max_measured_co2 is not UNSET:
            field_dict["maxMeasuredCO2"] = max_measured_co2
        if min_measured_co2 is not UNSET:
            field_dict["minMeasuredCO2"] = min_measured_co2
        if fan_mode is not UNSET:
            field_dict["fanMode"] = fan_mode
        if fan_mode_sequence is not UNSET:
            field_dict["fanModeSequence"] = fan_mode_sequence
        if motor_state is not UNSET:
            field_dict["motorState"] = motor_state
        if motor_runtime is not UNSET:
            field_dict["motorRuntime"] = motor_runtime
        if filter_elapsed_time is not UNSET:
            field_dict["filterElapsedTime"] = filter_elapsed_time
        if filter_alarm_status is not UNSET:
            field_dict["filterAlarmStatus"] = filter_alarm_status
        if filter_lifetime is not UNSET:
            field_dict["filterLifetime"] = filter_lifetime
        if playback is not UNSET:
            field_dict["playback"] = playback
        if playback_last_changed_timestamp is not UNSET:
            field_dict["playbackLastChangedTimestamp"] = playback_last_changed_timestamp
        if playback_audio is not UNSET:
            field_dict["playbackAudio"] = playback_audio
        if playback_position is not UNSET:
            field_dict["playbackPosition"] = playback_position
        if playback_available_actions is not UNSET:
            field_dict["playbackAvailableActions"] = playback_available_actions
        if playback_modes is not UNSET:
            field_dict["playbackModes"] = playback_modes
        if volume is not UNSET:
            field_dict["volume"] = volume
        if is_muted is not UNSET:
            field_dict["isMuted"] = is_muted
        if audio_group is not UNSET:
            field_dict["audioGroup"] = audio_group
        if backend_connected is not UNSET:
            field_dict["backendConnected"] = backend_connected
        if backend_connection_persistent is not UNSET:
            field_dict["backendConnectionPersistent"] = backend_connection_persistent
        if backend_onboarding_complete is not UNSET:
            field_dict["backendOnboardingComplete"] = backend_onboarding_complete
        if backend_region is not UNSET:
            field_dict["backendRegion"] = backend_region
        if backend_country_code is not UNSET:
            field_dict["backendCountryCode"] = backend_country_code
        if user_consents is not UNSET:
            field_dict["userConsents"] = user_consents
        if log_level is not UNSET:
            field_dict["logLevel"] = log_level
        if coredump is not UNSET:
            field_dict["coredump"] = coredump
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if country_code is not UNSET:
            field_dict["countryCode"] = country_code
        if coordinates is not UNSET:
            field_dict["coordinates"] = coordinates
        if next_sun_rise is not UNSET:
            field_dict["nextSunRise"] = next_sun_rise
        if next_sun_set is not UNSET:
            field_dict["nextSunSet"] = next_sun_set
        if sun_position is not UNSET:
            field_dict["sunPosition"] = sun_position
        if homestate is not UNSET:
            field_dict["homestate"] = homestate
        if current_ac_frequency is not UNSET:
            field_dict["currentAcFrequency"] = current_ac_frequency
        if relative_position is not UNSET:
            field_dict["relativePosition"] = relative_position

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.adaptive_schedule_entry import AdaptiveScheduleEntry
        from ..models.coordinates import Coordinates
        from ..models.device_attributes_playback_available_actions import (
            DeviceAttributesPlaybackAvailableActions,
        )
        from ..models.device_attributes_playback_modes import (
            DeviceAttributesPlaybackModes,
        )
        from ..models.device_attributes_playback_position import (
            DeviceAttributesPlaybackPosition,
        )
        from ..models.device_attributes_user_consents_item import (
            DeviceAttributesUserConsentsItem,
        )
        from ..models.device_on_behavior import DeviceOnBehavior
        from ..models.playback_audio import PlaybackAudio
        from ..models.sensor_config import SensorConfig

        d = dict(src_dict)
        custom_name = d.pop("customName")

        model = d.pop("model")

        manufacturer = d.pop("manufacturer")

        firmware_version = d.pop("firmwareVersion")

        hardware_version = d.pop("hardwareVersion")

        serial_number = d.pop("serialNumber")

        product_code = d.pop("productCode", UNSET)

        discriminator = d.pop("discriminator", UNSET)

        qr_code = d.pop("qrCode", UNSET)

        setup_code = d.pop("setupCode", UNSET)

        window_open = d.pop("windowOpen", UNSET)

        _identify_started = d.pop("identifyStarted", UNSET)
        identify_started: datetime.datetime | Unset
        if isinstance(_identify_started, Unset):
            identify_started = UNSET
        else:
            identify_started = datetime.datetime.fromisoformat(_identify_started)

        identify_period = d.pop("identifyPeriod", UNSET)

        permitting_join = d.pop("permittingJoin", UNSET)

        ota_status = d.pop("otaStatus", UNSET)

        ota_state = d.pop("otaState", UNSET)

        ota_progress = d.pop("otaProgress", UNSET)

        ota_policy = d.pop("otaPolicy", UNSET)

        ota_schedule_start = d.pop("otaScheduleStart", UNSET)

        ota_schedule_end = d.pop("otaScheduleEnd", UNSET)

        battery_percentage = d.pop("batteryPercentage", UNSET)

        is_on = d.pop("isOn", UNSET)

        light_level = d.pop("lightLevel", UNSET)

        startup_on_off = d.pop("startupOnOff", UNSET)

        start_up_current_level = d.pop("startUpCurrentLevel", UNSET)

        color_mode = d.pop("colorMode", UNSET)

        color_temperature = d.pop("colorTemperature", UNSET)

        color_temperature_min = d.pop("colorTemperatureMin", UNSET)

        color_temperature_max = d.pop("colorTemperatureMax", UNSET)

        startup_temperature = d.pop("startupTemperature", UNSET)

        color_hue = d.pop("colorHue", UNSET)

        color_saturation = d.pop("colorSaturation", UNSET)

        _device_on_behavior = d.pop("deviceOnBehavior", UNSET)
        device_on_behavior: DeviceOnBehavior | Unset
        if isinstance(_device_on_behavior, Unset):
            device_on_behavior = UNSET
        else:
            device_on_behavior = DeviceOnBehavior.from_dict(_device_on_behavior)

        current_active_power = d.pop("currentActivePower", UNSET)

        current_amps = d.pop("currentAmps", UNSET)

        current_voltage = d.pop("currentVoltage", UNSET)

        total_energy_consumed = d.pop("totalEnergyConsumed", UNSET)

        _total_energy_consumed_last_updated = d.pop(
            "totalEnergyConsumedLastUpdated", UNSET
        )
        total_energy_consumed_last_updated: datetime.datetime | Unset
        if isinstance(_total_energy_consumed_last_updated, Unset):
            total_energy_consumed_last_updated = UNSET
        else:
            total_energy_consumed_last_updated = datetime.datetime.fromisoformat(
                _total_energy_consumed_last_updated
            )

        energy_consumed_at_last_reset = d.pop("energyConsumedAtLastReset", UNSET)

        _time_of_last_energy_reset = d.pop("timeOfLastEnergyReset", UNSET)
        time_of_last_energy_reset: datetime.datetime | Unset
        if isinstance(_time_of_last_energy_reset, Unset):
            time_of_last_energy_reset = UNSET
        else:
            time_of_last_energy_reset = datetime.datetime.fromisoformat(
                _time_of_last_energy_reset
            )

        child_lock = d.pop("childLock", UNSET)

        status_light = d.pop("statusLight", UNSET)

        blinds_target_level = d.pop("blindsTargetLevel", UNSET)

        blinds_current_level = d.pop("blindsCurrentLevel", UNSET)

        blinds_state = d.pop("blindsState", UNSET)

        control_mode = d.pop("controlMode", UNSET)

        switch_group = d.pop("switchGroup", UNSET)

        switch_label = d.pop("switchLabel", UNSET)

        _circadian_presets = d.pop("circadianPresets", UNSET)
        circadian_presets: list[AdaptiveScheduleEntry] | Unset = UNSET
        if _circadian_presets is not UNSET:
            circadian_presets = []
            for circadian_presets_item_data in _circadian_presets:
                circadian_presets_item = AdaptiveScheduleEntry.from_dict(
                    circadian_presets_item_data
                )

                circadian_presets.append(circadian_presets_item)

        is_detected = d.pop("isDetected", UNSET)

        motion_detected_delay = d.pop("motionDetectedDelay", UNSET)

        _sensor_config = d.pop("sensorConfig", UNSET)
        sensor_config: SensorConfig | Unset
        if isinstance(_sensor_config, Unset):
            sensor_config = UNSET
        else:
            sensor_config = SensorConfig.from_dict(_sensor_config)

        is_open = d.pop("isOpen", UNSET)

        water_leak_detected = d.pop("waterLeakDetected", UNSET)

        illuminance = d.pop("illuminance", UNSET)

        max_illuminance = d.pop("maxIlluminance", UNSET)

        min_illuminance = d.pop("minIlluminance", UNSET)

        current_temperature = d.pop("currentTemperature", UNSET)

        current_rh = d.pop("currentRH", UNSET)

        current_pm25 = d.pop("currentPM25", UNSET)

        max_measured_pm25 = d.pop("maxMeasuredPM25", UNSET)

        min_measured_pm25 = d.pop("minMeasuredPM25", UNSET)

        voc_index = d.pop("vocIndex", UNSET)

        current_co2 = d.pop("currentCO2", UNSET)

        max_measured_co2 = d.pop("maxMeasuredCO2", UNSET)

        min_measured_co2 = d.pop("minMeasuredCO2", UNSET)

        fan_mode = d.pop("fanMode", UNSET)

        fan_mode_sequence = d.pop("fanModeSequence", UNSET)

        motor_state = d.pop("motorState", UNSET)

        motor_runtime = d.pop("motorRuntime", UNSET)

        filter_elapsed_time = d.pop("filterElapsedTime", UNSET)

        filter_alarm_status = d.pop("filterAlarmStatus", UNSET)

        filter_lifetime = d.pop("filterLifetime", UNSET)

        playback = d.pop("playback", UNSET)

        _playback_last_changed_timestamp = d.pop("playbackLastChangedTimestamp", UNSET)
        playback_last_changed_timestamp: datetime.datetime | Unset
        if isinstance(_playback_last_changed_timestamp, Unset):
            playback_last_changed_timestamp = UNSET
        else:
            playback_last_changed_timestamp = datetime.datetime.fromisoformat(
                _playback_last_changed_timestamp
            )

        _playback_audio = d.pop("playbackAudio", UNSET)
        playback_audio: PlaybackAudio | Unset
        if isinstance(_playback_audio, Unset):
            playback_audio = UNSET
        else:
            playback_audio = PlaybackAudio.from_dict(_playback_audio)

        _playback_position = d.pop("playbackPosition", UNSET)
        playback_position: DeviceAttributesPlaybackPosition | Unset
        if isinstance(_playback_position, Unset):
            playback_position = UNSET
        else:
            playback_position = DeviceAttributesPlaybackPosition.from_dict(
                _playback_position
            )

        _playback_available_actions = d.pop("playbackAvailableActions", UNSET)
        playback_available_actions: DeviceAttributesPlaybackAvailableActions | Unset
        if isinstance(_playback_available_actions, Unset):
            playback_available_actions = UNSET
        else:
            playback_available_actions = (
                DeviceAttributesPlaybackAvailableActions.from_dict(
                    _playback_available_actions
                )
            )

        _playback_modes = d.pop("playbackModes", UNSET)
        playback_modes: DeviceAttributesPlaybackModes | Unset
        if isinstance(_playback_modes, Unset):
            playback_modes = UNSET
        else:
            playback_modes = DeviceAttributesPlaybackModes.from_dict(_playback_modes)

        volume = d.pop("volume", UNSET)

        is_muted = d.pop("isMuted", UNSET)

        audio_group = d.pop("audioGroup", UNSET)

        backend_connected = d.pop("backendConnected", UNSET)

        backend_connection_persistent = d.pop("backendConnectionPersistent", UNSET)

        backend_onboarding_complete = d.pop("backendOnboardingComplete", UNSET)

        backend_region = d.pop("backendRegion", UNSET)

        backend_country_code = d.pop("backendCountryCode", UNSET)

        _user_consents = d.pop("userConsents", UNSET)
        user_consents: list[DeviceAttributesUserConsentsItem] | Unset = UNSET
        if _user_consents is not UNSET:
            user_consents = []
            for user_consents_item_data in _user_consents:
                user_consents_item = DeviceAttributesUserConsentsItem.from_dict(
                    user_consents_item_data
                )

                user_consents.append(user_consents_item)

        log_level = d.pop("logLevel", UNSET)

        coredump = d.pop("coredump", UNSET)

        timezone = d.pop("timezone", UNSET)

        country_code = d.pop("countryCode", UNSET)

        _coordinates = d.pop("coordinates", UNSET)
        coordinates: Coordinates | Unset
        if isinstance(_coordinates, Unset):
            coordinates = UNSET
        else:
            coordinates = Coordinates.from_dict(_coordinates)

        _next_sun_rise = d.pop("nextSunRise", UNSET)
        next_sun_rise: datetime.datetime | Unset
        if isinstance(_next_sun_rise, Unset):
            next_sun_rise = UNSET
        else:
            next_sun_rise = datetime.datetime.fromisoformat(_next_sun_rise)

        _next_sun_set = d.pop("nextSunSet", UNSET)
        next_sun_set: datetime.datetime | Unset
        if isinstance(_next_sun_set, Unset):
            next_sun_set = UNSET
        else:
            next_sun_set = datetime.datetime.fromisoformat(_next_sun_set)

        sun_position = d.pop("sunPosition", UNSET)

        homestate = d.pop("homestate", UNSET)

        current_ac_frequency = d.pop("currentAcFrequency", UNSET)

        relative_position = cast(list[str], d.pop("relativePosition", UNSET))

        device_attributes = cls(
            custom_name=custom_name,
            model=model,
            manufacturer=manufacturer,
            firmware_version=firmware_version,
            hardware_version=hardware_version,
            serial_number=serial_number,
            product_code=product_code,
            discriminator=discriminator,
            qr_code=qr_code,
            setup_code=setup_code,
            window_open=window_open,
            identify_started=identify_started,
            identify_period=identify_period,
            permitting_join=permitting_join,
            ota_status=ota_status,
            ota_state=ota_state,
            ota_progress=ota_progress,
            ota_policy=ota_policy,
            ota_schedule_start=ota_schedule_start,
            ota_schedule_end=ota_schedule_end,
            battery_percentage=battery_percentage,
            is_on=is_on,
            light_level=light_level,
            startup_on_off=startup_on_off,
            start_up_current_level=start_up_current_level,
            color_mode=color_mode,
            color_temperature=color_temperature,
            color_temperature_min=color_temperature_min,
            color_temperature_max=color_temperature_max,
            startup_temperature=startup_temperature,
            color_hue=color_hue,
            color_saturation=color_saturation,
            device_on_behavior=device_on_behavior,
            current_active_power=current_active_power,
            current_amps=current_amps,
            current_voltage=current_voltage,
            total_energy_consumed=total_energy_consumed,
            total_energy_consumed_last_updated=total_energy_consumed_last_updated,
            energy_consumed_at_last_reset=energy_consumed_at_last_reset,
            time_of_last_energy_reset=time_of_last_energy_reset,
            child_lock=child_lock,
            status_light=status_light,
            blinds_target_level=blinds_target_level,
            blinds_current_level=blinds_current_level,
            blinds_state=blinds_state,
            control_mode=control_mode,
            switch_group=switch_group,
            switch_label=switch_label,
            circadian_presets=circadian_presets,
            is_detected=is_detected,
            motion_detected_delay=motion_detected_delay,
            sensor_config=sensor_config,
            is_open=is_open,
            water_leak_detected=water_leak_detected,
            illuminance=illuminance,
            max_illuminance=max_illuminance,
            min_illuminance=min_illuminance,
            current_temperature=current_temperature,
            current_rh=current_rh,
            current_pm25=current_pm25,
            max_measured_pm25=max_measured_pm25,
            min_measured_pm25=min_measured_pm25,
            voc_index=voc_index,
            current_co2=current_co2,
            max_measured_co2=max_measured_co2,
            min_measured_co2=min_measured_co2,
            fan_mode=fan_mode,
            fan_mode_sequence=fan_mode_sequence,
            motor_state=motor_state,
            motor_runtime=motor_runtime,
            filter_elapsed_time=filter_elapsed_time,
            filter_alarm_status=filter_alarm_status,
            filter_lifetime=filter_lifetime,
            playback=playback,
            playback_last_changed_timestamp=playback_last_changed_timestamp,
            playback_audio=playback_audio,
            playback_position=playback_position,
            playback_available_actions=playback_available_actions,
            playback_modes=playback_modes,
            volume=volume,
            is_muted=is_muted,
            audio_group=audio_group,
            backend_connected=backend_connected,
            backend_connection_persistent=backend_connection_persistent,
            backend_onboarding_complete=backend_onboarding_complete,
            backend_region=backend_region,
            backend_country_code=backend_country_code,
            user_consents=user_consents,
            log_level=log_level,
            coredump=coredump,
            timezone=timezone,
            country_code=country_code,
            coordinates=coordinates,
            next_sun_rise=next_sun_rise,
            next_sun_set=next_sun_set,
            sun_position=sun_position,
            homestate=homestate,
            current_ac_frequency=current_ac_frequency,
            relative_position=relative_position,
        )

        device_attributes.additional_properties = d
        return device_attributes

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
