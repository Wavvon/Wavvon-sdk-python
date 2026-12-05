from enum import StrEnum


class CrestPolicyPolicy(StrEnum):
    ALL = "all"
    ALLIES = "allies"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
