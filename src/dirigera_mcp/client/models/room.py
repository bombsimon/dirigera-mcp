from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Room")


@_attrs_define
class Room:
    """
    Attributes:
        id (UUID):
        name (str):
        color (str): Room color in the app. Known values: `ikea_beige_1`, `ikea_beige_no_3`,
            `ikea_beige_no_4`, `ikea_blue_no_52`, `ikea_blue_no_58`, `ikea_blue_no_60`,
            `ikea_blue_no_63`, `ikea_brown_no_41`, `ikea_green_no_63`, `ikea_green_no_65`,
            `ikea_green_no_66`, `ikea_lilac_no_3`, `ikea_orange_no_11`, `ikea_pink_no_4`,
            `ikea_pink_no_6`, `ikea_pink_no_8`, `ikea_red_no_39`, `ikea_turquoise_5`,
            `ikea_white_no_20`, `ikea_yellow_no_24`, `ikea_yellow_no_27`,
            `ikea_yellow_no_28`, `ikea_yellow_no_30`, `ikea_yellow_no_31`,
            `ncs_s_1020_r10b`, `ncs_s_4010_g10y`, `pantone_15_0522_tcx`,
            `pantone_16_0230_tcx`, `pantone_16_0940_tcx`.
        icon (str): Room icon in the app, named `rooms_*`. Known values include `rooms_arm_chair`,
            `rooms_bathtub`, `rooms_bed`, `rooms_book_case`, `rooms_coat_hanger`,
            `rooms_cutlery`, `rooms_desk`, `rooms_door`, `rooms_home`, `rooms_kitchen`,
            `rooms_office_chair`, `rooms_shower`, `rooms_sofa`, `rooms_stairway`,
            `rooms_wardrobe` and more.
    """

    id: UUID
    name: str
    color: str
    icon: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        color = self.color

        icon = self.icon

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "color": color,
                "icon": icon,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        color = d.pop("color")

        icon = d.pop("icon")

        room = cls(
            id=id,
            name=name,
            color=color,
            icon=icon,
        )

        room.additional_properties = d
        return room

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
