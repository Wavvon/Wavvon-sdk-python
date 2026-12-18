from enum import StrEnum


class CreateInviteClientBodyKind(StrEnum):
    APP = "app"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)
