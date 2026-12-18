from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.admin_sticker_state import AdminStickerState

T = TypeVar("T", bound="AdminSticker")


@_attrs_define
class AdminSticker:
    """
    Attributes:
        id (str):
        sha256 (str):
        name (str):
        size_bytes (int):
        width (int):
        height (int):
        pack_id (None | str): Null for a copy
        uploader (str):
        origin_hub_url (None | str):
        origin_hub_name (None | str):
        created_at (int):
        last_used_at (int):
        state (AdminStickerState):
        message_count (int):
    """

    id: str
    sha256: str
    name: str
    size_bytes: int
    width: int
    height: int
    pack_id: None | str
    uploader: str
    origin_hub_url: None | str
    origin_hub_name: None | str
    created_at: int
    last_used_at: int
    state: AdminStickerState
    message_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sha256 = self.sha256

        name = self.name

        size_bytes = self.size_bytes

        width = self.width

        height = self.height

        pack_id: None | str
        pack_id = self.pack_id

        uploader = self.uploader

        origin_hub_url: None | str
        origin_hub_url = self.origin_hub_url

        origin_hub_name: None | str
        origin_hub_name = self.origin_hub_name

        created_at = self.created_at

        last_used_at = self.last_used_at

        state = self.state.value

        message_count = self.message_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "sha256": sha256,
                "name": name,
                "size_bytes": size_bytes,
                "width": width,
                "height": height,
                "pack_id": pack_id,
                "uploader": uploader,
                "origin_hub_url": origin_hub_url,
                "origin_hub_name": origin_hub_name,
                "created_at": created_at,
                "last_used_at": last_used_at,
                "state": state,
                "message_count": message_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        sha256 = d.pop("sha256")

        name = d.pop("name")

        size_bytes = d.pop("size_bytes")

        width = d.pop("width")

        height = d.pop("height")

        def _parse_pack_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pack_id = _parse_pack_id(d.pop("pack_id"))

        uploader = d.pop("uploader")

        def _parse_origin_hub_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        origin_hub_url = _parse_origin_hub_url(d.pop("origin_hub_url"))

        def _parse_origin_hub_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        origin_hub_name = _parse_origin_hub_name(d.pop("origin_hub_name"))

        created_at = d.pop("created_at")

        last_used_at = d.pop("last_used_at")

        state = AdminStickerState(d.pop("state"))

        message_count = d.pop("message_count")

        admin_sticker = cls(
            id=id,
            sha256=sha256,
            name=name,
            size_bytes=size_bytes,
            width=width,
            height=height,
            pack_id=pack_id,
            uploader=uploader,
            origin_hub_url=origin_hub_url,
            origin_hub_name=origin_hub_name,
            created_at=created_at,
            last_used_at=last_used_at,
            state=state,
            message_count=message_count,
        )

        admin_sticker.additional_properties = d
        return admin_sticker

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
