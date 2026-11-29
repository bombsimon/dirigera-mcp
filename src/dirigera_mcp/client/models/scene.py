from __future__ import annotations

import datetime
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


T = TypeVar("T", bound="Scene")


@_attrs_define
class Scene:
    """
    Attributes:
        id (UUID):
        info (SceneInfo):
        type_ (str): Known values: `userScene` (a scene made in the app), `customScene` (an
            automation, such as a sensor or button trigger), `wakeUpScene`,
            `windDownScene` and `playlistScene`. The hub rejects any other value when a
            scene is created.
        actions (list[SceneAction]):
        created_at (datetime.datetime):
        triggers (list[SceneTrigger] | Unset):
        commands (list[SceneCommand] | Unset):
        last_triggered (datetime.datetime | Unset):
        last_completed (datetime.datetime | Unset):
        last_undo (datetime.datetime | Unset):
        undo_allowed_duration (int | Unset): Seconds after triggering during which the scene can be undone.
    """

    id: UUID
    info: SceneInfo
    type_: str
    actions: list[SceneAction]
    created_at: datetime.datetime
    triggers: list[SceneTrigger] | Unset = UNSET
    commands: list[SceneCommand] | Unset = UNSET
    last_triggered: datetime.datetime | Unset = UNSET
    last_completed: datetime.datetime | Unset = UNSET
    last_undo: datetime.datetime | Unset = UNSET
    undo_allowed_duration: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        info = self.info.to_dict()

        type_ = self.type_

        actions = []
        for actions_item_data in self.actions:
            actions_item = actions_item_data.to_dict()
            actions.append(actions_item)

        created_at = self.created_at.isoformat()

        triggers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.triggers, Unset):
            triggers = []
            for triggers_item_data in self.triggers:
                triggers_item = triggers_item_data.to_dict()
                triggers.append(triggers_item)

        commands: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.commands, Unset):
            commands = []
            for commands_item_data in self.commands:
                commands_item = commands_item_data.to_dict()
                commands.append(commands_item)

        last_triggered: str | Unset = UNSET
        if not isinstance(self.last_triggered, Unset):
            last_triggered = self.last_triggered.isoformat()

        last_completed: str | Unset = UNSET
        if not isinstance(self.last_completed, Unset):
            last_completed = self.last_completed.isoformat()

        last_undo: str | Unset = UNSET
        if not isinstance(self.last_undo, Unset):
            last_undo = self.last_undo.isoformat()

        undo_allowed_duration = self.undo_allowed_duration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "info": info,
                "type": type_,
                "actions": actions,
                "createdAt": created_at,
            }
        )
        if triggers is not UNSET:
            field_dict["triggers"] = triggers
        if commands is not UNSET:
            field_dict["commands"] = commands
        if last_triggered is not UNSET:
            field_dict["lastTriggered"] = last_triggered
        if last_completed is not UNSET:
            field_dict["lastCompleted"] = last_completed
        if last_undo is not UNSET:
            field_dict["lastUndo"] = last_undo
        if undo_allowed_duration is not UNSET:
            field_dict["undoAllowedDuration"] = undo_allowed_duration

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.scene_action import SceneAction
        from ..models.scene_command import SceneCommand
        from ..models.scene_info import SceneInfo
        from ..models.scene_trigger import SceneTrigger

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        info = SceneInfo.from_dict(d.pop("info"))

        type_ = d.pop("type")

        actions = []
        _actions = d.pop("actions")
        for actions_item_data in _actions:
            actions_item = SceneAction.from_dict(actions_item_data)

            actions.append(actions_item)

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        _triggers = d.pop("triggers", UNSET)
        triggers: list[SceneTrigger] | Unset = UNSET
        if _triggers is not UNSET:
            triggers = []
            for triggers_item_data in _triggers:
                triggers_item = SceneTrigger.from_dict(triggers_item_data)

                triggers.append(triggers_item)

        _commands = d.pop("commands", UNSET)
        commands: list[SceneCommand] | Unset = UNSET
        if _commands is not UNSET:
            commands = []
            for commands_item_data in _commands:
                commands_item = SceneCommand.from_dict(commands_item_data)

                commands.append(commands_item)

        _last_triggered = d.pop("lastTriggered", UNSET)
        last_triggered: datetime.datetime | Unset
        if isinstance(_last_triggered, Unset):
            last_triggered = UNSET
        else:
            last_triggered = datetime.datetime.fromisoformat(_last_triggered)

        _last_completed = d.pop("lastCompleted", UNSET)
        last_completed: datetime.datetime | Unset
        if isinstance(_last_completed, Unset):
            last_completed = UNSET
        else:
            last_completed = datetime.datetime.fromisoformat(_last_completed)

        _last_undo = d.pop("lastUndo", UNSET)
        last_undo: datetime.datetime | Unset
        if isinstance(_last_undo, Unset):
            last_undo = UNSET
        else:
            last_undo = datetime.datetime.fromisoformat(_last_undo)

        undo_allowed_duration = d.pop("undoAllowedDuration", UNSET)

        scene = cls(
            id=id,
            info=info,
            type_=type_,
            actions=actions,
            created_at=created_at,
            triggers=triggers,
            commands=commands,
            last_triggered=last_triggered,
            last_completed=last_completed,
            last_undo=last_undo,
            undo_allowed_duration=undo_allowed_duration,
        )

        scene.additional_properties = d
        return scene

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
