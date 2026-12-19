from enum import StrEnum


class ControlRecordKind(StrEnum):
    GENESIS = "genesis"
    RECOVERY = "recovery"
    TRANSFER = "transfer"

    def __str__(self) -> str:
        return str(self.value)
