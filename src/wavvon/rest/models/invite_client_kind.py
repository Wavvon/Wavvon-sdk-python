from enum import StrEnum


class InviteClientKind(StrEnum):
    APP = "app"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)
