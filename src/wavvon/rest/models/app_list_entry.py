from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_command_summary import AppCommandSummary
    from ..models.game_launch_card import GameLaunchCard


T = TypeVar("T", bound="AppListEntry")


@_attrs_define
class AppListEntry:
    """
    Attributes:
        pubkey (str):
        name (str):
        commands (list[AppCommandSummary]):
        avatar_url (str | Unset):
        description (str | Unset):
        game (GameLaunchCard | Unset):
    """

    pubkey: str
    name: str
    commands: list[AppCommandSummary]
    avatar_url: str | Unset = UNSET
    description: str | Unset = UNSET
    game: GameLaunchCard | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pubkey = self.pubkey

        name = self.name

        commands = []
        for commands_item_data in self.commands:
            commands_item = commands_item_data.to_dict()
            commands.append(commands_item)

        avatar_url = self.avatar_url

        description = self.description

        game: dict[str, Any] | Unset = UNSET
        if not isinstance(self.game, Unset):
            game = self.game.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pubkey": pubkey,
                "name": name,
                "commands": commands,
            }
        )
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if description is not UNSET:
            field_dict["description"] = description
        if game is not UNSET:
            field_dict["game"] = game

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.app_command_summary import AppCommandSummary
        from ..models.game_launch_card import GameLaunchCard

        d = dict(src_dict)
        pubkey = d.pop("pubkey")

        name = d.pop("name")

        commands = []
        _commands = d.pop("commands")
        for commands_item_data in _commands:
            commands_item = AppCommandSummary.from_dict(commands_item_data)

            commands.append(commands_item)

        avatar_url = d.pop("avatar_url", UNSET)

        description = d.pop("description", UNSET)

        _game = d.pop("game", UNSET)
        game: GameLaunchCard | Unset
        if isinstance(_game, Unset):
            game = UNSET
        else:
            game = GameLaunchCard.from_dict(_game)

        app_list_entry = cls(
            pubkey=pubkey,
            name=name,
            commands=commands,
            avatar_url=avatar_url,
            description=description,
            game=game,
        )

        app_list_entry.additional_properties = d
        return app_list_entry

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
