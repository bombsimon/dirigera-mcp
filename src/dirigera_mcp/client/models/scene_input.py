from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scene_action import SceneAction
    from ..models.scene_command import SceneCommand
    from ..models.scene_info import SceneInfo
    from ..models.scene_trigger import SceneTrigger


T = TypeVar("T", bound="SceneInput")


@_attrs_define
class SceneInput:
    """
    Attributes:
        info (SceneInfo):
        id (UUID | Unset): Only used when creating. The hub generates one when it's left out.
        undo_allowed_duration (int | Unset): Seconds after triggering during which the scene can be undone.
        type_ (str | Unset): Known values: `userScene` (a scene made in the app), `customScene` (an
            automation, such as a sensor or button trigger), `wakeUpScene`,
            `windDownScene` and `playlistScene`. The hub rejects any other value when a
            scene is created.
        triggers (list[SceneTrigger] | Unset):
        actions (list[SceneAction] | Unset):
        commands (list[SceneCommand] | Unset):
    """

    info: SceneInfo
    id: UUID | Unset = UNSET
    undo_allowed_duration: int | Unset = UNSET
    type_: str | Unset = UNSET
    triggers: list[SceneTrigger] | Unset = UNSET
    actions: list[SceneAction] | Unset = UNSET
    commands: list[SceneCommand] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        info = self.info.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        undo_allowed_duration = self.undo_allowed_duration

        type_ = self.type_

        triggers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.triggers, Unset):
            triggers = []
            for triggers_item_data in self.triggers:
                triggers_item = triggers_item_data.to_dict()
                triggers.append(triggers_item)

        actions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.actions, Unset):
            actions = []
            for actions_item_data in self.actions:
                actions_item = actions_item_data.to_dict()
                actions.append(actions_item)

        commands: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.commands, Unset):
            commands = []
            for commands_item_data in self.commands:
                commands_item = commands_item_data.to_dict()
                commands.append(commands_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "info": info,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if undo_allowed_duration is not UNSET:
            field_dict["undoAllowedDuration"] = undo_allowed_duration
        if type_ is not UNSET:
            field_dict["type"] = type_
        if triggers is not UNSET:
            field_dict["triggers"] = triggers
        if actions is not UNSET:
            field_dict["actions"] = actions
        if commands is not UNSET:
            field_dict["commands"] = commands

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.scene_action import SceneAction
        from ..models.scene_command import SceneCommand
        from ..models.scene_info import SceneInfo
        from ..models.scene_trigger import SceneTrigger

        d = dict(src_dict)
        info = SceneInfo.from_dict(d.pop("info"))

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        undo_allowed_duration = d.pop("undoAllowedDuration", UNSET)

        type_ = d.pop("type", UNSET)

        _triggers = d.pop("triggers", UNSET)
        triggers: list[SceneTrigger] | Unset = UNSET
        if _triggers is not UNSET:
            triggers = []
            for triggers_item_data in _triggers:
                triggers_item = SceneTrigger.from_dict(triggers_item_data)

                triggers.append(triggers_item)

        _actions = d.pop("actions", UNSET)
        actions: list[SceneAction] | Unset = UNSET
        if _actions is not UNSET:
            actions = []
            for actions_item_data in _actions:
                actions_item = SceneAction.from_dict(actions_item_data)

                actions.append(actions_item)

        _commands = d.pop("commands", UNSET)
        commands: list[SceneCommand] | Unset = UNSET
        if _commands is not UNSET:
            commands = []
            for commands_item_data in _commands:
                commands_item = SceneCommand.from_dict(commands_item_data)

                commands.append(commands_item)

        scene_input = cls(
            info=info,
            id=id,
            undo_allowed_duration=undo_allowed_duration,
            type_=type_,
            triggers=triggers,
            actions=actions,
            commands=commands,
        )

        scene_input.additional_properties = d
        return scene_input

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
