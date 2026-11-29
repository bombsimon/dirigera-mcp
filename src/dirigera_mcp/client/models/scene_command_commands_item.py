from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.light_state import LightState


T = TypeVar("T", bound="SceneCommandCommandsItem")


@_attrs_define
class SceneCommandCommandsItem:
    """`transitionLight` fades from `startState` to `endState` over `duration`
    seconds. `playAudioClipByName` plays a sound on a speaker.

        Attributes:
            type_ (str): Known values: `transitionLight`, `playAudioClipByName`.
            duration (int | Unset):
            start_state (LightState | Unset):
            end_state (LightState | Unset):
            play_audio_clip_name (str | Unset):
            volume (int | Unset):
    """

    type_: str
    duration: int | Unset = UNSET
    start_state: LightState | Unset = UNSET
    end_state: LightState | Unset = UNSET
    play_audio_clip_name: str | Unset = UNSET
    volume: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        duration = self.duration

        start_state: dict[str, Any] | Unset = UNSET
        if not isinstance(self.start_state, Unset):
            start_state = self.start_state.to_dict()

        end_state: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end_state, Unset):
            end_state = self.end_state.to_dict()

        play_audio_clip_name = self.play_audio_clip_name

        volume = self.volume

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if duration is not UNSET:
            field_dict["duration"] = duration
        if start_state is not UNSET:
            field_dict["startState"] = start_state
        if end_state is not UNSET:
            field_dict["endState"] = end_state
        if play_audio_clip_name is not UNSET:
            field_dict["playAudioClipName"] = play_audio_clip_name
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.light_state import LightState

        d = dict(src_dict)
        type_ = d.pop("type")

        duration = d.pop("duration", UNSET)

        _start_state = d.pop("startState", UNSET)
        start_state: LightState | Unset
        if isinstance(_start_state, Unset):
            start_state = UNSET
        else:
            start_state = LightState.from_dict(_start_state)

        _end_state = d.pop("endState", UNSET)
        end_state: LightState | Unset
        if isinstance(_end_state, Unset):
            end_state = UNSET
        else:
            end_state = LightState.from_dict(_end_state)

        play_audio_clip_name = d.pop("playAudioClipName", UNSET)

        volume = d.pop("volume", UNSET)

        scene_command_commands_item = cls(
            type_=type_,
            duration=duration,
            start_state=start_state,
            end_state=end_state,
            play_audio_clip_name=play_audio_clip_name,
            volume=volume,
        )

        scene_command_commands_item.additional_properties = d
        return scene_command_commands_item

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
