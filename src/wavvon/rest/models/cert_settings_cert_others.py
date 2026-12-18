from enum import StrEnum


class CertSettingsCertOthers(StrEnum):
    LOBBY = "lobby"
    REFUSE = "refuse"

    def __str__(self) -> str:
        return str(self.value)
