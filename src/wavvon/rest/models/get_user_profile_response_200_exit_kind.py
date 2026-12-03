from enum import StrEnum


class GetUserProfileResponse200ExitKind(StrEnum):
    BANNED = "banned"
    KICKED = "kicked"
    LEFT = "left"

    def __str__(self) -> str:
        return str(self.value)
