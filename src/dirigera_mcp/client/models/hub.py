from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.capabilities import Capabilities
    from ..models.device_adaptive_profile import DeviceAdaptiveProfile
    from ..models.device_attributes import DeviceAttributes
    from ..models.device_set import DeviceSet
    from ..models.dynamic_feature import DynamicFeature
    from ..models.room import Room


T = TypeVar("T", bound="Hub")


@_attrs_define
class Hub:
    """The hub, as returned by `GET /hub/status` and in `GET /home`.

    Attributes:
        id (str):
        type_ (str): Category. Known values: `airPurifier`, `blinds`, `controller`, `gateway`,
            `light`, `outlet`, `repeater`, `sensor`, `speaker`, `unknown`.
        device_type (str): Kind of device. Known values: `airPurifier`, `blinds`, `blindsController`,
            `environmentSensor`, `gateway`, `genericSwitch`, `light`, `lightController`,
            `lightSensor`, `motionSensor`, `occupancySensor`, `openCloseSensor`,
            `outlet`, `repeater`, `shortcutController`, `soundController`, `speaker`,
            `waterSensor`.
        created_at (datetime.datetime):
        is_reachable (bool):
        last_seen (datetime.datetime):
        attributes (DeviceAttributes): Attributes of every device kind combined into one object, since the hub
            reports them in one flat map. Only the six identifying attributes are always
            present. The rest depend on the kind and are grouped below by the device kind
            that has them.
        capabilities (Capabilities): Attributes the device reports (`canSend`) and accepts (`canReceive`). Known
            values include `blindsState`, `childLock`, `colorHue`, `colorSaturation`,
            `colorTemperature`, `controlModeLight`, `controlModeSpeaker`, `coordinates`,
            `countryCode`, `customName`, `isOn`, `lightLevel`, `logLevel`,
            `permittingJoin`, `statusLight`, `time`, `timezone`, `userConsents`,
            `windowOpen`.
        remote_links (list[str]): Ids of remotes that control this device.
        relation_id (str | Unset): Shared by devices that are part of the same physical product, such as the buttons of
            one remote.
        room (Room | Unset):
        device_set (list[DeviceSet] | Unset):
        is_hidden (bool | Unset):
        custom_icon (str | Unset):
        adaptive_profile (DeviceAdaptiveProfile | Unset): Present on lights. Empty unless the light follows an adaptive
            profile.
        dynamic_features (list[DynamicFeature] | Unset):
        environment (str | Unset): Firmware channel. Known values: `prod`, `alpha`, `dev`.
        api_version (str | Unset):
    """

    id: str
    type_: str
    device_type: str
    created_at: datetime.datetime
    is_reachable: bool
    last_seen: datetime.datetime
    attributes: DeviceAttributes
    capabilities: Capabilities
    remote_links: list[str]
    relation_id: str | Unset = UNSET
    room: Room | Unset = UNSET
    device_set: list[DeviceSet] | Unset = UNSET
    is_hidden: bool | Unset = UNSET
    custom_icon: str | Unset = UNSET
    adaptive_profile: DeviceAdaptiveProfile | Unset = UNSET
    dynamic_features: list[DynamicFeature] | Unset = UNSET
    environment: str | Unset = UNSET
    api_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        device_type = self.device_type

        created_at = self.created_at.isoformat()

        is_reachable = self.is_reachable

        last_seen = self.last_seen.isoformat()

        attributes = self.attributes.to_dict()

        capabilities = self.capabilities.to_dict()

        remote_links = self.remote_links

        relation_id = self.relation_id

        room: dict[str, Any] | Unset = UNSET
        if not isinstance(self.room, Unset):
            room = self.room.to_dict()

        device_set: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.device_set, Unset):
            device_set = []
            for device_set_item_data in self.device_set:
                device_set_item = device_set_item_data.to_dict()
                device_set.append(device_set_item)

        is_hidden = self.is_hidden

        custom_icon = self.custom_icon

        adaptive_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.adaptive_profile, Unset):
            adaptive_profile = self.adaptive_profile.to_dict()

        dynamic_features: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.dynamic_features, Unset):
            dynamic_features = []
            for dynamic_features_item_data in self.dynamic_features:
                dynamic_features_item = dynamic_features_item_data.to_dict()
                dynamic_features.append(dynamic_features_item)

        environment = self.environment

        api_version = self.api_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "deviceType": device_type,
                "createdAt": created_at,
                "isReachable": is_reachable,
                "lastSeen": last_seen,
                "attributes": attributes,
                "capabilities": capabilities,
                "remoteLinks": remote_links,
            }
        )
        if relation_id is not UNSET:
            field_dict["relationId"] = relation_id
        if room is not UNSET:
            field_dict["room"] = room
        if device_set is not UNSET:
            field_dict["deviceSet"] = device_set
        if is_hidden is not UNSET:
            field_dict["isHidden"] = is_hidden
        if custom_icon is not UNSET:
            field_dict["customIcon"] = custom_icon
        if adaptive_profile is not UNSET:
            field_dict["adaptiveProfile"] = adaptive_profile
        if dynamic_features is not UNSET:
            field_dict["dynamicFeatures"] = dynamic_features
        if environment is not UNSET:
            field_dict["environment"] = environment
        if api_version is not UNSET:
            field_dict["apiVersion"] = api_version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.capabilities import Capabilities
        from ..models.device_adaptive_profile import DeviceAdaptiveProfile
        from ..models.device_attributes import DeviceAttributes
        from ..models.device_set import DeviceSet
        from ..models.dynamic_feature import DynamicFeature
        from ..models.room import Room

        d = dict(src_dict)
        id = d.pop("id")

        type_ = d.pop("type")

        device_type = d.pop("deviceType")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        is_reachable = d.pop("isReachable")

        last_seen = datetime.datetime.fromisoformat(d.pop("lastSeen"))

        attributes = DeviceAttributes.from_dict(d.pop("attributes"))

        capabilities = Capabilities.from_dict(d.pop("capabilities"))

        remote_links = cast(list[str], d.pop("remoteLinks"))

        relation_id = d.pop("relationId", UNSET)

        _room = d.pop("room", UNSET)
        room: Room | Unset
        if isinstance(_room, Unset):
            room = UNSET
        else:
            room = Room.from_dict(_room)

        _device_set = d.pop("deviceSet", UNSET)
        device_set: list[DeviceSet] | Unset = UNSET
        if _device_set is not UNSET:
            device_set = []
            for device_set_item_data in _device_set:
                device_set_item = DeviceSet.from_dict(device_set_item_data)

                device_set.append(device_set_item)

        is_hidden = d.pop("isHidden", UNSET)

        custom_icon = d.pop("customIcon", UNSET)

        _adaptive_profile = d.pop("adaptiveProfile", UNSET)
        adaptive_profile: DeviceAdaptiveProfile | Unset
        if isinstance(_adaptive_profile, Unset):
            adaptive_profile = UNSET
        else:
            adaptive_profile = DeviceAdaptiveProfile.from_dict(_adaptive_profile)

        _dynamic_features = d.pop("dynamicFeatures", UNSET)
        dynamic_features: list[DynamicFeature] | Unset = UNSET
        if _dynamic_features is not UNSET:
            dynamic_features = []
            for dynamic_features_item_data in _dynamic_features:
                dynamic_features_item = DynamicFeature.from_dict(
                    dynamic_features_item_data
                )

                dynamic_features.append(dynamic_features_item)

        environment = d.pop("environment", UNSET)

        api_version = d.pop("apiVersion", UNSET)

        hub = cls(
            id=id,
            type_=type_,
            device_type=device_type,
            created_at=created_at,
            is_reachable=is_reachable,
            last_seen=last_seen,
            attributes=attributes,
            capabilities=capabilities,
            remote_links=remote_links,
            relation_id=relation_id,
            room=room,
            device_set=device_set,
            is_hidden=is_hidden,
            custom_icon=custom_icon,
            adaptive_profile=adaptive_profile,
            dynamic_features=dynamic_features,
            environment=environment,
            api_version=api_version,
        )

        hub.additional_properties = d
        return hub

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
