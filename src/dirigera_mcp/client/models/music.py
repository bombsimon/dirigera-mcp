from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.music_favorites_item import MusicFavoritesItem
    from ..models.playlist import Playlist


T = TypeVar("T", bound="Music")


@_attrs_define
class Music:
    """
    Attributes:
        playlists (list[Playlist]):
        favorites (list[MusicFavoritesItem]):
        authorized (bool): Whether a music service is connected.
    """

    playlists: list[Playlist]
    favorites: list[MusicFavoritesItem]
    authorized: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        playlists = []
        for playlists_item_data in self.playlists:
            playlists_item = playlists_item_data.to_dict()
            playlists.append(playlists_item)

        favorites = []
        for favorites_item_data in self.favorites:
            favorites_item = favorites_item_data.to_dict()
            favorites.append(favorites_item)

        authorized = self.authorized

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "playlists": playlists,
                "favorites": favorites,
                "authorized": authorized,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.music_favorites_item import MusicFavoritesItem
        from ..models.playlist import Playlist

        d = dict(src_dict)
        playlists = []
        _playlists = d.pop("playlists")
        for playlists_item_data in _playlists:
            playlists_item = Playlist.from_dict(playlists_item_data)

            playlists.append(playlists_item)

        favorites = []
        _favorites = d.pop("favorites")
        for favorites_item_data in _favorites:
            favorites_item = MusicFavoritesItem.from_dict(favorites_item_data)

            favorites.append(favorites_item)

        authorized = d.pop("authorized")

        music = cls(
            playlists=playlists,
            favorites=favorites,
            authorized=authorized,
        )

        music.additional_properties = d
        return music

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
