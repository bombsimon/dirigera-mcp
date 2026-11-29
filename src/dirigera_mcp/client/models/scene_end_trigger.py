from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scene_end_trigger_trigger import SceneEndTriggerTrigger


T = TypeVar("T", bound="SceneEndTrigger")


@_attrs_define
class SceneEndTrigger:
    """
    Attributes:
        type_ (str): Known values: `duration`, `time`, `sunriseSunset`.
        trigger (SceneEndTriggerTrigger):
        next_trigger_at (datetime.datetime | None | Unset):
    """

    type_: str
    trigger: SceneEndTriggerTrigger
    next_trigger_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        trigger = self.trigger.to_dict()

        next_trigger_at: None | str | Unset
        if isinstance(self.next_trigger_at, Unset):
            next_trigger_at = UNSET
        elif isinstance(self.next_trigger_at, datetime.datetime):
            next_trigger_at = self.next_trigger_at.isoformat()
        else:
            next_trigger_at = self.next_trigger_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "trigger": trigger,
            }
        )
        if next_trigger_at is not UNSET:
            field_dict["nextTriggerAt"] = next_trigger_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.scene_end_trigger_trigger import SceneEndTriggerTrigger

        d = dict(src_dict)
        type_ = d.pop("type")

        trigger = SceneEndTriggerTrigger.from_dict(d.pop("trigger"))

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

        scene_end_trigger = cls(
            type_=type_,
            trigger=trigger,
            next_trigger_at=next_trigger_at,
        )

        scene_end_trigger.additional_properties = d
        return scene_end_trigger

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
