from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.music_play_item import MusicPlayItem


T = TypeVar("T", bound="Playlist")


@_attrs_define
class Playlist:
    """
    Attributes:
        id (str | Unset):
        title (str | Unset):
        play_items (list[MusicPlayItem] | Unset):
    """

    id: str | Unset = UNSET
    title: str | Unset = UNSET
    play_items: list[MusicPlayItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        play_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.play_items, Unset):
            play_items = []
            for play_items_item_data in self.play_items:
                play_items_item = play_items_item_data.to_dict()
                play_items.append(play_items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if play_items is not UNSET:
            field_dict["playItems"] = play_items

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.music_play_item import MusicPlayItem

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        title = d.pop("title", UNSET)

        _play_items = d.pop("playItems", UNSET)
        play_items: list[MusicPlayItem] | Unset = UNSET
        if _play_items is not UNSET:
            play_items = []
            for play_items_item_data in _play_items:
                play_items_item = MusicPlayItem.from_dict(play_items_item_data)

                play_items.append(play_items_item)

        playlist = cls(
            id=id,
            title=title,
            play_items=play_items,
        )

        playlist.additional_properties = d
        return playlist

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
