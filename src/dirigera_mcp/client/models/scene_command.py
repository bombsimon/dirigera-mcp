from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scene_command_commands_item import SceneCommandCommandsItem


T = TypeVar("T", bound="SceneCommand")


@_attrs_define
class SceneCommand:
    """Timed commands, used by wake up and automation scenes.

    Attributes:
        type_ (str): Known values: `device`.
        commands (list[SceneCommandCommandsItem]):
        id (str | Unset): Target device id.
        enabled (bool | Unset):
    """

    type_: str
    commands: list[SceneCommandCommandsItem]
    id: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        commands = []
        for commands_item_data in self.commands:
            commands_item = commands_item_data.to_dict()
            commands.append(commands_item)

        id = self.id

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "commands": commands,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.scene_command_commands_item import SceneCommandCommandsItem

        d = dict(src_dict)
        type_ = d.pop("type")

        commands = []
        _commands = d.pop("commands")
        for commands_item_data in _commands:
            commands_item = SceneCommandCommandsItem.from_dict(commands_item_data)

            commands.append(commands_item)

        id = d.pop("id", UNSET)

        enabled = d.pop("enabled", UNSET)

        scene_command = cls(
            type_=type_,
            commands=commands,
            id=id,
            enabled=enabled,
        )

        scene_command.additional_properties = d
        return scene_command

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
