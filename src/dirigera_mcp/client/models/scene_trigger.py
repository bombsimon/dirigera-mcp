from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scene_end_trigger import SceneEndTrigger
    from ..models.scene_trigger_condition import SceneTriggerCondition


T = TypeVar("T", bound="SceneTrigger")


@_attrs_define
class SceneTrigger:
    """What starts a scene. The shape of `trigger` depends on `type`:

    * `app`: no `trigger`, started from the app or `POST /scenes/{sceneId}/trigger`.
    * `time`: `days` and `time`.
    * `sunriseSunset`: `days`, `type` (`sunrise` or `sunset`) and `offset`.
    * `controller`: `controllerType`, `clickPattern`, `buttonIndex` and `deviceId`.
    * `event`: `deviceId` and a `filter` on device attributes. Optionally
      `days` (the hub fills in every day when it's left out), `undo`,
      `notifications` and `delay`.

    Any trigger can have an `endTriggerEvent`, which ends the scene after a
    `duration` or at a `time`.

        Attributes:
            type_ (str): Known values: `app`, `time`, `sunriseSunset`, `controller`, `event`, `motionSensor`, `duration`.
            id (str | Unset):
            disabled (bool | Unset):
            triggered_at (datetime.datetime | Unset):
            next_trigger_at (datetime.datetime | None | Unset):
            trigger (SceneTriggerCondition | Unset):
            end_trigger (SceneEndTrigger | Unset):
            end_trigger_event (SceneEndTrigger | Unset):
    """

    type_: str
    id: str | Unset = UNSET
    disabled: bool | Unset = UNSET
    triggered_at: datetime.datetime | Unset = UNSET
    next_trigger_at: datetime.datetime | None | Unset = UNSET
    trigger: SceneTriggerCondition | Unset = UNSET
    end_trigger: SceneEndTrigger | Unset = UNSET
    end_trigger_event: SceneEndTrigger | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        id = self.id

        disabled = self.disabled

        triggered_at: str | Unset = UNSET
        if not isinstance(self.triggered_at, Unset):
            triggered_at = self.triggered_at.isoformat()

        next_trigger_at: None | str | Unset
        if isinstance(self.next_trigger_at, Unset):
            next_trigger_at = UNSET
        elif isinstance(self.next_trigger_at, datetime.datetime):
            next_trigger_at = self.next_trigger_at.isoformat()
        else:
            next_trigger_at = self.next_trigger_at

        trigger: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trigger, Unset):
            trigger = self.trigger.to_dict()

        end_trigger: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end_trigger, Unset):
            end_trigger = self.end_trigger.to_dict()

        end_trigger_event: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end_trigger_event, Unset):
            end_trigger_event = self.end_trigger_event.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if disabled is not UNSET:
            field_dict["disabled"] = disabled
        if triggered_at is not UNSET:
            field_dict["triggeredAt"] = triggered_at
        if next_trigger_at is not UNSET:
            field_dict["nextTriggerAt"] = next_trigger_at
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if end_trigger is not UNSET:
            field_dict["endTrigger"] = end_trigger
        if end_trigger_event is not UNSET:
            field_dict["endTriggerEvent"] = end_trigger_event

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.scene_end_trigger import SceneEndTrigger
        from ..models.scene_trigger_condition import SceneTriggerCondition

        d = dict(src_dict)
        type_ = d.pop("type")

        id = d.pop("id", UNSET)

        disabled = d.pop("disabled", UNSET)

        _triggered_at = d.pop("triggeredAt", UNSET)
        triggered_at: datetime.datetime | Unset
        if isinstance(_triggered_at, Unset):
            triggered_at = UNSET
        else:
            triggered_at = datetime.datetime.fromisoformat(_triggered_at)

        def _parse_next_trigger_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_trigger_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_trigger_at_type_0
            except TypeError, ValueError, AttributeError, KeyError:
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_trigger_at = _parse_next_trigger_at(d.pop("nextTriggerAt", UNSET))

        _trigger = d.pop("trigger", UNSET)
        trigger: SceneTriggerCondition | Unset
        if isinstance(_trigger, Unset):
            trigger = UNSET
        else:
            trigger = SceneTriggerCondition.from_dict(_trigger)

        _end_trigger = d.pop("endTrigger", UNSET)
        end_trigger: SceneEndTrigger | Unset
        if isinstance(_end_trigger, Unset):
            end_trigger = UNSET
        else:
            end_trigger = SceneEndTrigger.from_dict(_end_trigger)

        _end_trigger_event = d.pop("endTriggerEvent", UNSET)
        end_trigger_event: SceneEndTrigger | Unset
        if isinstance(_end_trigger_event, Unset):
            end_trigger_event = UNSET
        else:
            end_trigger_event = SceneEndTrigger.from_dict(_end_trigger_event)

        scene_trigger = cls(
            type_=type_,
            id=id,
            disabled=disabled,
            triggered_at=triggered_at,
            next_trigger_at=next_trigger_at,
            trigger=trigger,
            end_trigger=end_trigger,
            end_trigger_event=end_trigger_event,
        )

        scene_trigger.additional_properties = d
        return scene_trigger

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
