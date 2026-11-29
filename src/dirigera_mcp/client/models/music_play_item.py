from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MusicPlayItem")


@_attrs_define
class MusicPlayItem:
    """
    Attributes:
        id (str | Unset):
        title (str | Unset):
        artist (str | Unset):
        album (str | Unset):
        image_url (str | Unset):
        duration (int | Unset): Milliseconds.
    """

    id: str | Unset = UNSET
    title: str | Unset = UNSET
    artist: str | Unset = UNSET
    album: str | Unset = UNSET
    image_url: str | Unset = UNSET
    duration: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        artist = self.artist

        album = self.album

        image_url = self.image_url

        duration = self.duration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if artist is not UNSET:
            field_dict["artist"] = artist
        if album is not UNSET:
            field_dict["album"] = album
        if image_url is not UNSET:
            field_dict["imageURL"] = image_url
        if duration is not UNSET:
            field_dict["duration"] = duration

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        title = d.pop("title", UNSET)

        artist = d.pop("artist", UNSET)

        album = d.pop("album", UNSET)

        image_url = d.pop("imageURL", UNSET)

        duration = d.pop("duration", UNSET)

        music_play_item = cls(
            id=id,
            title=title,
            artist=artist,
            album=album,
            image_url=image_url,
            duration=duration,
        )

        music_play_item.additional_properties = d
        return music_play_item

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
