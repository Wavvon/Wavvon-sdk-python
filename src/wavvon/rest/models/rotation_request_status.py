from enum import StrEnum


class RotationRequestStatus(StrEnum):
    PENDING = "pending"
    READY_FOR_REVIEW = "ready_for_review"

    def __str__(self) -> str:
        return str(self.value)
