from enum import StrEnum


class HubSettingsChallengeDifficulty(StrEnum):
    EASY = "easy"
    MEDIUM = "medium"

    def __str__(self) -> str:
        return str(self.value)
