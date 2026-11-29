from typing import Any

from .client.models.device import Device
from .client.models.device_set import DeviceSet
from .client.models.scene import Scene


class View:
    """Shapes hub data for a model, which needs less than the API returns."""

    # Pairing codes would let a reader add the hub to another ecosystem, and
    # coordinates reveal where the home is.
    _private_attributes = frozenset(
        {"coordinates", "discriminator", "qrCode", "serialNumber", "setupCode"}
    )
    _summary_attributes = (
        "isOn",
        "lightLevel",
        "colorMode",
        "colorTemperature",
        "colorHue",
        "colorSaturation",
        "blindsCurrentLevel",
        "blindsTargetLevel",
        "fanMode",
        "volume",
        "isOpen",
        "isDetected",
        "waterLeakDetected",
        "illuminance",
        "currentTemperature",
        "currentRH",
        "currentPM25",
        "currentCO2",
        "vocIndex",
        "currentActivePower",
        "batteryPercentage",
    )

    @classmethod
    def device_summary(cls, device: Device) -> dict[str, Any]:
        attributes = device.attributes.to_dict()
        summary: dict[str, Any] = {
            "id": device.id,
            "name": device.attributes.custom_name,
            "deviceType": device.device_type,
            "isReachable": device.is_reachable,
            "state": {
                name: attributes[name]
                for name in cls._summary_attributes
                if name in attributes
            },
        }

        if device.room:
            summary["room"] = {"id": str(device.room.id), "name": device.room.name}

        if device.device_set:
            summary["deviceSets"] = [
                cls.device_set(device_set) for device_set in device.device_set
            ]

        return summary

    @staticmethod
    def device_set(device_set: DeviceSet) -> dict[str, Any]:
        return {"id": str(device_set.id), "name": device_set.name}

    @staticmethod
    def scene_summary(scene: Scene) -> dict[str, Any]:
        return {
            "id": str(scene.id),
            "name": scene.info.name,
            "type": scene.type_,
            "triggers": [trigger.type_ for trigger in scene.triggers or []],
        }

    @classmethod
    def without_private(cls, value: Any) -> Any:
        if isinstance(value, dict):
            return {
                key: cls.without_private(item)
                for key, item in value.items()
                if key not in cls._private_attributes
            }

        if isinstance(value, list):
            return [cls.without_private(item) for item in value]

        return value
