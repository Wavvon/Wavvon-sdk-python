from enum import StrEnum


class CertIssuanceStanding(StrEnum):
    GOOD = "good"
    REVOKED = "revoked"

    def __str__(self) -> str:
        return str(self.value)
