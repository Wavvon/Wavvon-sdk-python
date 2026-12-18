from enum import StrEnum


class UpdateInviteClientBodyKind(StrEnum):
    APP = "app"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)
