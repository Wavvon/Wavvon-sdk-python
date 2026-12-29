from enum import StrEnum


class ControlAnswerOutcome(StrEnum):
    ADVANCED = "advanced"
    CONFLICT = "conflict"
    REPLACED = "replaced"
    UNCHANGED = "unchanged"

    def __str__(self) -> str:
        return str(self.value)
