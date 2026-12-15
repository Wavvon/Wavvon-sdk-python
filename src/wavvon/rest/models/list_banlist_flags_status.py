from enum import StrEnum


class ListBanlistFlagsStatus(StrEnum):
    DISMISSED = "dismissed"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
