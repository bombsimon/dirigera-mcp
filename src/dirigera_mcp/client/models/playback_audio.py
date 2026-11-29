from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.music_play_item import MusicPlayItem
    from ..models.playlist import Playlist


T = TypeVar("T", bound="PlaybackAudio")


@_attrs_define
class PlaybackAudio:
    """
    Attributes:
        service_type (str | Unset):
        provider_type (str | Unset):
        play_item (MusicPlayItem | Unset):
        next_play_item (MusicPlayItem | Unset):
        playlist (Playlist | Unset):
    """

    service_type: str | Unset = UNSET
    provider_type: str | Unset = UNSET
    play_item: MusicPlayItem | Unset = UNSET
    next_play_item: MusicPlayItem | Unset = UNSET
    playlist: Playlist | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        service_type = self.service_type

        provider_type = self.provider_type

        play_item: dict[str, Any] | Unset = UNSET
        if not isinstance(self.play_item, Unset):
            play_item = self.play_item.to_dict()

        next_play_item: dict[str, Any] | Unset = UNSET
        if not isinstance(self.next_play_item, Unset):
            next_play_item = self.next_play_item.to_dict()

        playlist: dict[str, Any] | Unset = UNSET
        if not isinstance(self.playlist, Unset):
            playlist = self.playlist.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if provider_type is not UNSET:
            field_dict["providerType"] = provider_type
        if play_item is not UNSET:
            field_dict["playItem"] = play_item
        if next_play_item is not UNSET:
            field_dict["nextPlayItem"] = next_play_item
        if playlist is not UNSET:
            field_dict["playlist"] = playlist

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.music_play_item import MusicPlayItem
        from ..models.playlist import Playlist

        d = dict(src_dict)
        service_type = d.pop("serviceType", UNSET)

        provider_type = d.pop("providerType", UNSET)

        _play_item = d.pop("playItem", UNSET)
        play_item: MusicPlayItem | Unset
        if isinstance(_play_item, Unset):
            play_item = UNSET
        else:
            play_item = MusicPlayItem.from_dict(_play_item)

        _next_play_item = d.pop("nextPlayItem", UNSET)
        next_play_item: MusicPlayItem | Unset
        if isinstance(_next_play_item, Unset):
            next_play_item = UNSET
        else:
            next_play_item = MusicPlayItem.from_dict(_next_play_item)

        _playlist = d.pop("playlist", UNSET)
        playlist: Playlist | Unset
        if isinstance(_playlist, Unset):
            playlist = UNSET
        else:
            playlist = Playlist.from_dict(_playlist)

        playback_audio = cls(
            service_type=service_type,
            provider_type=provider_type,
            play_item=play_item,
            next_play_item=next_play_item,
            playlist=playlist,
        )

        playback_audio.additional_properties = d
        return playback_audio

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
