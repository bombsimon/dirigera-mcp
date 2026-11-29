from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RoomInput")


@_attrs_define
class RoomInput:
    """The hub stores `color` and `icon` as given, without checking that they're known values.

    Attributes:
        name (str):
        id (UUID | Unset): Only used when creating. The hub generates one when it's left out.
        color (str | Unset): Room color in the app. Known values: `ikea_beige_1`, `ikea_beige_no_3`,
            `ikea_beige_no_4`, `ikea_blue_no_52`, `ikea_blue_no_58`, `ikea_blue_no_60`,
            `ikea_blue_no_63`, `ikea_brown_no_41`, `ikea_green_no_63`, `ikea_green_no_65`,
            `ikea_green_no_66`, `ikea_lilac_no_3`, `ikea_orange_no_11`, `ikea_pink_no_4`,
            `ikea_pink_no_6`, `ikea_pink_no_8`, `ikea_red_no_39`, `ikea_turquoise_5`,
            `ikea_white_no_20`, `ikea_yellow_no_24`, `ikea_yellow_no_27`,
            `ikea_yellow_no_28`, `ikea_yellow_no_30`, `ikea_yellow_no_31`,
            `ncs_s_1020_r10b`, `ncs_s_4010_g10y`, `pantone_15_0522_tcx`,
            `pantone_16_0230_tcx`, `pantone_16_0940_tcx`.
        icon (str | Unset): Room icon in the app, named `rooms_*`. Known values include `rooms_arm_chair`,
            `rooms_bathtub`, `rooms_bed`, `rooms_book_case`, `rooms_coat_hanger`,
            `rooms_cutlery`, `rooms_desk`, `rooms_door`, `rooms_home`, `rooms_kitchen`,
            `rooms_office_chair`, `rooms_shower`, `rooms_sofa`, `rooms_stairway`,
            `rooms_wardrobe` and more.
    """

    name: str
    id: UUID | Unset = UNSET
    color: str | Unset = UNSET
    icon: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        color = self.color

        icon = self.icon

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if color is not UNSET:
            field_dict["color"] = color
        if icon is not UNSET:
            field_dict["icon"] = icon

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        color = d.pop("color", UNSET)

        icon = d.pop("icon", UNSET)

        room_input = cls(
            name=name,
            id=id,
            color=color,
            icon=icon,
        )

        room_input.additional_properties = d
        return room_input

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
