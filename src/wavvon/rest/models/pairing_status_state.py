from enum import StrEnum


class PairingStatusState(StrEnum):
    CLAIMED = "claimed"
    COMPLETE = "complete"
    EXPIRED = "expired"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
