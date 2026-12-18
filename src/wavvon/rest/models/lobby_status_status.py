from enum import StrEnum


class LobbyStatusStatus(StrEnum):
    LOBBY = "lobby"
    MEMBER = "member"

    def __str__(self) -> str:
        return str(self.value)
