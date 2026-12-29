from enum import StrEnum


class BanlistFlagStatus(StrEnum):
    DISMISSED = "dismissed"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
