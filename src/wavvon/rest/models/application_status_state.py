from enum import StrEnum


class ApplicationStatusState(StrEnum):
    NONE = "none"
    REJECTED = "rejected"
    SUBMITTED = "submitted"

    def __str__(self) -> str:
        return str(self.value)
