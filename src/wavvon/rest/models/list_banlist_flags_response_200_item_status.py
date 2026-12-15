from enum import StrEnum


class ListBanlistFlagsResponse200ItemStatus(StrEnum):
    DISMISSED = "dismissed"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
