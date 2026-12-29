from enum import StrEnum


class PermissionSourceKind(StrEnum):
    ALLOW = "allow"
    BASELINE = "baseline"
    DENY = "deny"

    def __str__(self) -> str:
        return str(self.value)
