from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scene_trigger_condition_delay import SceneTriggerConditionDelay
    from ..models.scene_trigger_condition_filter import SceneTriggerConditionFilter
    from ..models.scene_trigger_condition_notifications_item import (
        SceneTriggerConditionNotificationsItem,
    )


T = TypeVar("T", bound="SceneTriggerCondition")


@_attrs_define
class SceneTriggerCondition:
    """
    Attributes:
        days (list[str] | Unset): Weekdays as `Mon` to `Sun`.
        time (str | Unset): `HH:MM` in the hub timezone.
        type_ (str | Unset): `sunrise` or `sunset`.
        offset (int | Unset): Minutes relative to sunrise or sunset.
        controller_type (str | Unset):
        click_pattern (str | Unset): Known values: `singlePress`, `doublePress`, `longPress`.
        button_index (int | Unset):
        device_id (str | Unset):
        filter_ (SceneTriggerConditionFilter | Unset):
        undo (bool | Unset): Undo the scene instead of running it when the filter matches.
        edge_trigger (bool | Unset): Only on `event` triggers.
        notifications (list[SceneTriggerConditionNotificationsItem] | Unset): Phone notifications to send when the
            trigger fires. IKEA's cloud only
            delivers the types the user has turned on in a cloud setting outside the
            hub.
        delay (SceneTriggerConditionDelay | Unset): Waits before the trigger fires. `schedule` starts a timer of
            `duration`
            seconds, and a second trigger with `cancel` stops it, which gives "still
            open after 15 minutes".
    """

    days: list[str] | Unset = UNSET
    time: str | Unset = UNSET
    type_: str | Unset = UNSET
    offset: int | Unset = UNSET
    controller_type: str | Unset = UNSET
    click_pattern: str | Unset = UNSET
    button_index: int | Unset = UNSET
    device_id: str | Unset = UNSET
    filter_: SceneTriggerConditionFilter | Unset = UNSET
    undo: bool | Unset = UNSET
    edge_trigger: bool | Unset = UNSET
    notifications: list[SceneTriggerConditionNotificationsItem] | Unset = UNSET
    delay: SceneTriggerConditionDelay | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days: list[str] | Unset = UNSET
        if not isinstance(self.days, Unset):
            days = self.days

        time = self.time

        type_ = self.type_

        offset = self.offset

        controller_type = self.controller_type

        click_pattern = self.click_pattern

        button_index = self.button_index

        device_id = self.device_id

        filter_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filter_, Unset):
            filter_ = self.filter_.to_dict()

        undo = self.undo

        edge_trigger = self.edge_trigger

        notifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.notifications, Unset):
            notifications = []
            for notifications_item_data in self.notifications:
                notifications_item = notifications_item_data.to_dict()
                notifications.append(notifications_item)

        delay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.delay, Unset):
            delay = self.delay.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if days is not UNSET:
            field_dict["days"] = days
        if time is not UNSET:
            field_dict["time"] = time
        if type_ is not UNSET:
            field_dict["type"] = type_
        if offset is not UNSET:
            field_dict["offset"] = offset
        if controller_type is not UNSET:
            field_dict["controllerType"] = controller_type
        if click_pattern is not UNSET:
            field_dict["clickPattern"] = click_pattern
        if button_index is not UNSET:
            field_dict["buttonIndex"] = button_index
        if device_id is not UNSET:
            field_dict["deviceId"] = device_id
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if undo is not UNSET:
            field_dict["undo"] = undo
        if edge_trigger is not UNSET:
            field_dict["edgeTrigger"] = edge_trigger
        if notifications is not UNSET:
            field_dict["notifications"] = notifications
        if delay is not UNSET:
            field_dict["delay"] = delay

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.scene_trigger_condition_delay import SceneTriggerConditionDelay
        from ..models.scene_trigger_condition_filter import SceneTriggerConditionFilter
        from ..models.scene_trigger_condition_notifications_item import (
            SceneTriggerConditionNotificationsItem,
        )

        d = dict(src_dict)
        days = cast(list[str], d.pop("days", UNSET))

        time = d.pop("time", UNSET)

        type_ = d.pop("type", UNSET)

        offset = d.pop("offset", UNSET)

        controller_type = d.pop("controllerType", UNSET)

        click_pattern = d.pop("clickPattern", UNSET)

        button_index = d.pop("buttonIndex", UNSET)

        device_id = d.pop("deviceId", UNSET)

        _filter_ = d.pop("filter", UNSET)
        filter_: SceneTriggerConditionFilter | Unset
        if isinstance(_filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = SceneTriggerConditionFilter.from_dict(_filter_)

        undo = d.pop("undo", UNSET)

        edge_trigger = d.pop("edgeTrigger", UNSET)

        _notifications = d.pop("notifications", UNSET)
        notifications: list[SceneTriggerConditionNotificationsItem] | Unset = UNSET
        if _notifications is not UNSET:
            notifications = []
            for notifications_item_data in _notifications:
                notifications_item = SceneTriggerConditionNotificationsItem.from_dict(
                    notifications_item_data
                )

                notifications.append(notifications_item)

        _delay = d.pop("delay", UNSET)
        delay: SceneTriggerConditionDelay | Unset
        if isinstance(_delay, Unset):
            delay = UNSET
        else:
            delay = SceneTriggerConditionDelay.from_dict(_delay)

        scene_trigger_condition = cls(
            days=days,
            time=time,
            type_=type_,
            offset=offset,
            controller_type=controller_type,
            click_pattern=click_pattern,
            button_index=button_index,
            device_id=device_id,
            filter_=filter_,
            undo=undo,
            edge_trigger=edge_trigger,
            notifications=notifications,
            delay=delay,
        )

        scene_trigger_condition.additional_properties = d
        return scene_trigger_condition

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
