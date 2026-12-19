from enum import StrEnum


class RecoveryRequestViewState(StrEnum):
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    EXPIRED = "expired"
    OPEN = "open"
    VOID = "void"

    def __str__(self) -> str:
        return str(self.value)
