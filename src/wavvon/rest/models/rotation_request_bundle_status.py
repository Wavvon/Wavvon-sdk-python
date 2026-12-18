from enum import StrEnum


class RotationRequestBundleStatus(StrEnum):
    APPROVED = "approved"
    EXPIRED = "expired"
    PENDING = "pending"
    READY_FOR_REVIEW = "ready_for_review"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)
