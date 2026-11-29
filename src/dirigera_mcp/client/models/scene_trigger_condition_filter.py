from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scene_trigger_condition_filter_attribute import (
        SceneTriggerConditionFilterAttribute,
    )


T = TypeVar("T", bound="SceneTriggerConditionFilter")


@_attrs_define
class SceneTriggerConditionFilter:
    """
    Attributes:
        attribute (SceneTriggerConditionFilterAttribute | Unset): Device attributes that must match, such as `{"isOpen":
            true}`.
    """

    attribute: SceneTriggerConditionFilterAttribute | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attribute: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attribute, Unset):
            attribute = self.attribute.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attribute is not UNSET:
            field_dict["attribute"] = attribute

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.scene_trigger_condition_filter_attribute import (
            SceneTriggerConditionFilterAttribute,
        )

        d = dict(src_dict)
        _attribute = d.pop("attribute", UNSET)
        attribute: SceneTriggerConditionFilterAttribute | Unset
        if isinstance(_attribute, Unset):
            attribute = UNSET
        else:
            attribute = SceneTriggerConditionFilterAttribute.from_dict(_attribute)

        scene_trigger_condition_filter = cls(
            attribute=attribute,
        )

        scene_trigger_condition_filter.additional_properties = d
        return scene_trigger_condition_filter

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
